from pathlib import Path
D=Path(__file__).resolve().parent
def save(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf8')
save('cours_319.txt',r'''
Titre: Utiliser les fractions

<!-- optitab:1 -->
::: objectifs
- Placer et lire des fractions sur une demi-droite graduée.
- Reconnaître des fractions égales et comparer des fractions.
- Additionner et soustraire des parts de même taille.
- Changer de partage quand un dénominateur est un multiple connu de l'autre.
- Trouver une fraction unitaire d'une quantité ou d'une grandeur.
:::

## I. Une fraction est un nombre

Une demi-droite graduée part de 0 et se prolonge dans un sens. La longueur entre 0 et 1 est l'**unité**. Si chaque unité est partagée en quatre intervalles égaux, chaque pas vaut un quart.

[IMAGE_1]

::: methode Placer ou lire un point
Pour placer $\frac{7}{4}$, compter sept pas d'un quart depuis 0 : quatre pas amènent à 1, puis trois autres au point A. Son **abscisse**, c'est-à-dire le nombre qui repère sa position, est $\frac{7}{4}$.

Le même point est repéré par $1+\frac{3}{4}$ et par $2-\frac{1}{4}$.
:::

::: attention Compter les intervalles
Entre 0 et 1, quatre intervalles sont délimités par cinq traits. Compter les espaces entre les traits, puis vérifier les entiers repérés. La valeur de $\frac{3}{2}$ ne change pas si l'on utilise des graduations en quarts : on le place au sixième pas d'un quart.
:::

## II. Deux écritures pour le même nombre

On partage chacune des quatre parts d'une bande en deux. Les quarts deviennent des huitièmes, deux fois plus petits. Pour garder la même longueur, il faut deux fois plus de parts.

[IMAGE_2]

::: propriete Changer le partage sans changer la quantité
Trois quarts couvrent la même longueur que six huitièmes : $\frac{3}{4}=\frac{6}{8}$. On a multiplié **le numérateur et le dénominateur par le même nombre**, ici 2.

À l'inverse, regrouper les huitièmes par deux permet de retrouver les quarts.
:::

::: exemple Même point
$\frac{3}{2}$, $\frac{6}{4}$, $\frac{9}{6}$ et $\frac{15}{10}$ désignent le même nombre. Une moitié fait deux quarts, trois sixièmes ou cinq dixièmes. Les points se superposent sur une même demi-droite.
:::

## III. Comparer des fractions

::: methode Choisir une comparaison adaptée
- **Même dénominateur** : les parts sont identiques ; comparer combien on en prend. Ainsi $\frac{3}{7}<\frac{5}{7}$.
- **Même numérateur positif** : plus le partage est fin, plus la part est petite. Ainsi $\frac{5}{6}>\frac{5}{8}$.
- **Un dénominateur multiple de l'autre** : écrire les deux fractions avec les mêmes parts. Comme $8=2\times4$, cinq quarts font dix huitièmes : $\frac{5}{4}=\frac{10}{8}>\frac{9}{8}$.
:::

[IMAGE_3]

Pour ranger plusieurs fractions, les placer sur une même demi-droite ou les écrire avec les mêmes parts. Un point situé plus à droite représente un nombre plus grand.

## IV. Additionner ou soustraire

::: methode Des parts de même taille
Avec le même dénominateur, ajouter ou retirer les **nombres de parts**. Le nom des parts reste le même.

$\frac{4}{9}+\frac{2}{9}=\frac{6}{9}$ et $\frac{7}{8}-\frac{3}{8}=\frac{4}{8}$.
:::

[IMAGE_4]

::: methode Changer de partage si nécessaire
Pour calculer $\frac{1}{2}+\frac{3}{8}$, exprimer la moitié en huitièmes. Une moitié contient quatre huitièmes : $\frac{1}{2}=\frac{4}{8}$. On réunit quatre huitièmes et trois huitièmes.

$$\frac{1}{2}+\frac{3}{8}=\frac{7}{8}$$
:::

[IMAGE_5]

Pour soustraire $\frac{5}{6}-\frac{1}{12}$, partager chaque sixième en deux : cinq sixièmes font dix douzièmes. On retire un douzième.

$$\frac{5}{6}-\frac{1}{12}=\frac{9}{12}$$

::: exemple Compléter jusqu'à 1
Une unité fait neuf neuvièmes. Il manque quatre neuvièmes après cinq neuvièmes : $\frac{5}{9}+\frac{4}{9}=1$. De même $1-\frac{2}{9}=\frac{7}{9}$. Deux quarts font une moitié ; deux moitiés font une unité.
:::

::: attention Ne pas ajouter les dénominateurs
Un quart et un quart donnent deux quarts, donc une moitié. Les parts restent des quarts. Pour des dénominateurs différents, commencer par expliquer le changement de taille des parts. Ici, on travaille les cas où un dénominateur est un multiple connu de l'autre.
:::

## V. Prendre une fraction unitaire d'une quantité

Une fraction **unitaire** a 1 pour numérateur. Prendre un cinquième d'une quantité, c'est la partager en cinq groupes égaux et prendre un groupe.

::: exemple Une collection de 30 billes
Pour trouver un cinquième de trente billes, on forme cinq groupes égaux. Chaque groupe contient six billes, car $30\div5=6$. Un cinquième des trente billes représente donc six billes.
:::

[IMAGE_6]

Pour trouver le quart de dix mètres, on peut prendre la moitié de la moitié : la moitié de dix mètres fait cinq mètres, puis la moitié de cinq mètres fait deux mètres et demi.

::: retenir
Repérer l'unité et ses intervalles. Des écritures différentes peuvent repérer le même point. Pour comparer ou calculer, garder la même unité et justifier des parts de même taille. Pour une fraction unitaire d'une quantité, partager cette quantité en groupes égaux.
:::
''')
save('fiche_257.txt',r'''
Titre: Utiliser les fractions

<!-- optitab:1 -->
::: retenir Repérer
Si chaque unité est partagée en quatre, chaque pas vaut un quart. $\frac{7}{4}$ se place sept pas après 0 ; c'est aussi $1+\frac{3}{4}$. Compter les intervalles, pas les traits.
:::

[IMAGE_1]

::: methode Comparer
- Même dénominateur : comparer les numérateurs.
- Même numérateur positif : les parts du partage le plus fin sont les plus petites.
- Un dénominateur multiple de l'autre : utiliser les mêmes parts. $\frac{3}{4}=\frac{6}{8}$.
:::

::: methode Calculer
Avec les mêmes parts, additionner ou soustraire les numérateurs. $\frac{3}{8}+\frac{2}{8}=\frac{5}{8}$.

Changer de partage avant de calculer : $\frac{1}{2}=\frac{2}{4}$, donc $\frac{1}{2}+\frac{1}{4}=\frac{3}{4}$.
:::

::: attention Fraction d'une quantité
Un tiers de douze objets : partager douze en trois groupes de quatre. Un tiers de la collection représente quatre objets. Préciser toujours de quel tout on prend une fraction.
:::
''')
EX=[]
def ex(id,title,diff,statement,qs,answers,error):
 steps=[]
 for i,(t,m,ss,r) in enumerate(qs,1):
  steps+=['## Question '+str(i)+' : '+t,'','::: methode',m,':::','']
  for h,v in ss:steps+=['::: etape '+h,v,':::','']
  steps+=['::: resultat',r,':::','']
 EX.append(f'=== {title}\nId: {id}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n'+statement.strip()+'\n\nÉtapes:\n<!-- optitab:1 -->\n'+'\n'.join(steps)+'\n::: attention Erreur fréquente\n'+error+'\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{i}. {a}' for i,a in enumerate(answers,1)))

