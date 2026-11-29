from pathlib import Path
D=Path(__file__).resolve().parent
def save(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf8')
save('cours_321.txt',r'''
Titre: Comparer, encadrer et arrondir les décimaux

<!-- optitab:1 -->
::: objectifs
- Comparer et ranger des fractions décimales et des écritures à virgule.
- Donner la partie entière et encadrer entre deux entiers consécutifs.
- Lire, placer et intercaler des nombres sur une demi-droite graduée.
- Arrondir à l'entier le plus proche, y compris dans le cas d'égalité des distances.
:::

## I. Comparer rang par rang

Deux rubans mesurent $3{,}5$ m et $3{,}45$ m. Le deuxième nombre a plus de chiffres, mais cela ne prouve pas qu'il est plus grand. Il faut comparer les **mêmes rangs**.

::: methode Commencer par la gauche
Comparer les parties entières, puis les dixièmes et, si nécessaire, les centièmes. Au premier rang différent, on peut décider.

Dans $3{,}5$ et $3{,}45$, les parties entières valent 3. Cinq dixièmes dépassent quatre dixièmes : $3{,}5>3{,}45$.
:::

On peut aussi écrire $3{,}5=3{,}50$. Après les trois unités, on compare cinquante centièmes à quarante-cinq centièmes.

[IMAGE_1]

::: exemple Le premier rang qui décide
$6{,}08<6{,}8$ : même partie entière, mais zéro dixième contre huit dixièmes. En revanche $12{,}34>9{,}99$ : les parties entières suffisent pour décider.
:::

::: attention Le nombre de chiffres ne décide pas
Les chiffres après la virgule ne forment pas un entier séparé. Comparer « 45 » et « 5 » ne permet pas de comparer $3{,}45$ et $3{,}5$.
:::

## II. Comparer des fractions décimales et ranger

::: methode Utiliser la même taille de part
Pour comparer $\frac{67}{10}$ et $\frac{607}{100}$, transformer les dixièmes en centièmes. Un dixième contient dix centièmes ; soixante-sept dixièmes en contiennent six cent soixante-dix.

$\frac{67}{10}=\frac{670}{100}$.

Comme $670>607$, on obtient $\frac{67}{10}>\frac{607}{100}$.
:::

Ces deux quantités contiennent six unités entières. Il reste soixante-dix centièmes pour la première, contre sept centièmes pour la seconde.

[IMAGE_2]

::: methode Ranger des écritures différentes
Passer par une même écriture, puis comparer. Par exemple $\frac{209}{100}=2{,}09$. Ainsi les trois nombres $2{,}12$, $\frac{209}{100}$ et $2{,}6$ se rangent dans l'ordre croissant :

$$2{,}09<2{,}12<2{,}6$$

Pour l'ordre décroissant, les lire du plus grand au plus petit.
:::

[IMAGE_3]

## III. Partie entière et encadrement

::: definition La partie entière
La partie entière compte les unités complètes. Celle de $17{,}48$ est 17 ; celle de $0{,}85$ est 0. Si le nombre est déjà entier, sa partie entière est ce nombre : celle de $4{,}00$ est 4.
:::

::: methode Trouver les deux entiers voisins
$17{,}48$ est plus grand que 17 et plus petit que 18. On écrit $17<17{,}48<18$. Les bornes 17 et 18 sont **consécutives**, c'est-à-dire qu'elles se suivent.

De même, $6<\frac{67}{10}<7$.
:::

[IMAGE_4]

::: attention Si le nombre vaut exactement la borne
Un encadrement strict n'est pas possible quand le nombre est lui-même entier. Pour $4{,}00=4$, écrire $4\leq4{,}00<5$. Le signe $\leq$ signifie « inférieur ou égal ».
:::

## IV. Intercaler et lire une graduation

**Intercaler**, c'est trouver un nombre strictement compris entre deux nombres donnés.

::: methode Affiner en centièmes
Entre $2{,}4$ et $2{,}5$, penser $2{,}40$ et $2{,}50$. On peut choisir $2{,}45$.

$$2{,}40<2{,}45<2{,}50$$

Entre $\frac{14}{10}$ et $\frac{15}{10}$, choisir par exemple $\frac{145}{100}$ : les bornes valent cent quarante et cent cinquante centièmes.
:::

[IMAGE_5]

Sur une demi-droite, lire le pas avant de compter. Si les graduations vont de dixième en dixième, le milieu de l'intervalle entre $5{,}4$ et $5{,}5$ représente $5{,}45$.

Dans ce chapitre, on travaille jusqu'aux centièmes. Entre deux centièmes consécutifs, il n'y a pas de nombre différent écrit avec au plus deux chiffres après la virgule ; cela ne signifie pas que les deux nombres sont égaux.

## V. Arrondir à l'entier le plus proche

::: definition Une valeur approchée
L'arrondi à l'entier est l'entier le plus proche du nombre. L'arrondi sert à estimer ; il ne remplace pas la valeur exacte.
:::

::: methode Regarder les dixièmes
- Si le chiffre des dixièmes est 0, 1, 2, 3 ou 4, garder la partie entière.
- S'il est 5, 6, 7, 8 ou 9, prendre l'entier suivant.
- Au milieu exact, on choisit l'entier supérieur : l'arrondi de $12{,}5$ est 13.
:::

[IMAGE_6]

L'arrondi de $7{,}3$ est 7 ; celui de $7{,}83$ est 8. Celui de $9{,}8$ est 10 : on peut changer de dizaine. Pour $0{,}49$, l'arrondi est 0 ; pour $0{,}5$, c'est 1.

::: attention Partie entière et arrondi diffèrent
La partie entière de $7{,}83$ est 7, mais son arrondi à l'entier est 8. Deux nombres différents peuvent aussi avoir le même arrondi : $4{,}05$ et $4{,}40$ s'arrondissent tous les deux à 4.
:::

::: retenir
Comparer les mêmes rangs ou les mêmes parts. Pour ranger, choisir une écriture commune. La partie entière donne les unités complètes ; l'encadrement utilise deux entiers voisins. Pour intercaler, vérifier les deux inégalités. Pour arrondir à l'entier, chercher le plus proche ; au milieu, choisir celui du dessus.
:::
''')
save('fiche_259.txt',r'''
Titre: Comparer, encadrer et arrondir les décimaux

<!-- optitab:1 -->
::: methode Comparer et ranger
Comparer parties entières, puis dixièmes, puis centièmes. $3{,}5=3{,}50>3{,}45$.

Pour les fractions : $\frac{67}{10}=\frac{670}{100}$, donc $\frac{67}{10}>\frac{607}{100}$. Ranger du plus petit au plus grand pour l'ordre croissant ; inversement pour l'ordre décroissant.
:::

::: retenir Partie entière et encadrement
Pour $17{,}48$, la partie entière est 17 et $17<17{,}48<18$. Si le nombre est entier : $4\leq4{,}00<5$.
:::

::: methode Intercaler
Entre $2{,}4$ et $2{,}5$, choisir $2{,}45$ et vérifier : $2{,}40<2{,}45<2{,}50$.
:::

[IMAGE_1]

::: methode Arrondir à l'entier
Chiffre des dixièmes de 0 à 4 : garder la partie entière. De 5 à 9 : prendre l'entier suivant. Au milieu, arrondir vers l'entier supérieur.
:::

::: attention
Partie entière de $7{,}83$ : 7 ; arrondi : 8. L'arrondi est approché ; il ne permet pas de retrouver une valeur exacte.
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

ex(4407,'Découverte - Comparer les mêmes rangs','easy',r'''
Deux rubans mesurent $3{,}5$ m et $3{,}45$ m. Les grilles représentent seulement les petites parts après les trois mètres entiers : chaque grille entière vaut un mètre.

[IMAGE_1]

1. Écrire $3{,}5$ avec deux chiffres après la virgule. Après les trois unités, combien de centièmes contient chacun des deux nombres ?
2. Donner la comparaison correcte et dire quel ruban est le plus long.
3. Quel est le premier rang qui permet de décider ? Pourquoi comparer seulement les entiers 45 et 5 serait-il une erreur ?
''',[
('Donner la même taille aux petites parts',"Cinq dixièmes font cinquante centièmes.",[("Deux écritures",r'$3{,}5=3{,}50$. Après les trois unités, le premier nombre contient 50 centièmes et le second 45 centièmes.')],r'$3{,}50$ ; 50 centièmes contre 45 centièmes.'),
('Comparer les quantités restantes',"Les parties entières sont identiques ; comparer les centièmes.",[("Cinquante dépasse quarante-cinq",r'Comme $50>45$, cinq dixièmes dépassent quarante-cinq centièmes.'+'\n\n[IMAGE_2]')],r'$3{,}5>3{,}45$ ; le ruban de $3{,}5$ m est le plus long.'),
('Repérer le rang décisif',"Comparer les dixièmes avec les dixièmes.",[("Cinq contre quatre",'Le premier rang différent est celui des dixièmes : 5 contre 4. Les nombres 45 et 5 n’expriment pas ici la même taille de part ; les comparer directement ne convient pas.')],'Le rang des dixièmes décide : cinq dixièmes dépassent quatre dixièmes.')],
[r'$3{,}50$ ; 50 contre 45 centièmes.',r'$3{,}5>3{,}45$ ; premier ruban.','Les dixièmes : 5 contre 4.'],"Un nombre n'est pas plus grand parce qu'il a plus de chiffres après la virgule.")

ex(4408,'Découverte - Comparer des écritures différentes','easy',r'''
Les grilles montrent les petites parts de deux quantités qui contiennent chacune six unités entières. Chaque grille entière représente une unité.

[IMAGE_1]

1. Comparer $6{,}08$ et $6{,}8$, puis $12{,}34$ et $9{,}99$. Indiquer à quel rang on peut décider.
2. Comparer $\frac{67}{10}$ et $\frac{607}{100}$ en les écrivant en centièmes. Quelle comparaison illustre le dessin ?
3. Compléter par $<$, $>$ ou $=$ : $8{,}20\ \ldots\ 8{,}2$ ; $\frac{6}{10}\ \ldots\ \frac{59}{100}$.
''',[
('Partir du plus grand rang',"Comparer les parties entières, puis les dixièmes si nécessaire.",[("Deux cas",r'$6{,}08<6{,}8$ : zéro dixième contre huit dixièmes. $12{,}34>9{,}99$ : douze unités dépassent neuf unités.')],r'$6{,}08<6{,}8$ et $12{,}34>9{,}99$.'),
('Transformer les dixièmes en centièmes',"Chaque dixième contient dix centièmes.",[("Six cent soixante-dix contre six cent sept",r'$\frac{67}{10}=\frac{670}{100}$. Comme $670>607$, la première fraction est plus grande. Après six unités, ses 70 centièmes dépassent les 7 centièmes de l’autre quantité.'+'\n\n[IMAGE_2]')],r'$\frac{67}{10}>\frac{607}{100}$ ; le dessin compare $6{,}7$ et $6{,}07$.'),
('Reconnaître une égalité et une différence',"Un zéro final ne change pas la valeur ; les centièmes permettent ensuite de comparer.",[("Deux symboles",r'$8{,}20=8{,}2$. Six dixièmes font soixante centièmes et $60>59$.')],r'$8{,}20=8{,}2$ ; $\frac{6}{10}>\frac{59}{100}$.')],
[r'$6{,}08<6{,}8$ ; $12{,}34>9{,}99$.',r'$\frac{67}{10}>\frac{607}{100}$.',r'$=$ ; $>$.'],"Le numérateur seul ne suffit pas quand les dénominateurs sont différents : exprimer les quantités avec les mêmes parts.")

ex(4409,'Découverte - Ranger des nombres écrits autrement','easy',r'''
On veut ranger $2{,}12$, $\frac{209}{100}$ et $2{,}6$. Le modèle représente une unité partagée en centièmes pour comparer les petites parts après les deux unités entières.

[IMAGE_1]

1. Écrire les trois nombres avec une virgule et deux chiffres après la virgule.
2. Les ranger dans l'ordre croissant en expliquant la comparaison des rangs.
3. Ranger dans l'ordre croissant cette autre liste de fractions décimales : $2$, $\frac{14}{10}$, $\frac{120}{100}$ et $\frac{9}{10}$. On peut donner le rangement avec les écritures à virgule.
''',[
('Lire les centièmes',"Cent centièmes font une unité ; un zéro final peut compléter l'écriture.",[("Trois écritures",r'$\frac{209}{100}=2{,}09$ et $2{,}6=2{,}60$. Les trois nombres sont donc $2{,}12$, $2{,}09$ et $2{,}60$.')],r'$2{,}12$ ; $2{,}09$ ; $2{,}60$.'),
('Comparer les parties après les deux unités',"Comparer neuf, douze et soixante centièmes.",[("Du plus petit au plus grand",r'$9<12<60$. Les parties entières valent toutes 2.'+'\n\n[IMAGE_2]')],r'$2{,}09<2{,}12<2{,}6$.'),
('Choisir une même écriture',"Convertir les fractions décimales avant de les ranger.",[("Quatre nombres",r'$\frac{14}{10}=1{,}4$, $\frac{120}{100}=1{,}2$ et $\frac{9}{10}=0{,}9$. Comparer d’abord les parties entières puis les dixièmes.')],r'$0{,}9<1{,}2<1{,}4<2$.')],
[r'$2{,}12$ ; $2{,}09$ ; $2{,}60$.',r'$2{,}09<2{,}12<2{,}6$.',r'$0{,}9<1{,}2<1{,}4<2$.'],"Pour ranger, conserver la valeur de chaque nombre quand on change son écriture : 209 centièmes font 2,09, pas 2,9.")

ex(4410,'Entraînement - Encadrer et donner la partie entière','medium',r'''
La demi-droite rappelle un intervalle entre deux entiers consécutifs ; le point R reste à placer.

[IMAGE_1]

1. Donner les parties entières de $4{,}62$, $0{,}85$ et $135{,}78$. Encadrer chacun entre deux entiers consécutifs.
2. Donner la partie entière de $\frac{67}{10}$ et celle de $\frac{607}{100}$, puis les encadrer entre deux entiers consécutifs.
3. Placer R d'abscisse $4{,}00$. Donner sa partie entière. Peut-on écrire un encadrement strict avec 4 et 5 ? Donner une écriture correcte avec $\leq$ et $<$.
''',[
('Compter les unités complètes',"La partie entière est la borne entière de gauche pour ces trois nombres non entiers.",[("Trois encadrements",r'$4<4{,}62<5$ ; $0<0{,}85<1$ ; $135<135{,}78<136$.')],'Parties entières : 4, 0 et 135.'),
('Décomposer les fractions décimales',"Les unités complètes se lisent après regroupement des dixièmes ou centièmes.",[("Six unités",r'$\frac{67}{10}=6{,}7$ et $\frac{607}{100}=6{,}07$. Les deux parties entières valent 6.')],r'$6<\frac{67}{10}<7$ et $6<\frac{607}{100}<7$.'),
('Respecter le cas d’égalité',"Quatre unités et aucune petite part donnent exactement quatre.",[("R sur la borne",r'$4{,}00=4$. R se place sur le trait repéré 4 ; le signe strict ne convient pas entre deux valeurs égales.'+'\n\n[IMAGE_2]')],r'Partie entière 4 ; $4\leq4{,}00<5$.')],
['4, 0, 135 ; entre 4 et 5, entre 0 et 1, entre 135 et 136.',r'6 pour les deux ; entre 6 et 7.',r'R sur 4 ; $4\leq4{,}00<5$.'],"La partie entière d'un nombre déjà entier est ce même nombre. Les deux bornes demandées doivent se suivre.")

ex(4412,'Entraînement - Placer un point entre deux dixièmes','medium',r'''
La demi-droite va de 5 à 6. Les graduations sont régulières, de dixième en dixième.

[IMAGE_1]

1. Lire les abscisses de A et de B.
2. Placer C d'abscisse $5{,}45$ et expliquer sa position entre deux graduations.
3. Ranger les abscisses de A, C et B dans l'ordre croissant. Quel point est le plus proche de 6 ?
''',[
('Compter des dixièmes depuis 5',"Chaque intervalle ajoute un dixième.",[("Deux positions",r'A est trois pas après 5, donc son abscisse est $5{,}3$. B est huit pas après 5, donc son abscisse est $5{,}8$.')],r'A : $5{,}3$ ; B : $5{,}8$.'),
('Chercher le milieu du bon intervalle',"Cinq centièmes représentent la moitié d'un dixième.",[("Entre 5,4 et 5,5",r'$5{,}45$ est au milieu entre $5{,}40$ et $5{,}50$. On place C à mi-chemin entre les graduations $5{,}4$ et $5{,}5$.'+'\n\n[IMAGE_2]')],r'C se place au milieu de l’intervalle entre $5{,}4$ et $5{,}5$.'),
('Lire de gauche à droite',"Un point plus à droite représente un nombre plus grand.",[("Trois points",'A est à gauche de C, lui-même à gauche de B. B est le plus proche du trait repéré 6.')],r'$5{,}3<5{,}45<5{,}8$ ; B est le plus proche de 6.')],
[r'A : $5{,}3$ ; B : $5{,}8$.',r'C au milieu entre $5{,}4$ et $5{,}5$.',r'$5{,}3<5{,}45<5{,}8$ ; B.'],"Un nombre peut être placé entre deux graduations : l'absence d'un trait ne signifie pas que la position n'existe pas.")

ex(4414,'Entraînement - Choisir l’entier le plus proche','medium',r'''
On arrondit à l'entier le plus proche. Si le nombre se trouve exactement au milieu, on choisit l'entier supérieur. Le dessin situe les deux premiers nombres entre 7 et 8.

[IMAGE_1]

1. Donner l'arrondi à l'entier de $7{,}3$ et de $7{,}83$. Expliquer avec leur position.
2. Arrondir $12{,}5$ et $9{,}8$ à l'entier. Expliquer le cas du milieu et le changement de dizaine.
3. Donner la partie entière et l'arrondi à l'entier de $0{,}49$ et de $0{,}50$. Pourquoi la partie entière seule ne donne-t-elle pas toujours l'arrondi ?
''',[
('Comparer aux deux voisins',"Avant le milieu, on est plus proche de l'entier de gauche ; après, de celui de droite.",[("Deux côtés du milieu",r'$7{,}3$ est avant $7{,}5$, donc plus près de 7. $7{,}83$ est après $7{,}5$, donc plus près de 8.'+'\n\n[IMAGE_2]')],'Arrondis : 7 et 8.'),
('Appliquer la règle du milieu',"À égale distance, choisir l'entier supérieur.",[("Douze et demi",r'$12{,}5$ est à égale distance de 12 et 13 : on choisit 13.'),("Neuf et huit dixièmes",r'$9{,}8$ est plus près de 10 que de 9 : on choisit 10, même si cela change de dizaine.')],'Arrondis : 13 et 10.'),
('Distinguer les deux notions',"La partie entière compte les unités complètes ; l'arrondi dépend de la proximité.",[("Moins d’une unité",r'$0{,}49$ et $0{,}50$ ont tous les deux 0 pour partie entière. Le premier est avant le milieu : arrondi 0. Le second est au milieu : arrondi 1.')],'Parties entières : 0 et 0 ; arrondis : 0 et 1.')],
['7 ; 8.','13 ; 10.','Parties entières 0 et 0 ; arrondis 0 et 1.'],"Arrondir ne signifie pas effacer les chiffres après la virgule : la partie entière et l'arrondi peuvent différer.")

ex(4413,'Problème - Choisir un nombre strictement entre deux bornes','hard',r'''
On utilise des nombres avec au plus deux chiffres après la virgule. Le modèle partage un intervalle de dixième en dix petits intervalles.

[IMAGE_1]

1. Donner deux nombres différents strictement compris entre $2{,}4$ et $2{,}5$. Vérifier les deux choix avec les bornes.
2. Donner un nombre strictement entre $2{,}9$ et 3. Puis donner une fraction décimale strictement entre $\frac{14}{10}$ et $\frac{15}{10}$.
3. Peut-on trouver un nombre strictement entre $8{,}31$ et $8{,}32$ en gardant au plus deux chiffres après la virgule ? Justifier avec les centièmes.
''',[
('Chercher des centièmes intermédiaires',"Entre quarante et cinquante centièmes, plusieurs choix conviennent.",[("Deux exemples",r'On peut choisir $2{,}45$ et $2{,}49$. Vérifications : $2{,}40<2{,}45<2{,}50$ et $2{,}40<2{,}49<2{,}50$.'+'\n\n[IMAGE_2]')],r'Par exemple $2{,}45$ et $2{,}49$.'),
('Exprimer les bornes avec les mêmes parts',"Penser en centièmes avant de choisir.",[("Avant trois unités",r'$2{,}90<2{,}95<3{,}00$ : $2{,}95$ convient.'),("Fractions décimales",r'$\frac{14}{10}=\frac{140}{100}$ et $\frac{15}{10}=\frac{150}{100}$. Cent quarante-cinq centièmes se trouvent strictement entre les deux.')],r'Par exemple $2{,}95$ et $\frac{145}{100}$.'),
('Respecter la précision imposée',"Un nombre écrit avec au plus deux chiffres après la virgule correspond à un nombre entier de centièmes.",[("Deux centièmes qui se suivent",r'$8{,}31$ fait 831 centièmes et $8{,}32$ en fait 832. Aucun nombre entier de centièmes n’est strictement entre 831 et 832.')],'Non, avec au plus deux chiffres après la virgule, aucun choix ne convient.')],
[r'Par exemple $2{,}45$ et $2{,}49$.',r'Par exemple $2{,}95$ et $\frac{145}{100}$.','Non, aucun centième entier entre 831 et 832.'],"Strictement entre signifie différent des deux bornes. Respecter aussi la précision demandée.")

ex(4420,'Problème - Comparer deux étiquettes de prix','hard',r'''
Dans une situation fictive, un paquet A porte le prix $4{,}05$ euros et un paquet B le prix $4{,}5$ euros. Tom pense que le paquet A est le plus cher. Le dessin montre seulement les centimes après les quatre euros entiers.

[IMAGE_1]

1. Écrire les deux prix en centimes. Lequel est le moins cher ? Corriger le raisonnement de Tom.
2. Donner l'arrondi à l'euro entier de chaque prix. Sont-ils identiques ?
3. Une autre étiquette ne montre que l'arrondi « 4 euros ». Peut-on en déduire que le prix exact est $4{,}05$ euros ? Donner un autre prix exact possible et vérifier son arrondi.
''',[
('Revenir à une même petite unité',"Un euro entier fait cent centimes.",[("Deux prix",r'A coûte 405 centimes ; B coûte 450 centimes, car $4{,}5=4{,}50$. $405<450$ : A est moins cher.'+'\n\n[IMAGE_2]')],r'$4{,}05<4{,}5$ ; le paquet A est le moins cher.'),
('Chercher les euros entiers voisins',"Cinq centimes sont avant le milieu ; cinquante centimes atteignent le milieu.",[("Deux arrondis",r'$4{,}05$ s’arrondit à 4. $4{,}5$ est au milieu entre 4 et 5 : on choisit 5.')],'Arrondis : 4 euros pour A, 5 euros pour B ; ils diffèrent.'),
('Distinguer valeur exacte et approchée',"Plusieurs valeurs exactes peuvent avoir le même arrondi.",[("Un autre exemple",r'$4{,}40$ euros convient aussi : son chiffre des dixièmes est 4, donc son arrondi à l’entier est 4. Pourtant $4{,}40$ n’est pas $4{,}05$.')],'Non : 4,40 euros est un autre prix possible.')],
['405 et 450 centimes ; A moins cher.','4 euros et 5 euros.','Non ; par exemple 4,40 euros.'],"Une étiquette arrondie ne fournit pas la valeur exacte : garder les centimes pour comparer les vrais prix.")

ex(4417,'Problème - Classer des sauts mesurés','hard',r'''
Lina saute $3{,}45$ m, Maya $3{,}5$ m et Inès $3{,}09$ m. Le dessin agrandit les positions des extrémités des sauts entre $3{,}0$ m et $3{,}6$ m.

[IMAGE_1]

1. Donner le classement du saut le plus long au plus court, avec les mesures dans l'ordre décroissant.
2. Encadrer les trois longueurs entre deux mètres entiers consécutifs, puis donner leur arrondi au mètre entier. Les arrondis suffisent-ils à retrouver le classement complet ?
3. Au second essai, Inès dépasse Lina mais reste derrière Maya. Donner une mesure possible au centième de mètre et vérifier les deux comparaisons.
''',[
('Comparer les mêmes rangs',"Écrire trois mètres et demi comme trois mètres et cinquante centièmes.",[("Cinquante, quarante-cinq, neuf",r'$3{,}5=3{,}50$. Après les trois mètres entiers, cinquante centièmes dépassent quarante-cinq centièmes, qui dépassent neuf centièmes.'+'\n\n[IMAGE_2]')],r'Maya, Lina, Inès ; $3{,}5>3{,}45>3{,}09$.'),
('Encadrer puis arrondir',"Toutes les mesures sont entre 3 et 4 ; regarder ensuite leur position par rapport à 3,5.",[("Bornes",r'$3<3{,}45<4$ ; $3<3{,}5<4$ ; $3<3{,}09<4$.'),("Arrondis",r'Lina et Inès s’arrondissent à 3 m ; Maya s’arrondit à 4 m. Les deux arrondis de 3 m ne permettent pas de départager Lina et Inès.')],'Arrondis : Lina 3 m, Maya 4 m, Inès 3 m ; ils ne suffisent pas au classement complet.'),
('Intercaler une nouvelle performance',"Chercher des centièmes entre 45 et 50 après les trois mètres.",[("Un essai possible",r'$3{,}48$ m convient : $3{,}45<3{,}48<3{,}50$. Inès dépasse Lina et reste derrière Maya.')],r'Par exemple $3{,}48$ m.')],
[r'Maya, Lina, Inès ; $3{,}5>3{,}45>3{,}09$.','Entre 3 et 4 m ; arrondis 3 m, 4 m, 3 m ; classement incomplet.',r'Par exemple $3{,}48$ m.'],"Le classement s'appuie sur les mesures exactes ; deux sauts différents peuvent avoir le même arrondi.")

ex(4421,'Synthèse - Corriger une comparaison puis arrondir','hard',r'''
Aya affirme que $12{,}34$ est plus grand que $12{,}5$ « parce que 34 est plus grand que 5 ». Le modèle situe l'intervalle entre 12 et 13 ; le trait du milieu est repéré.

[IMAGE_1]

1. Expliquer l'erreur et comparer les deux nombres, en les écrivant avec des centièmes.
2. Donner leur partie entière et leur arrondi à l'entier. Justifier le choix pour $12{,}5$.
3. Donner une fraction décimale strictement entre ces deux nombres dont l'arrondi à l'entier est 12. La placer sur le modèle. Un nombre strictement entre les deux bornes pourrait-il s'arrondir à 13 ?
''',[
('Comparer les mêmes parts',"Écrire cinq dixièmes comme cinquante centièmes.",[("Deux écritures",r'$12{,}34=\frac{1234}{100}$ et $12{,}5=\frac{1250}{100}$. Comme $1234<1250$, le premier nombre est plus petit. Aya compare des nombres qui ne représentent pas les mêmes rangs.')],r'$12{,}34<12{,}5$.'),
('Séparer partie entière et proximité',"Les unités complètes sont identiques ; les positions par rapport au milieu diffèrent.",[("Deux arrondis",r'Les deux parties entières valent 12. $12{,}34$ est avant $12{,}5$ : il s’arrondit à 12. $12{,}5$ est au milieu : on choisit 13.')],'Parties entières : 12 et 12 ; arrondis : 12 et 13.'),
('Choisir et vérifier un intermédiaire',"Tous les nombres strictement avant le milieu restent plus proches de 12.",[("Un exemple",r'$\frac{1240}{100}=12{,}4$ convient, car $12{,}34<12{,}4<12{,}5$. Son arrondi est 12.'+'\n\n[IMAGE_2]'),("Peut-on choisir 13 ?",r'Non : chaque nombre strictement entre $12{,}34$ et $12{,}5$ reste inférieur au milieu $12{,}5$. Il s’arrondit donc à 12.')],r'Par exemple $\frac{1240}{100}$ ; aucun nombre strictement entre les deux bornes ne s’arrondit à 13.')],
[r'$12{,}34<12{,}5$.','Parties entières 12 et 12 ; arrondis 12 et 13.',r'$\frac{1240}{100}=12{,}4$ convient ; aucun arrondi 13 entre les bornes.'],"La valeur 12,5 elle-même s'arrondit à 13, mais elle n'est pas strictement entre les deux bornes.")

save('exercices.txt','\n\n===\n\n'.join(EX)+'\n\n===')
save('exercices_retires.txt','''4411 # Partie entière intégrée à 4410, 4414 et 4421.
4415 # Suites déjà travaillées dans 319, exercice 4403.
4416 # Rôle des zéros déjà travaillé dans 319, exercice 4401 ; égalités réinvesties dans 4408.
4418 # Rangement de mesures réinvesti dans 4417 ; calcul des écarts dans 321.
4419 # Intercalation et contrainte des centièmes intégrées à 4413 et 4421.''')
