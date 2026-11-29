from pathlib import Path
D=Path(__file__).resolve().parent
def doc(n,s):(D/n).write_text(s.strip()+'\n',encoding='utf8')
doc('cours_324.txt',r'''
Titre: Masses et contenances

<!-- optitab:1 -->
::: objectifs
- Distinguer masse et contenance, choisir une unité et estimer.
- Utiliser les relations entre unités pour convertir et comparer.
- Lire une balance et un récipient gradué ; comparer par transvasement.
- Résoudre des problèmes de charge, de recette et de partage.
:::

## I. Deux grandeurs à reconnaître

Un sac peut être décrit par sa masse ; une bouteille par ce qu'elle peut contenir. On ne compare pas directement un nombre de kilogrammes et un nombre de litres.

::: definition Masse et contenance
La masse d'un objet se mesure avec une balance. La contenance d'un récipient est la quantité qu'il peut contenir lorsqu'il est plein. On peut mesurer la quantité de liquide présente dans un récipient sans qu'il soit plein.
:::

::: exemple Des repères pour estimer
Une petite gomme a une masse de quelques grammes ; un cartable rempli, de quelques kilogrammes ; une voiture, de l'ordre de la tonne. Une cuillère à café contient environ 5 mL, un verre environ 20 cL et un seau environ 10 L. Les objets varient : ces références donnent des ordres de grandeur.
:::

## II. Les unités de masse

::: propriete Relations à connaître
1 kg = 10 hg = 100 dag = 1 000 g.

1 g = 10 dg = 100 cg = 1 000 mg.

1 t = 1 000 kg.
:::

[IMAGE_1]

Les symboles sont kg, hg, dag, g, dg, cg, mg et t. Kilo signifie mille, hecto cent, déca dix, déci un dixième, centi un centième et milli un millième. Entre deux unités voisines de kg à mg, on échange par dix. La tonne et le kilogramme sont reliés par mille.

::: methode Décomposer pour convertir
$3{,}2$ kg, c'est 3 kg et deux dixièmes de kilogramme : $3000+200=3200$ g. Un centième de kilogramme vaut 10 g ; 450 g font 45 centièmes de kilogramme, soit $0{,}45$ kg.

46 dg, c'est 4 g et 6 dg, soit $4{,}6$ g. $7{,}5$ dag, c'est 7 dag et un demi-décagramme, soit $70+5=75$ g.
:::

On peut aussi écrire 3 g et 8 cg sous la forme 308 cg, soit $3{,}08$ g. Un quart de kilogramme vaut 250 g ; une demi-tonne vaut 500 kg. Citer la relation utilisée aide à conserver la même masse.

## III. Comparer et mesurer des masses

::: methode Une même unité pour comparer
Convertir avant de comparer ou de calculer. $0{,}48$ t vaut 480 kg : c'est moins que 510 kg. Un colis de $1{,}4$ kg et un emballage de 250 g ont une masse totale de $1400+250=1650$ g, soit $1{,}65$ kg.
:::

[IMAGE_2]

Les plateaux sont en équilibre : le sac a la même masse que les masses marquées. Ici, $100+50+20=170$ g. Si un plateau est plus bas, sa masse est plus grande. Pour la masse d'un contenu seul, retirer la masse du récipient vide de celle de l'ensemble plein.

## IV. Les unités de contenance

::: propriete Du millilitre à l'hectolitre
1 hL = 100 L ; 1 daL = 10 L.

1 L = 10 dL = 100 cL = 1 000 mL.

1 cL = 10 mL.
:::

[IMAGE_3]

Hecto signifie cent, déca dix, déci un dixième, centi un centième et milli un millième. Les symboles restent invariables : 4 cL.

::: methode Des relations dans les deux sens
$2{,}4$ L représente 2 L et quatre dixièmes de litre : $200+40=240$ cL. Inversement, 240 cL représente $2{,}4$ L. 17 dL vaut $1{,}7$ L ; $3{,}5$ daL vaut 35 L. Un quart de litre vaut 25 cL.
:::

Pour additionner ou soustraire des contenances, choisir une seule unité. Ainsi, $1{,}2$ L et 35 cL font $120+35=155$ cL, soit $1{,}55$ L. Retirer 40 cL à 1 L laisse $100-40=60$ cL.

## V. Comparer par transvasement et lire les graduations

::: methode Comparer deux récipients
Remplir A jusqu'à sa contenance, puis verser son contenu dans B vide, sans en perdre. Si B n'est pas plein, B a une plus grande contenance. S'il est exactement plein, les contenances sont égales. S'il déborde, A a une plus grande contenance. On peut aussi compter combien de fois un même petit récipient remplit chacun des grands.
:::

[IMAGE_4]

La hauteur et la forme seules ne suffisent pas à comparer les contenances : un récipient haut et étroit peut contenir moins qu'un récipient bas et large.

::: methode Lire un récipient gradué
Poser le récipient à plat et placer les yeux à la hauteur du niveau du liquide. Chercher la valeur d'un intervalle, puis compter les intervalles jusqu'au niveau. Pour préparer une quantité, verser progressivement jusqu'à la graduation voulue.
:::

[IMAGE_5]

Entre 200 et 400 mL, il y a quatre intervalles égaux : chacun vaut $200\div4=50$ mL. Le niveau indiqué est à 300 mL, soit 30 cL ou $0{,}3$ L. Le récipient peut contenir davantage : ne pas confondre liquide présent et contenance maximale.

## VI. Résoudre et contrôler

Pour remplir des petits pots de même contenance, exprimer d'abord le stock et chaque pot dans la même unité. Avec 120 cL et des pots de 20 cL, on remplit six pots : $6\times20=120$ cL.

[IMAGE_6]

::: methode Charge maximale ou partage
- Additionner toutes les masses transportées, puis comparer à la charge maximale. Une masse égale à la limite est autorisée.
- Pour un partage, compter les portions complètes et le reste ; vérifier que le reste ne permet pas une portion supplémentaire.
- Contrôler en réunissant les portions et le reste, avec l'unité.
:::

::: attention Les grandeurs ne sont pas interchangeables
Un kilogramme de plumes et un kilogramme de métal ont la même masse. Un litre d'eau a une masse proche d'un kilogramme, mais cette correspondance ne vaut pas pour tous les produits.
:::

::: retenir
Choisir la grandeur et son unité, estimer, convertir avec une relation connue, puis calculer et contrôler. Pour les conversions, expliquer les unités plutôt que remplir mécaniquement un tableau.
:::
''')
doc('fiche_262.txt',r'''
Titre: Masses et contenances

<!-- optitab:1 -->
::: propriete Masses
1 t = 1 000 kg. 1 kg = 10 hg = 100 dag = 1 000 g.

1 g = 10 dg = 100 cg = 1 000 mg.

Un quart de kilogramme vaut 250 g ; une demi-tonne vaut 500 kg.
:::

[IMAGE_1]

::: propriete Contenances
1 hL = 100 L ; 1 daL = 10 L.

1 L = 10 dL = 100 cL = 1 000 mL ; 1 cL = 10 mL.
:::

::: methode Mesurer, convertir et comparer
Une balance en équilibre indique des masses égales. Lire les graduations d'un récipient à hauteur des yeux. Comparer des contenances par transvasement, sans perte, ou avec la même petite unité.

Décomposer : $3{,}2$ kg donne $3000+200=3200$ g ; $2{,}4$ L donne $200+40=240$ cL. Comparer et calculer dans la même unité.
:::

::: attention Contrôler la situation
Masse et contenance sont deux grandeurs différentes. Une charge maximale comprend tout ce qui est transporté. Pour des pots complets, réunir les portions et le reste pour vérifier le stock initial.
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

ex(4452,'Découverte - Choisir une grandeur et une unité','easy',r'''
On observe des objets et des récipients. Le schéma rappelle les deux grandeurs à distinguer.

[IMAGE_1]

1. Choisir une unité pratique parmi mg, g, kg, t pour la masse d'un grain de riz, d'un livre, d'un enfant et d'un gros camion chargé.
2. Choisir parmi mL, cL, L, hL pour la contenance d'une cuillère à café, d'un verre, d'un arrosoir et d'une grande citerne.
3. Associer les estimations : une orange, un arrosoir, une valise remplie ; 10 L, 150 g, 20 kg. Pourquoi faut-il vérifier si on veut une mesure exacte ?
''',[
('Estimer la taille des masses','Comparer mentalement à des objets connus.', [('Quatre unités','Grain de riz : mg ; livre : g ; enfant : kg ; gros camion : t.')],'mg ; g ; kg ; t.'),
('Choisir une unité de contenance','Penser à ce que chaque récipient peut contenir.', [('Quatre récipients','Cuillère : mL ; verre : cL ; arrosoir : L ; grande citerne : hL.'+'\n\n[IMAGE_2]')],'mL ; cL ; L ; hL.'),
('S’appuyer sur des références','Une estimation est une valeur vraisemblable, pas une mesure exacte.', [('Associer','Orange : 150 g ; arrosoir : 10 L ; valise remplie : 20 kg. Les objets réels diffèrent : il faut peser ou mesurer pour connaître la valeur exacte.')],'150 g ; 10 L ; 20 kg, à vérifier sur les objets.')],['mg ; g ; kg ; t.','mL ; cL ; L ; hL.','Orange : 150 g ; arrosoir : 10 L ; valise : 20 kg.'],'Un litre indique une contenance et un kilogramme une masse : on ne les échange pas automatiquement.')

ex(4454,'Découverte - Comprendre une balance en équilibre','easy',r'''
Une balance est en équilibre. Un sac fermé est posé seul à gauche. À droite se trouvent des masses marquées de 500 g, 200 g et 20 g.

[IMAGE_1]

1. Que signifie l'équilibre ? Quelle est la masse du sac ?
2. Exprimer cette masse en kilogrammes en expliquant la relation entre les unités.
3. On ajoute une masse de 50 g sur chaque plateau sans ouvrir le sac. La balance reste-t-elle en équilibre ? La masse du sac a-t-elle changé ? Donner la masse totale sur chaque plateau.
''',[
('Utiliser l’égalité des masses','En équilibre, les deux plateaux portent la même masse.', [('Additionner',r'$500+200+20=720$ g.'+'\n\n[IMAGE_2]')],'Le sac a une masse de 720 g.'),
('Exprimer en kilogrammes','Un kilogramme vaut mille grammes : un centième de kilogramme vaut 10 g.', [('Même masse',r'720 g font 72 groupes de 10 g : 72 centièmes de kilogramme, soit $0{,}72$ kg.')],r'$0{,}72$ kg.'),
('Distinguer le sac du plateau','Ajouter la même masse aux deux côtés conserve l’équilibre.', [('Deux côtés',r'Chaque plateau porte $720+50=770$ g. Le sac fermé reste à 720 g : les 50 g sont posés à côté du sac.')],'Équilibre conservé ; sac : 720 g ; chaque plateau : 770 g.')],['720 g.',r'$0{,}72$ kg.','Oui ; le sac reste à 720 g, chaque plateau porte 770 g.'],'La masse d’un objet ne change pas lorsqu’on pose une autre masse à côté de lui.')

ex(4453,'Découverte - Comparer en transvasant','easy',r'''
On réalise deux essais indépendants, sans perdre d'eau. Au début de chaque essai, A est rempli jusqu'au bord. B peut contenir 200 mL. Les dessins sont des croquis sans échelle.

[IMAGE_1]

Premier essai : on verse de A dans B vide jusqu'à remplir B ; il reste 50 mL dans A. Deuxième essai : on verse tout le contenu de A plein dans C vide ; C n'est pas encore plein.

1. Quelle est la contenance de A ? Expliquer en réunissant l'eau versée et le reste.
2. Que peut-on dire de la contenance de C ? Peut-on donner sa valeur exacte ?
3. Ranger A, B et C du plus petit au plus grand en justifiant avec les deux essais.
''',[
('Reconstituer la quantité initiale','L’eau de A se retrouve dans B et dans le reste.', [('Premier essai',r'$200+50=250$ mL.')],'A peut contenir 250 mL.'),
('Interpréter un récipient non plein','C reçoit toute la contenance de A, mais garde de la place.', [('Deuxième essai','C peut contenir plus de 250 mL. Le volume de la place encore disponible n’est pas mesuré : on ne connaît pas la contenance exacte de C.')],'C peut contenir plus de 250 mL ; contenance exacte inconnue.'),
('Comparer sans mesurer toutes les contenances','Utiliser les résultats des transvasements.', [('Ordre',r'B : 200 mL ; A : 250 mL ; C : plus de 250 mL. Donc B, puis A, puis C.'+'\n\n[IMAGE_2]')],'Ordre croissant : B, A, C.')],['250 mL.','Plus de 250 mL ; valeur exacte inconnue.','B, A, C.'],'La hauteur dessinée d’un récipient ne donne pas sa contenance : ici, les essais apportent les informations utiles.')

ex(4457,'Entraînement - Écrire et comparer des masses','medium',r'''
Une masse peut se décomposer avec plusieurs unités. La bande rappelle qu'un kilogramme est partagé en quatre quarts égaux.

[IMAGE_1]

1. Écrire 3 g et 5 cg en centigrammes, puis en grammes. Convertir $12{,}3$ dag, 41 dg et 2 100 mg en grammes.
2. Convertir 640 g en kg, $0{,}25$ kg en g, une demi-tonne en kg et $1{,}8$ hg en g. Citer les relations utiles.
3. Ranger ces trois masses de la plus petite à la plus grande : $0{,}33$ t ; 350 kg ; $0{,}4$ t.
''',[
('Garder une même unité','Un gramme vaut 100 cg, 10 dg ou 1 000 mg ; un dag vaut 10 g.', [('Décomposer',r'3 g font 300 cg : avec 5 cg, cela donne 305 cg, soit $3{,}05$ g. $12{,}3$ dag vaut 120 g et 3 g, soit 123 g. 41 dg vaut 4 g et 1 dg, soit $4{,}1$ g. 2 100 mg font 2 000 mg et 100 mg, soit 2 g et un dixième de gramme : $2{,}1$ g.')],r'305 cg ; $3{,}05$ g ; 123 g ; $4{,}1$ g ; $2{,}1$ g.'),
('Utiliser le kilogramme et la tonne','1 kg = 1 000 g ; 1 t = 1 000 kg ; 1 hg = 100 g.', [('Quatre conversions',r'640 g valent $0{,}64$ kg. Un quart de kilogramme vaut 250 g, car $4\times250=1000$ g. Une demi-tonne vaut 500 kg. $1{,}8$ hg représente 100 g et 80 g, soit 180 g.'+'\n\n[IMAGE_2]')],r'$0{,}64$ kg ; 250 g ; 500 kg ; 180 g.'),
('Comparer en kilogrammes','Transformer les tonnes en kilogrammes.', [('Ordre',r'$0{,}33$ t vaut 330 kg et $0{,}4$ t vaut 400 kg. Comme $330<350<400$, l’ordre est 0,33 t ; 350 kg ; 0,4 t.')],r'$0{,}33$ t ; 350 kg ; $0{,}4$ t.')],[r'305 cg ; $3{,}05$ g ; 123 g ; $4{,}1$ g ; $2{,}1$ g.',r'$0{,}64$ kg ; 250 g ; 500 kg ; 180 g.',r'$0{,}33$ t ; 350 kg ; $0{,}4$ t.'],'La tonne ne se trouve pas à un simple échange par dix du kilogramme : une tonne vaut mille kilogrammes.')

ex(4458,'Entraînement - Convertir et ranger des contenances','medium',r'''
Les étiquettes concernent quatre récipients : A, 65 cL ; B, $0{,}8$ L ; C, 700 mL ; D, 9 dL. Elles ne représentent pas leurs formes.

[IMAGE_1]

1. Convertir 23 dL en L, $6{,}4$ L en cL, 2 daL en L et $0{,}5$ hL en L.
2. Exprimer les quatre étiquettes dans la même unité et ranger les contenances de la plus petite à la plus grande.
3. On verse 35 cL dans une carafe contenant $0{,}6$ L. Quelle quantité contient-elle alors ? Quelle quantité peut-on encore ajouter si sa contenance est 1 L ? Vérifier.
''',[
('Utiliser les relations entre unités','1 L = 10 dL = 100 cL ; 1 daL = 10 L ; 1 hL = 100 L.', [('Quatre conversions',r'23 dL valent $2{,}3$ L ; $6{,}4$ L valent 640 cL ; 2 daL valent 20 L ; $0{,}5$ hL vaut 50 L.')],r'$2{,}3$ L ; 640 cL ; 20 L ; 50 L.'),
('Choisir les centilitres','Comparer après conversion.', [('Les étiquettes',r'A : 65 cL ; B : 80 cL ; C : 70 cL ; D : 90 cL. Ainsi $65<70<80<90$.'+'\n\n[IMAGE_2]')],'Ordre : A, C, B, D.'),
('Réunir puis compléter','Exprimer le liquide présent et la contenance maximale en cL.', [('Carafe',r'$0{,}6$ L vaut 60 cL. Avec 35 cL : $60+35=95$ cL. La carafe peut contenir 100 cL, donc il reste $100-95=5$ cL de place. Contrôle : $95+5=100$ cL.')],'95 cL présents ; on peut ajouter 5 cL.')],[r'$2{,}3$ L ; 640 cL ; 20 L ; 50 L.','A, C, B, D.','95 cL ; encore 5 cL.'],'Ne pas additionner directement des nombres de litres et de centilitres avant la conversion.')

ex(4460,'Entraînement - Lire et préparer une quantité de liquide','medium',r'''
Le récipient est gradué en millilitres. Les graduations entre 200 et 400 mL sont régulièrement espacées ; on compte quatre intervalles entre ces deux repères. Le dessin indique le niveau présent.

[IMAGE_1]

1. Quelle quantité correspond à un intervalle ? Lire la quantité de liquide présente.
2. Exprimer cette quantité en cL et en L. Est-ce la contenance maximale du récipient ?
3. On veut préparer 250 mL dans ce récipient vidé au préalable. Quelle graduation faut-il viser ? Décrire une bonne position de lecture et vérifier la quantité en cL.
''',[
('Compter les intervalles','Soustraire les repères, puis partager par le nombre d’intervalles.', [('Lecture',r'$400-200=200$ mL pour quatre intervalles ; chacun vaut $200\div4=50$ mL. Le niveau est un intervalle sous 400 : $400-50=350$ mL.'+'\n\n[IMAGE_2]')],'Un intervalle vaut 50 mL ; il y a 350 mL.'),
('Distinguer contenu et contenance','Un cL vaut 10 mL ; un L vaut 1 000 mL.', [('Écritures',r'350 mL valent 35 cL, soit $0{,}35$ L. Le récipient n’est pas plein : sa contenance maximale dépasse la quantité présente.')],r'35 cL ; $0{,}35$ L ; ce n’est pas la contenance maximale.'),
('Préparer en contrôlant le niveau','Poser à plat et mettre les yeux à hauteur du liquide.', [('Graduation à viser','Viser la première graduation au-dessus de 200 mL : 250 mL. Verser progressivement dans le récipient vidé. 250 mL valent 25 cL.')],'Viser 250 mL, soit 25 cL, à hauteur des yeux.')],['50 mL par intervalle ; 350 mL.',r'35 cL ; $0{,}35$ L ; récipient non plein.','250 mL : première graduation au-dessus de 200 mL ; 25 cL.'],'Compter les intervalles, et non le nombre de traits. Lire à hauteur du liquide pour éviter une mauvaise lecture.')

ex(4466,'Problème - Respecter la charge maximale','hard',r'''
Un monte-charge accepte 350 kg au maximum. On y place quatre caisses de 72 kg et un colis de 65 kg. Le schéma rappelle les masses transportées.

[IMAGE_1]

1. Calculer la masse des quatre caisses, puis la masse totale avec le colis de 65 kg.
2. La charge est-elle autorisée ? Si non, quelle masse faut-il retirer au minimum ?
3. On retire un petit objet de 3 kg du colis. La nouvelle charge est-elle autorisée ? Vérifier qu'elle atteint exactement la limite.
''',[
('Réunir toutes les masses','Les quatre caisses ont la même masse ; ajouter ensuite le colis.', [('Total',r'$4\times72=288$ kg, puis $288+65=353$ kg.')],'353 kg.'),
('Comparer à la limite','La masse transportée doit être inférieure ou égale à 350 kg.', [('Dépassement',r'$353>350$ ; il faut retirer au moins $353-350=3$ kg.')],'Non ; retirer au moins 3 kg.'),
('Vérifier après le retrait','Une charge égale à la limite est autorisée.', [('Nouvelle charge',r'$353-3=350$ kg. Le colis restant a une masse de $65-3=62$ kg ; contrôle : $288+62=350$ kg.'+'\n\n[IMAGE_2]')],'Oui ; exactement 350 kg.')],['353 kg.','Non ; au moins 3 kg à retirer.','Oui ; 350 kg.'],'La limite s’applique au total, et pas à chaque caisse séparément.')

ex(4464,'Problème - Peser une préparation et son récipient','hard',r'''
Un bol vide a une masse de 180 g. Le bol contenant une préparation a une masse de $1{,}05$ kg. On ajoute 230 g de farine dans la préparation. Le dessin rappelle les deux premières pesées.

[IMAGE_1]

1. Quelle masse de préparation se trouve initialement dans le bol ?
2. Quelle masse de préparation y a-t-il après l'ajout de farine ? Donner le résultat en g et en kg.
3. Quelle masse indique alors la balance pour le bol et tout son contenu ? Vérifier par deux calculs.
''',[
('Retirer la masse du bol vide','Convertir la pesée pleine en grammes.', [('Contenu seul',r'$1{,}05$ kg vaut 1 050 g. Préparation : $1050-180=870$ g.')],'870 g de préparation.'),
('Ajouter la farine au contenu','Le bol ne fait pas partie de la préparation.', [('Préparation finale',r'$870+230=1100$ g, soit $1{,}1$ kg.'+'\n\n[IMAGE_2]')],r'1 100 g, soit $1{,}1$ kg.'),
('Reconstituer la pesée complète','Réunir le bol et son contenu ou ajouter la farine à la pesée initiale.', [('Deux contrôles',r'$180+1100=1280$ g. On trouve aussi $1050+230=1280$ g, soit $1{,}28$ kg.')],r'1 280 g, soit $1{,}28$ kg.')],['870 g.',r'1 100 g ; $1{,}1$ kg.',r'1 280 g ; $1{,}28$ kg.'],'Ne pas compter le bol deux fois : sa masse est déjà incluse dans la pesée pleine.')

ex(4465,'Problème - Remplir des bouteilles sans perdre le reste','hard',r'''
On dispose de $2{,}3$ L de jus. On veut remplir des bouteilles de 40 cL chacune, jusqu'à leur contenance. Le schéma sépare le stock et une bouteille à remplir.

[IMAGE_1]

1. Exprimer le stock en cL. Peut-on remplir cinq bouteilles complètes ? Calculer la quantité utilisée.
2. Quelle quantité reste-t-il ? Une sixième bouteille peut-elle être remplie complètement ? Justifier.
3. Quelle quantité manque pour remplir cette sixième bouteille ? Vérifier le stock initial avec les cinq bouteilles pleines et le reste.
''',[
('Convertir puis compter les portions','Un litre vaut 100 cL.', [('Cinq bouteilles',r'$2{,}3$ L vaut 230 cL. Cinq bouteilles nécessitent $5\times40=200$ cL : c’est possible.')],'230 cL ; cinq bouteilles utilisent 200 cL.'),
('Comparer le reste à une portion','Retirer les bouteilles complètes du stock.', [('Reste',r'$230-200=30$ cL. Comme $30<40$, on ne peut pas remplir une sixième bouteille complètement.'+'\n\n[IMAGE_2]')],'30 cL restants ; pas de sixième bouteille pleine.'),
('Compléter puis contrôler','Le manque complète 30 cL jusqu’à 40 cL.', [('Vérification',r'Il manque $40-30=10$ cL. Le stock initial est bien $200+30=230$ cL.')],'Il manque 10 cL ; 200 cL en bouteilles et 30 cL restants.')],['230 cL ; 200 cL utilisés.','30 cL ; sixième bouteille non pleine.','Manque 10 cL ; 200 + 30 = 230 cL.'],'Un reste ne constitue pas automatiquement une bouteille pleine : le comparer à la contenance de la bouteille.')

ex(4463,'Synthèse - Préparer l’arrosage de l’école','hard',r'''
Une citerne contient au départ $1{,}2$ hL d'eau. On remplit huit arrosoirs de $7{,}5$ L chacun. Puis on prélève encore 25 L. Les arrosoirs peuvent être remplis à nouveau ; le schéma représente les prélèvements, sans échelle.

[IMAGE_1]

1. Convertir l'eau initiale en L et calculer la quantité utilisée pour les huit arrosoirs.
2. Quelle quantité reste-t-il dans la citerne après les deux prélèvements ? Vérifier avec le total utilisé.
3. Avec ce reste, peut-on encore remplir quatre arrosoirs de $7{,}5$ L ? Combien de litres resteront ensuite ? Donner aussi ce dernier reste en dL.
''',[
('Utiliser une même unité','Un hectolitre vaut 100 litres.', [('Premier prélèvement',r'$1{,}2$ hL vaut 120 L. Huit arrosoirs : $7{,}5\times8=60$ L.')],'120 L au départ ; 60 L pour les huit arrosoirs.'),
('Retirer les deux quantités','On retire d’abord les arrosoirs, puis les 25 L supplémentaires.', [('Reste et contrôle',r'$120-60=60$ L, puis $60-25=35$ L. Les prélèvements font $60+25=85$ L ; contrôle : $85+35=120$ L.'+'\n\n[IMAGE_2]')],'35 L restants.'),
('Calculer avant de remplir à nouveau','Comparer la quantité nécessaire à celle qui reste.', [('Quatre arrosoirs',r'$7{,}5\times4=30$ L. C’est possible, car $30<35$. Il reste $35-30=5$ L, soit 50 dL.')],'Oui ; 30 L utilisés, puis 5 L, soit 50 dL, restants.')],['120 L ; 60 L utilisés.','35 L.','Oui ; reste 5 L = 50 dL.'],'Le nombre d’arrosoirs ne donne pas le nombre de litres : multiplier par la contenance d’un arrosoir.')
doc('exercices.txt','\n\n===\n\n'.join(EX)+'\n\n===')
doc('exercices_retires.txt','''4455 — Première variante de partage remplacée par 4465, qui traite les bouteilles complètes et le reste.
4456 — Variante de charge fusionnée dans 4466, sans mélanger ascenseur et confiture.
4459 — Deuxième variante de balance fusionnée dans 4454 ; pesées avec récipient dans 4464.
4461 — Deuxième variante de charge regroupée dans 4466.
4462 — Troisième série de conversions regroupée dans 4457 et 4458 ; unités et repères dans 4452.
''')