ex(4377,'Découverte - Lire des points en quarts','easy',r'''
Sur cette portion de demi-droite, les entiers sont repérés et les intervalles sont réguliers.

[IMAGE_1]

1. Combien d'intervalles y a-t-il entre 0 et 1 ? Quelle fraction d'unité représente un intervalle ?
2. Donner l'abscisse de A et celle de B sous forme de fractions.
3. Écrire l'abscisse de B comme un entier plus une fraction inférieure à 1, puis comme 3 moins une fraction. Quel point est le plus à droite ?
''',[
('Lire le pas',"Observer la longueur de 0 à 1.",[("Quatre espaces",r'On compte quatre intervalles égaux entre 0 et 1. Chaque intervalle vaut $\frac{1}{4}$ d’unité.')],r'Quatre intervalles ; un pas vaut $\frac{1}{4}$.'),
('Compter depuis zéro',"Le numérateur compte les pas d'un quart depuis 0.",[("Deux positions",'A est au troisième pas et B au neuvième pas depuis 0.\n\n[IMAGE_2]')],r'A a pour abscisse $\frac{3}{4}$ ; B a pour abscisse $\frac{9}{4}$.'),
('Nommer la même position',"B est un quart après 2 et trois quarts avant 3.",[("Deux écritures",r'Deux unités font huit quarts ; avec le quart suivant, cela fait neuf quarts. Trois unités font douze quarts ; retirer trois quarts laisse neuf quarts.')],r'$\frac{9}{4}=2+\frac{1}{4}=3-\frac{3}{4}$. B est le plus à droite.')],
[r'Quatre ; $\frac{1}{4}$.',r'A : $\frac{3}{4}$ ; B : $\frac{9}{4}$.',r'$2+\frac{1}{4}=3-\frac{3}{4}$ ; B.'],"Cinq traits entre 0 et 1 délimitent quatre intervalles : le pas se lit dans les espaces.")

ex(4378,'Découverte - Placer des fractions sur trois portions','easy',r'''
Les portions suivantes appartiennent à des demi-droites graduées. Les graduations sont régulières : la première en tiers, les deux autres en dixièmes.

[IMAGE_1]

1. Sur la première portion, placer C d'abscisse $\frac{2}{3}$ et D d'abscisse $\frac{8}{3}$.
2. Donner deux autres écritures de l'abscisse de D : avec un entier plus une fraction, puis avec un entier moins une fraction.
3. Sur la deuxième portion, placer E d'abscisse $5+\frac{7}{10}$. Sur la troisième, placer F d'abscisse $\frac{37}{10}$. Expliquer depuis quel entier compter les pas.
''',[
('Compter les tiers',"Chaque intervalle de la première portion vaut un tiers.",[("Deux points",'C se place deux pas après 0. D se place huit pas après 0 : six pas amènent à 2, puis deux pas supplémentaires.')],r'C : $\frac{2}{3}$ ; D : $\frac{8}{3}$.'),
('Trouver des entiers voisins',"D est deux tiers après 2 et un tiers avant 3.",[("Même point",r'Deux unités font six tiers et trois unités font neuf tiers. Huit tiers, c’est donc $2+\frac{2}{3}$ ou $3-\frac{1}{3}$.')],r'$\frac{8}{3}=2+\frac{2}{3}=3-\frac{1}{3}$.'),
('Partir de l’entier repéré',"Sur les zooms, garder la valeur du pas et lire l'entier de départ.",[("Dixièmes",r'E se place sept pas après 5 : son abscisse est $\frac{57}{10}$. Trente-sept dixièmes font trois unités et sept dixièmes ; F se place sept pas après 3.'+'\n\n[IMAGE_2]')],r'E : $5+\frac{7}{10}=\frac{57}{10}$ ; F : $\frac{37}{10}=3+\frac{7}{10}$.')],
[r'C : deuxième pas après 0 ; D : deuxième pas après 2.',r'$2+\frac{2}{3}=3-\frac{1}{3}$.',r'E : sept pas après 5 ; F : sept pas après 3.'],"Une portion qui commence à 5 ne recommence pas à zéro : sept pas après 5 ne donnent pas sept dixièmes.")

ex(4390,'Découverte - Changer de partage sans changer de longueur','easy',r'''
Les deux bandes ont la même longueur unité. La première est partagée en quarts, la seconde en huitièmes.

[IMAGE_1]

1. Colorier trois quarts de la première bande. Combien de huitièmes faut-il colorier sur la seconde pour obtenir la même longueur ?
2. Compléter $\frac{\square}{8}=\frac{7}{2}$ en expliquant combien de huitièmes contient une moitié.
3. Parmi $\frac{2}{3}$, $\frac{5}{4}$, $\frac{9}{6}$, $\frac{15}{10}$ et $\frac{6}{4}$, retrouver toutes les fractions égales à $\frac{3}{2}$. Justifier par la taille des parts.
''',[
('Partager chaque quart en deux',"Deux huitièmes couvrent exactement un quart.",[("Trois fois deux",r'Trois quarts donnent $3\times2=6$ huitièmes. La longueur coloriée reste la même.'+'\n\n[IMAGE_2]')],r'$\frac{3}{4}=\frac{6}{8}$.'),
('Passer des moitiés aux huitièmes',"Une moitié contient quatre huitièmes.",[("Sept moitiés",r'Il faut $7\times4=28$ huitièmes pour représenter sept moitiés.')],r'$\frac{28}{8}=\frac{7}{2}$ ; le nombre manquant est 28.'),
('Reconnaître trois moitiés',"Remplacer chaque moitié par le nombre de petites parts qu'elle contient.",[("Quarts, sixièmes, dixièmes",r'Une moitié vaut deux quarts, trois sixièmes ou cinq dixièmes. Trois moitiés donnent donc six quarts, neuf sixièmes et quinze dixièmes. Deux tiers sont inférieurs à 1 ; cinq quarts ne sont pas six quarts.')],r'$\frac{9}{6}$, $\frac{15}{10}$ et $\frac{6}{4}$ sont égales à $\frac{3}{2}$.')],
[r'Six huitièmes.',r'28.',r'$\frac{9}{6}$, $\frac{15}{10}$ et $\frac{6}{4}$.'],"Pour garder la même quantité avec des parts plus petites, il faut davantage de parts : changer les deux nombres de façon cohérente.")

ex(4386,'Entraînement - Choisir une méthode de comparaison','medium',r'''
Les deux bandes représentent la même unité. Les zones bleues représentent cinq douzièmes et cinq huitièmes.

[IMAGE_1]

1. Comparer $\frac{5}{12}$ et $\frac{5}{8}$. Expliquer l'effet de la taille des parts.
2. Comparer $\frac{7}{4}$ et $\frac{19}{12}$ en les exprimant en douzièmes.
3. Ranger dans l'ordre croissant $\frac{4}{5}$, $\frac{1}{5}$ et $\frac{7}{5}$. Puis placer 1 dans ce rangement.
''',[
('Comparer la taille des parts',"Même numérateur : cinq parts, mais pas la même taille de part.",[("Plus de découpes",'Partager une unité en douze donne des parts plus petites que la partager en huit. Cinq douzièmes sont donc plus petits que cinq huitièmes.\n\n[IMAGE_2]')],r'$\frac{5}{12}<\frac{5}{8}$.'),
('Utiliser des douzièmes',"Chaque quart contient trois douzièmes.",[("Vingt et un contre dix-neuf",r'Comme $12=3\times4$, sept quarts font $7\times3=21$ douzièmes. On compare alors vingt et un douzièmes à dix-neuf douzièmes.')],r'$\frac{7}{4}=\frac{21}{12}>\frac{19}{12}$.'),
('Ranger les nombres de cinquièmes',"Des parts identiques se comparent avec leurs numérateurs.",[("Ajouter l’unité",r'Une unité vaut $\frac{5}{5}$. Les nombres de cinquièmes se rangent ainsi : $1<4<5<7$.')],r'$\frac{1}{5}<\frac{4}{5}<1<\frac{7}{5}$.')],
[r'$\frac{5}{12}<\frac{5}{8}$.',r'$\frac{7}{4}>\frac{19}{12}$.',r'$\frac{1}{5}<\frac{4}{5}<1<\frac{7}{5}$.'],"Un dénominateur plus grand donne des parts plus petites ; on ne compare pas les dénominateurs comme s'ils étaient des quantités prises.")

ex(4382,'Entraînement - Réunir des fractions','medium',r'''
Une bande entière représente une unité ; elle est divisée en huit parts égales.

[IMAGE_1]

1. Représenter puis calculer $\frac{3}{8}+\frac{2}{8}$. Expliquer pourquoi le dénominateur reste 8.
2. Calculer $\frac{2}{5}+\frac{3}{5}$, puis $\frac{1}{4}+\frac{1}{4}$ et $\frac{1}{2}+\frac{1}{2}$.
3. Calculer $\frac{3}{2}+\frac{7}{4}$ en expliquant le passage des moitiés aux quarts. Décomposer le résultat en un entier et une fraction inférieure à 1.
''',[
('Réunir les mêmes parts',"On ajoute les nombres de huitièmes, pas les tailles des parts.",[("Trois puis deux",r'$3+2=5$. On colorie trois cases, puis deux autres, sans compter une case deux fois.'+'\n\n[IMAGE_2]')],r'$\frac{3}{8}+\frac{2}{8}=\frac{5}{8}$.'),
('Reconnaître des regroupements usuels',"Cinq cinquièmes font une unité ; deux quarts font une moitié.",[("Trois sommes",r'$\frac{2}{5}+\frac{3}{5}=\frac{5}{5}=1$. Deux quarts donnent $\frac{2}{4}=\frac{1}{2}$. Deux moitiés donnent $\frac{2}{2}=1$.')],r'Les résultats sont 1, $\frac{1}{2}$ et 1.'),
('Passer aux quarts',"Chaque moitié contient deux quarts.",[("Six quarts puis sept",r'Trois moitiés font six quarts : $\frac{3}{2}=\frac{6}{4}$. On réunit six quarts et sept quarts : $\frac{6}{4}+\frac{7}{4}=\frac{13}{4}$.'),("Unités complètes",r'$13=3\times4+1$, donc $\frac{13}{4}=3+\frac{1}{4}$.')],r'$\frac{3}{2}+\frac{7}{4}=\frac{13}{4}=3+\frac{1}{4}$.')],
[r'$\frac{5}{8}$.',r'1 ; $\frac{1}{2}$ ; 1.',r'$\frac{13}{4}=3+\frac{1}{4}$.'],"On ne peut réunir directement que des parts de même taille. Une moitié doit devenir deux quarts avant d'ajouter des quarts.")

ex(4383,'Entraînement - Retirer et compléter des fractions','medium',r'''
La bande entière est l'unité ; le modèle est partagé en douze parts égales.

[IMAGE_1]

1. Calculer $\frac{7}{10}-\frac{4}{10}$ et $1-\frac{2}{9}$. Quelle fraction faut-il ajouter à $\frac{5}{9}$ pour obtenir 1 ?
2. Représenter puis calculer $\frac{5}{6}-\frac{1}{12}$ en expliquant le changement de partage.
3. Calculer $\frac{11}{4}-\frac{7}{20}$ en utilisant des vingtièmes. Décomposer le résultat en un entier et une fraction inférieure à 1.
''',[
('Retirer ou compléter des parts identiques',"Une unité se réécrit avec le dénominateur utile.",[("Dixièmes puis neuvièmes",r'Sept dixièmes moins quatre dixièmes donnent trois dixièmes. Une unité fait neuf neuvièmes ; en retirer deux laisse sept neuvièmes. Après cinq neuvièmes, il en manque $9-5=4$.')],r'$\frac{3}{10}$ ; $\frac{7}{9}$ ; il faut ajouter $\frac{4}{9}$.'),
('Couper chaque sixième en deux',"Un sixième contient deux douzièmes.",[("Dix douzièmes moins un",r'Cinq sixièmes font $5\times2=10$ douzièmes. On en retire un : $10-1=9$.'+'\n\n[IMAGE_2]')],r'$\frac{5}{6}-\frac{1}{12}=\frac{9}{12}$.'),
('Passer des quarts aux vingtièmes',"Chaque quart contient cinq vingtièmes, car vingt vaut cinq fois quatre.",[("Cinquante-cinq puis quarante-huit",r'Onze quarts font $11\times5=55$ vingtièmes. On en retire sept : $55-7=48$. Le résultat vaut $\frac{48}{20}$.'),("Décomposer",r'$48=2\times20+8$, donc $\frac{48}{20}=2+\frac{8}{20}$. On peut aussi regrouper les vingtièmes par quatre : $\frac{48}{20}=\frac{12}{5}=2+\frac{2}{5}$.')],r'$\frac{11}{4}-\frac{7}{20}=\frac{48}{20}=2+\frac{8}{20}$.')],
[r'$\frac{3}{10}$ ; $\frac{7}{9}$ ; $\frac{4}{9}$.',r'$\frac{9}{12}$.',r'$\frac{48}{20}=2+\frac{8}{20}$, ou $2+\frac{2}{5}$.'],"Avant de retirer un douzième à des sixièmes, transformer les sixièmes en douzièmes ; les dénominateurs ne se soustraient pas.")

ex(4381,'Problème - Prendre une seule part égale','hard',r'''
On prépare du matériel pour plusieurs ateliers. Une boîte contient douze œufs ; on en utilise un tiers. Un sac contient 500 g de farine ; on en utilise un dixième. Une corde de 10 m doit être partagée en quatre longueurs égales.

[IMAGE_1]

1. Combien d'œufs utilise-t-on ? Expliquer avec des groupes égaux.
2. Quelle masse de farine utilise-t-on ? Vérifier que dix portions de cette masse reconstituent les 500 g.
3. Quelle longueur mesure un quart de la corde ? Raisonner en prenant la moitié de la moitié, puis vérifier avec les quatre longueurs.
''',[
('Partager les œufs en trois groupes',"Un tiers signifie un seul groupe parmi trois groupes égaux.",[("Douze partagés par trois",r'$12\div3=4$. Chacun des trois groupes contient quatre œufs.'+'\n\n[IMAGE_2]')],'On utilise quatre œufs.'),
('Partager la masse en dix',"Un dixième est une des dix parts égales de la masse initiale.",[("Masse d’une portion",r'$500\div10=50$. Une portion pèse 50 g. Vérification : $10\times50=500$.')],'On utilise 50 g de farine.'),
('Prendre deux moitiés successives',"Un quart est la moitié d'une moitié de la longueur initiale.",[("Deux partages",'La moitié de 10 m mesure 5 m. La moitié de 5 m mesure 2 m et demi, soit 2 m 50 cm.'),("Vérification",'Deux longueurs de 2 m et demi font 5 m ; quatre de ces longueurs font 10 m.')],'Un quart de la corde mesure 2 m et demi, soit 2 m 50 cm.')],
['Quatre œufs.','50 g.','2 m et demi, soit 2 m 50 cm.'],"La fraction unitaire porte sur le tout annoncé. On partage la quantité totale selon le dénominateur ; on ne retire pas simplement ce nombre.")

ex(4387,'Problème - Mesurer avec une bande unité','hard',r'''
La bande unité est partagée en quatre intervalles égaux. Le segment AB utilise le même petit pas. Le dessin est un modèle de reports, à lire sans mesurer en centimètres sur l'écran.

[IMAGE_1]

1. Combien de petits pas contient AB ? Donner sa longueur en fraction d'unité.
2. Écrire cette longueur avec un entier et une fraction inférieure à 1. Quelle longueur manque-t-il pour atteindre trois unités ?
3. On prolonge AB d'une demi-unité. Quelle est la nouvelle longueur en quarts ? La situer par rapport à trois unités.
''',[
('Compter des pas identiques',"Chaque petit intervalle vaut un quart d'unité.",[("Onze intervalles",'On compte onze intervalles entre A et B, de même longueur que chacun des quatre intervalles de la bande unité.')],r'AB mesure $\frac{11}{4}$ d’unité.'),
('Former des unités complètes',"Quatre quarts font une unité ; douze quarts font trois unités.",[("Deux unités et trois quarts",r'$11=2\times4+3$, donc $\frac{11}{4}=2+\frac{3}{4}$. Pour atteindre trois unités, il manque un quart.'+'\n\n[IMAGE_2]')],r'$2+\frac{3}{4}$ ; il manque $\frac{1}{4}$ d’unité.'),
('Ajouter deux quarts',"Une demi-unité vaut deux quarts d'unité.",[("Prolongement",r'$\frac{1}{2}=\frac{2}{4}$. Alors $\frac{11}{4}+\frac{2}{4}=\frac{13}{4}$. Treize quarts font trois unités et un quart.')],r'Nouvelle longueur : $\frac{13}{4}=3+\frac{1}{4}$, supérieure à trois unités.')],
[r'$\frac{11}{4}$ d’unité.',r'$2+\frac{3}{4}$ ; manque $\frac{1}{4}$.',r'$\frac{13}{4}=3+\frac{1}{4}$.'],"Garder le même petit pas pour la bande unité et pour AB ; ne pas confondre le nombre de traits avec le nombre d'intervalles.")

ex(4389,'Problème - Préparer puis servir des tartes','hard',r'''
Deux tartes identiques sont découpées chacune en six parts égales. On sert d'abord sept parts, puis un tiers de tarte supplémentaire. Toutes les fractions se rapportent à une tarte entière de départ.

[IMAGE_1]

1. Écrire la quantité initiale en sixièmes. Après le premier service, quelle fraction de tarte reste-t-il ?
2. Combien de sixièmes représente le tiers servi ensuite ? Quelle fraction de tarte reste-t-il à la fin ?
3. Vérifier en additionnant tout ce qui a été servi et tout ce qui reste. La moitié des deux tartes initiales a-t-elle été servie, ou davantage ?
''',[
('Écrire les deux tartes avec les mêmes parts',"Une tarte fait six sixièmes ; deux tartes font douze sixièmes.",[("Premier service",r'$\frac{12}{6}-\frac{7}{6}=\frac{5}{6}$. Il reste cinq parts, moins d’une tarte.')],r'Au départ : $\frac{12}{6}$ ; après le premier service : $\frac{5}{6}$ de tarte.'),
('Passer du tiers aux sixièmes',"Un tiers contient deux sixièmes.",[("Second service",r'$\frac{1}{3}=\frac{2}{6}$. On retire encore deux parts : $\frac{5}{6}-\frac{2}{6}=\frac{3}{6}$.'+'\n\n[IMAGE_2]')],r'Il reste $\frac{3}{6}=\frac{1}{2}$ tarte.'),
('Reconstituer le départ',"Compter les sept premières parts, les deux suivantes et les trois restantes.",[("Total",r'$7+2+3=12$. En fractions de tarte : $\frac{7}{6}+\frac{2}{6}+\frac{3}{6}=\frac{12}{6}=2$.'),("Comparer au bon tout",r'La moitié des deux tartes initiales représente une tarte, soit six sixièmes. Neuf sixièmes ont été servis : c’est davantage.')],r'Total : deux tartes ; neuf sixièmes servis, davantage que la moitié du stock initial.')],
[r'$\frac{12}{6}$ puis $\frac{5}{6}$.',r'$\frac{2}{6}$ servis ensuite ; reste $\frac{3}{6}=\frac{1}{2}$.','Deux tartes au total ; davantage que la moitié du stock initial.'],"Le tiers servi ensuite est un tiers d'une tarte entière, pas un tiers des cinq parts restantes.")

ex(4391,'Synthèse - Répartir un ruban de vingt-quatre mètres','hard',r'''
Un ruban mesure 24 m. Nadia reçoit la moitié du ruban initial, Sam en reçoit le quart et Chloé reçoit le reste. Toutes les fractions de cet exercice concernent le ruban initial de 24 m.

[IMAGE_1]

1. Calculer les longueurs reçues par Nadia et par Sam. Quelle fraction du ruban initial ont-ils reçue ensemble ?
2. Déterminer la longueur de Chloé et sa fraction du ruban initial. Vérifier le total.
3. Nadia donne ensuite à Chloé un quart du ruban initial. Quelles longueurs chacun possède-t-il alors ? Donner les fractions correspondantes et vérifier que la longueur totale est conservée.
''',[
('Trouver les deux parts unitaires',"Partager 24 en deux pour la moitié, en quatre pour le quart.",[("Longueurs",r'$24\div2=12$ et $24\div4=6$. Nadia reçoit 12 m, Sam reçoit 6 m.'),("Fraction réunie",r'Une moitié vaut deux quarts. Avec le quart de Sam : $\frac{1}{2}+\frac{1}{4}=\frac{3}{4}$.')],r'Nadia : 12 m ; Sam : 6 m ; ensemble $\frac{3}{4}$ du ruban initial.'),
('Calculer le reste',"Retirer du total les deux longueurs déjà distribuées.",[("Chloé",r'$12+6=18$, puis $24-18=6$. Il reste un quart, car $1-\frac{3}{4}=\frac{1}{4}$.'+'\n\n[IMAGE_2]'),("Contrôle",r'$12+6+6=24$. Tout le ruban est distribué.')],r'Chloé reçoit 6 m, soit $\frac{1}{4}$ du ruban initial.'),
('Transférer une part sans changer le tout',"Un quart du ruban initial représente encore six mètres.",[("Après le don",r'Nadia garde $12-6=6$ m ; Sam garde ses 6 m ; Chloé a $6+6=12$ m.'),("Fractions et total",r'Nadia et Sam ont chacun un quart du ruban initial ; Chloé en a une moitié. Vérification : $6+6+12=24$ et $\frac{1}{4}+\frac{1}{4}+\frac{1}{2}=1$.')],r'Nadia : 6 m et $\frac{1}{4}$ ; Sam : 6 m et $\frac{1}{4}$ ; Chloé : 12 m et $\frac{1}{2}$.')],
['Nadia : 12 m ; Sam : 6 m ; ensemble trois quarts.',r'Chloé : 6 m, soit $\frac{1}{4}$.',r'Après le don : 6 m, 6 m, 12 m ; $\frac{1}{4}$, $\frac{1}{4}$, $\frac{1}{2}$.'],"Le quart donné par Nadia est celui des 24 m de départ : ce n'est pas le quart de ses seuls 12 m.")

save('exercices.txt','\n\n===\n\n'.join(EX)+'\n\n===')
save('exercices_retires.txt','''4379 # Comparaison à l’unité déjà travaillée dans 317 et intégrée à 4386.
4380 # Même dénominateur intégré au rangement de 4386.
4384 # Complément à l’unité intégré à 4383.
4385 # Repérage intégré et enrichi dans 4377 et 4378 ; deux anciennes images à sauvegarder.
4388 # Fraction d’une grandeur intégrée à 4381 et à la synthèse 4391.''')
