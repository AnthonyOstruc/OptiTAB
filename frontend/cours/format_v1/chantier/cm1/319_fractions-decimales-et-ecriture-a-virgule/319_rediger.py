from pathlib import Path
D=Path(__file__).resolve().parent
def save(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf8')
save('cours_320.txt',r'''
Titre: Fractions décimales et écriture à virgule

<!-- optitab:1 -->
::: objectifs
- Relier une unité, ses dixièmes et ses centièmes.
- Représenter, lire et décomposer des fractions décimales.
- Passer des fractions à l'écriture à virgule, et revenir aux fractions.
- Comprendre les zéros et repérer des décimaux sur une demi-droite graduée.
:::

## I. Une unité, dix dixièmes, cent centièmes

Une grille entière représente l'**unité**. Elle contient dix colonnes de dix petits carrés. Chaque colonne est un dixième de la grille ; chaque petit carré est un centième.

[IMAGE_1]

::: definition Des fractions décimales
Les dixièmes et les centièmes sont des **fractions décimales** : ils s'écrivent avec les dénominateurs 10 et 100. Nous utilisons ces deux partages dans ce chapitre.
:::

::: propriete Les échanges à connaître
Une unité fait dix dixièmes ou cent centièmes. Un dixième fait dix centièmes.

$$1=\frac{10}{10}=\frac{100}{100}$$

$$\frac{1}{10}=\frac{10}{100}$$
:::

::: exemple Changer de petites parts
Trois dixièmes font trente centièmes : $\frac{3}{10}=\frac{30}{100}$. Soixante centièmes font six dixièmes : $\frac{60}{100}=\frac{6}{10}$. La quantité ne change pas quand on regroupe les parts.
:::

## II. Des fractions décimales plus grandes que 1

Avec cent quarante-trois centièmes, on remplit une grille entière puis quarante-trois petites cases d'une autre grille de même taille.

[IMAGE_2]

::: methode Décomposer en gardant les rangs
Cent centièmes forment une unité. Quarante centièmes font quatre dixièmes et il reste trois centièmes.

$\frac{143}{100}=1+\frac{43}{100}$.

On peut aussi écrire $\frac{143}{100}=1+\frac{4}{10}+\frac{3}{100}$.
:::

::: exemple Recomposer
Quatre unités font quatre cents centièmes. Un dixième en fait dix. Avec sept centièmes : $4+\frac{1}{10}+\frac{7}{100}=\frac{417}{100}$.
:::

## III. La virgule repère le chiffre des unités

::: definition Écrire un nombre décimal
Un nombre décimal peut s'écrire avec une fraction décimale. L'écriture à virgule permet de repérer les unités et les petites parts : $4+\frac{1}{10}+\frac{7}{100}$ s'écrit $4{,}17$.

La virgule se place **juste après le chiffre des unités**. Le premier chiffre à droite donne les dixièmes ; le deuxième donne les centièmes.
:::

| Nombre | Unités | Dixièmes | Centièmes |
|---|---|---|---|
| $4{,}17$ | 4 | 1 | 7 |
| $6{,}09$ | 6 | 0 | 9 |
| $0{,}42$ | 0 | 4 | 2 |

[IMAGE_3]

::: exemple Plusieurs lectures
$4{,}17$ se lit « quatre unités et dix-sept centièmes » ou « quatre unités, un dixième et sept centièmes ». On peut aussi lire « quatre virgule dix-sept » ; garder les noms des rangs aide à comprendre la valeur.
:::

La **partie entière** de $58{,}36$ est 58. Le chiffre 3 est au rang des dixièmes : sa valeur est trois dixièmes, pas trois unités. Les chiffres après la virgule ne sont pas un second entier indépendant.

## IV. Passer d'une écriture à l'autre

::: methode Fraction vers virgule
Pour $\frac{235}{100}$, regrouper deux cents centièmes en deux unités. Il reste trente-cinq centièmes : trois dixièmes et cinq centièmes.

$$\frac{235}{100}=2{,}35$$

Pour $\frac{8}{100}$, il n'y a ni unité entière ni dixième entier : écrire $0{,}08$.
:::

::: methode Virgule vers fraction
$3{,}07$ signifie trois unités et sept centièmes. Trois unités font trois cents centièmes ; avec sept centièmes, cela fait trois cent sept centièmes.

$$3{,}07=\frac{307}{100}$$
:::

::: attention Le rôle des zéros
$0{,}5$ désigne cinq dixièmes, soit cinquante centièmes. $0{,}05$ désigne cinq centièmes : ce sont deux nombres différents.

En revanche, $2{,}60=2{,}6$ : soixante centièmes font six dixièmes. Un zéro final après la virgule peut être ajouté ou supprimé sans changer le nombre ; le zéro de $6{,}09$ maintient les neuf centièmes au bon rang.
:::

[IMAGE_4]

Un entier est aussi un nombre décimal : on peut écrire $3=3{,}0=\frac{30}{10}$.

## V. Repérer et compter avec des dixièmes et des centièmes

Sur une demi-droite, une unité partagée en dix intervalles donne des dixièmes. Le point situé quatre pas après 2 repère $\frac{24}{10}$, soit $2{,}4$.

[IMAGE_5]

Pour lire des centièmes, on peut agrandir un intervalle d'un dixième et le partager en dix. Sur un zoom entre $3{,}1$ et $3{,}2$, chaque petit pas vaut un centième.

::: exemple Produire une suite régulière
De dixième en dixième : $45{,}8$ ; $45{,}9$ ; $46{,}0$ ; $46{,}1$.

De centième en centième : $2{,}98$ ; $2{,}99$ ; $3{,}00$ ; $3{,}01$.

Dix centièmes s'échangent contre un dixième et dix dixièmes contre une unité. Ces échanges expliquent le passage à l'entier suivant.
:::

::: retenir
Une unité vaut cent centièmes ; un dixième vaut dix centièmes. Lire les chiffres selon leur rang. Décomposer en unités, dixièmes et centièmes permet de passer des fractions à la virgule dans les deux sens. Sur une graduation, vérifier le pas avant de compter.
:::
''')
save('fiche_258.txt',r'''
Titre: Fractions décimales et écriture à virgule

<!-- optitab:1 -->
::: retenir Les échanges
Une unité fait dix dixièmes ou cent centièmes. Un dixième fait dix centièmes : $\frac{1}{10}=\frac{10}{100}$.
:::

[IMAGE_1]

::: methode Plusieurs écritures d'un même nombre
$4{,}17=\frac{417}{100}$.

C'est aussi $4+\frac{17}{100}$ ou $4+\frac{1}{10}+\frac{7}{100}$. Partie entière : 4 ; chiffre des dixièmes : 1 ; chiffre des centièmes : 7.
:::

::: attention Zéros et rangs
$0{,}5$ fait cinquante centièmes ; $0{,}05$ en fait cinq. Ces nombres diffèrent.

$2{,}60=2{,}6$ : un zéro final après la virgule ne change pas le nombre. Dans $6{,}09$, garder le zéro des dixièmes.
:::

::: methode Sur une graduation
Compter les intervalles entre les repères connus. De 2 à 3 en dix pas : un pas vaut un dixième. De $3{,}1$ à $3{,}2$ en dix pas : un pas vaut un centième.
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

ex(4392,'Découverte - Lire et représenter des dixièmes','easy',r'''
Chaque bande entière représente une unité, partagée en dix cases égales.

[IMAGE_1]

1. Lire $\frac{7}{10}$ et $\frac{23}{10}$ en lettres. Écrire « trente-huit centièmes » avec une fraction.
2. Décomposer $\frac{23}{10}$ en un entier et une fraction inférieure à 1. Combien de dixièmes faut-il pour deux unités entières ?
3. Reproduire les bandes et représenter $\frac{17}{10}$. Décomposer cette quantité en un entier et une fraction inférieure à 1.
''',[
('Nommer les parts',"Le dénominateur indique le nom des parts, le numérateur les compte.",[("Dixièmes et centièmes",r'$\frac{7}{10}$ se lit « sept dixièmes » et $\frac{23}{10}$ « vingt-trois dixièmes ». « Trente-huit centièmes » indique trente-huit parts d’un partage en cent.')],r'Sept dixièmes ; vingt-trois dixièmes ; $\frac{38}{100}$.'),
('Regrouper par dix',"Dix dixièmes reconstituent une unité.",[("Deux unités pleines",r'Deux unités demandent $2\times10=20$ dixièmes. Vingt-trois dixièmes donnent ces deux unités et encore trois dixièmes.')],r'$\frac{23}{10}=2+\frac{3}{10}$ ; deux unités font vingt dixièmes.'),
('Colorier dix puis sept cases',"Garder dix cases pour chaque bande unité.",[("Représentation",'On remplit une bande entière, puis sept cases de la suivante.\n\n[IMAGE_2]')],r'$\frac{17}{10}=1+\frac{7}{10}$.')],
[r'Sept dixièmes ; vingt-trois dixièmes ; $\frac{38}{100}$.',r'$2+\frac{3}{10}$ ; vingt dixièmes.',r'$1+\frac{7}{10}$.'],"Le dénominateur reste dix sur plusieurs bandes : il décrit le partage d'une unité.")

ex(4394,'Découverte - Échanger des dixièmes et des centièmes','easy',r'''
La grille entière est une unité. Elle comporte dix colonnes de dix cases égales.

[IMAGE_1]

1. Combien de cases contient l'unité ? Compléter $1=\frac{\square}{100}$ et $\frac{1}{10}=\frac{\square}{100}$.
2. Représenter trois dixièmes sur la grille, puis compléter $\frac{3}{10}=\frac{\square}{100}$. Expliquer en comptant les cases.
3. Compléter $\frac{50}{100}=\frac{\square}{10}$. Combien de centièmes contiennent deux unités et un dixième ?
''',[
('Lire deux partages du même tout',"Chaque colonne contient dix cases et il y a dix colonnes.",[("Une unité et une colonne",r'$10\times10=100$ cases forment la grille. Une colonne est un dixième et contient dix centièmes.')],r'$1=\frac{100}{100}$ et $\frac{1}{10}=\frac{10}{100}$.'),
('Prendre trois colonnes',"Une colonne entière correspond à un dixième.",[("Trente petites cases",r'Trois colonnes contiennent $3\times10=30$ cases. La même zone représente trois dixièmes ou trente centièmes.'+'\n\n[IMAGE_2]')],r'$\frac{3}{10}=\frac{30}{100}$.'),
('Regrouper ou décomposer',"Dix centièmes forment un dixième ; cent centièmes forment une unité.",[("Cinquante centièmes",r'$50\div10=5$ : cinquante centièmes font cinq dixièmes.'),("Deux unités et un dixième",r'Deux unités font deux cents centièmes ; un dixième en fait dix. Au total : $200+10=210$ centièmes.')],r'$\frac{50}{100}=\frac{5}{10}$ ; deux unités et un dixième font 210 centièmes.')],
[r'Cent cases ; $\frac{100}{100}$ et $\frac{10}{100}$.',r'$\frac{30}{100}$.',r'Cinq dixièmes ; 210 centièmes.'],"Passer des dixièmes aux centièmes ne change pas la quantité : les parts sont dix fois plus petites, on en compte dix fois plus.")

ex(4395,'Découverte - Placer la virgule au bon rang','easy',r'''
Les tiges représentent, de gauche à droite, les unités U, les dixièmes d et les centièmes c. Une bille sur une tige vaut une unité de ce rang. Le boulier ci-dessous représente quatre unités, un dixième et sept centièmes.

[IMAGE_1]

1. Écrire avec une virgule $4+\frac{1}{10}+\frac{7}{100}$, puis $\frac{4}{10}+\frac{2}{100}$.
2. Décomposer $6{,}09$ et $14{,}3$ en unités et fractions décimales. Expliquer le zéro de $6{,}09$.
3. Donner deux lectures précises de $4{,}17$ en utilisant les noms des rangs. Quelle est sa partie entière ?
''',[
('Repérer le chiffre des unités',"La virgule se place après les unités, puis viennent dixièmes et centièmes.",[("Deux nombres",r'Le premier nombre contient 4 unités, 1 dixième, 7 centièmes. Le second ne contient aucune unité entière, puis 4 dixièmes et 2 centièmes.'+'\n\n[IMAGE_2]')],r'$4{,}17$ et $0{,}42$.'),
('Lire chaque chiffre selon son rang',"Un zéro garde la place du rang absent.",[("Deux décompositions",r'$6{,}09=6+\frac{9}{100}$ : aucun dixième entier. $14{,}3=14+\frac{3}{10}$. Sans le zéro de $6{,}09$, les neuf petites parts seraient des dixièmes.')],r'$6+\frac{9}{100}$ et $14+\frac{3}{10}$.'),
('Nommer les petites parts',"Dix-sept centièmes sont un dixième et sept centièmes.",[("Deux lectures",'On lit « quatre unités et dix-sept centièmes » ou « quatre unités, un dixième et sept centièmes ». La partie entière se trouve avant la virgule.')],'La partie entière est 4 ; les deux lectures désignent le même nombre.')],
[r'$4{,}17$ ; $0{,}42$.',r'$6+\frac{9}{100}$ ; $14+\frac{3}{10}$.','Quatre unités et dix-sept centièmes ; quatre unités, un dixième et sept centièmes ; partie entière 4.'],"Les chiffres après la virgule ont chacun un rang : 6,09 ne signifie pas six unités et neuf dixièmes.")

ex(4398,'Entraînement - Distinguer un chiffre de sa valeur','medium',r'''
On étudie $58{,}36$. Le boulier représente ses dizaines D, ses unités U, ses dixièmes d et ses centièmes c.

[IMAGE_1]

1. Donner le chiffre des dixièmes et celui des centièmes. Quelle est la valeur du chiffre 3 ?
2. Donner la partie entière, puis décomposer le nombre en unités, dixièmes et centièmes.
3. On regroupe les 58 unités en dixièmes. Combien de dixièmes complets contient $58{,}36$ ? Combien de centièmes restent après ces dixièmes complets ?
''',[
('Donner le rang avec le chiffre',"Le premier chiffre après la virgule compte les dixièmes.",[("Trois dixièmes",r'Le chiffre des dixièmes est 3 ; celui des centièmes est 6. La valeur du 3 est trois dixièmes, soit $\frac{3}{10}=0{,}3$.'+'\n\n[IMAGE_2]')],r'Chiffres : 3 et 6 ; valeur du 3 : $\frac{3}{10}$.'),
('Séparer les unités entières des petites parts',"Lire 58 unités, puis trois dixièmes et six centièmes.",[("Décomposition",r'La partie entière est 58. Le nombre s’écrit $58+\frac{3}{10}+\frac{6}{100}$, ou $58+\frac{36}{100}$.')],r'Partie entière 58 ; $58{,}36=58+\frac{3}{10}+\frac{6}{100}$.'),
('Regrouper toutes les unités',"Chaque unité fournit dix dixièmes.",[("Cinq cent quatre-vingt-trois",r'Les 58 unités font $58\times10=580$ dixièmes. On ajoute les trois dixièmes : $580+3=583$. Les six centièmes restent au rang suivant.')],'Il y a 583 dixièmes complets, puis 6 centièmes.')],
['3 ; 6 ; trois dixièmes.',r'58 ; $58+\frac{3}{10}+\frac{6}{100}$.','583 dixièmes complets et 6 centièmes.'],"Le chiffre des dixièmes est 3 ; le nombre de dixièmes complets est 583. Les unités entières contiennent elles aussi des dixièmes.")

ex(4397,'Entraînement - Relier fractions et nombres à virgule','medium',r'''
La grille entière est une unité et rappelle le partage en centièmes. La bande entière représente aussi une unité et rappelle le partage en dixièmes.

[IMAGE_1]

1. Écrire avec une virgule $\frac{45}{10}$, $\frac{307}{100}$ et $\frac{8}{100}$ en expliquant les rangs.
2. Écrire avec une seule fraction décimale « six unités et quatre centièmes », puis $1{,}2$. Pour le second nombre, donner une écriture en dixièmes et une en centièmes.
3. Donner trois autres écritures de $4{,}17$ : une fraction unique, un entier plus une fraction, puis un entier plus des dixièmes et des centièmes.
''',[
('Former les unités et garder les places vides',"Dix dixièmes ou cent centièmes donnent une unité.",[("Trois fractions",r'Quarante-cinq dixièmes font 4 unités et 5 dixièmes : $\frac{45}{10}=4{,}5$. Trois cent sept centièmes font 3 unités et 7 centièmes : $\frac{307}{100}=3{,}07$. Huit centièmes s’écrivent $0{,}08$.'+'\n\n[IMAGE_2]')],r'$4{,}5$ ; $3{,}07$ ; $0{,}08$.'),
('Exprimer tout avec les mêmes parts',"Transformer les unités entières en dixièmes ou en centièmes.",[("Deux conversions",r'Six unités font 600 centièmes ; avec quatre centièmes : $\frac{604}{100}=6{,}04$. Une unité et deux dixièmes font douze dixièmes ou cent vingt centièmes.')],r'$\frac{604}{100}$ ; $1{,}2=\frac{12}{10}=\frac{120}{100}$.'),
('Passer par les unités de numération',"Quatre unités, un dixième et sept centièmes désignent quatre cent dix-sept centièmes.",[("Quatre écritures",r'$4{,}17=\frac{417}{100}$.'+'\n\n'+r'$4{,}17=4+\frac{17}{100}$.'+'\n\n'+r'$4{,}17=4+\frac{1}{10}+\frac{7}{100}$.')],r'$\frac{417}{100}$ ; $4+\frac{17}{100}$ ; $4+\frac{1}{10}+\frac{7}{100}$.')],
[r'$4{,}5$ ; $3{,}07$ ; $0{,}08$.',r'$\frac{604}{100}$ ; $\frac{12}{10}$ et $\frac{120}{100}$.',r'$\frac{417}{100}$ ; $4+\frac{17}{100}$ ; $4+\frac{1}{10}+\frac{7}{100}$.'],"Le dénominateur 100 impose de lire des centièmes, même si le numérateur n'a qu'un chiffre : huit centièmes ne sont pas huit dixièmes.")

ex(4401,'Entraînement - Comprendre les zéros','medium',r'''
Les deux grilles identiques représentent chacune une unité divisée en cent cases égales. Les zones bleues n'ont pas la même aire.

[IMAGE_1]

1. Écrire la fraction bleue de A et de B avec le dénominateur 100, puis avec une virgule. Les deux quantités sont-elles égales ?
2. Sara dit que $2{,}30$ et $2{,}3$ sont égaux. Milo dit que $6{,}09$ et $6{,}9$ sont égaux. Qui a raison ? Justifier avec des fractions décimales.
3. Dans $2{,}30$ et $2{,}03$, quel zéro peut être supprimé sans changer la valeur ? Donner la valeur de chacun des deux nombres après suppression du zéro final seulement.
''',[
('Compter les centièmes',"Une colonne contient dix cases ; une petite case vaut un centième.",[("Cinquante contre cinq",r'A a cinq colonnes bleues, soit $5\times10=50$ cases. B a cinq petites cases bleues.'+'\n\n[IMAGE_2]')],r'A : $\frac{50}{100}=0{,}5$ ; B : $\frac{5}{100}=0{,}05$. Ces quantités diffèrent.'),
('Comparer les décompositions',"Un zéro final et un zéro qui maintient un rang n'ont pas le même rôle.",[("Sara",r'$2{,}30=2+\frac{30}{100}=2+\frac{3}{10}=2{,}3$ : Sara a raison.'),("Milo",r'$6{,}09=6+\frac{9}{100}$, tandis que $6{,}9=6+\frac{90}{100}$. Neuf centièmes ne sont pas quatre-vingt-dix centièmes : Milo a tort.')],'Sara a raison ; Milo a tort.'),
('Repérer le zéro final',"On ne supprime que le zéro situé après le dernier chiffre non nul à droite de la virgule.",[("Deux cas",r'Dans $2{,}30$, le zéro final peut disparaître : $2{,}30=2{,}3$. Dans $2{,}03$, le zéro maintient le 3 au rang des centièmes ; il faut le garder.')],r'On obtient $2{,}3$ et on garde $2{,}03$.')],
[r'A : $0{,}5$ ; B : $0{,}05$ ; différents.','Sara a raison, Milo a tort.',r'$2{,}3$ ; $2{,}03$ reste inchangé.'],"Supprimer un zéro entre la virgule et un chiffre non nul change le rang de ce chiffre.")

ex(4400,'Problème - Lire des euros et des centimes','hard',r'''
Un euro contient cent centimes. Les sommes sont fictives ; on travaille seulement leurs écritures. Les pièces et la grille illustrent la première somme : une grille entière vaut un euro et une petite case vaut un centime.

[IMAGE_1]

1. Écrire en euros, avec une virgule : 3 euros et 45 centimes ; 275 centimes ; 8 centimes.
2. Combien de centimes représentent $4{,}30$ euros ? Décomposer en euros entiers et centimes.
3. Léo écrit 3,5 euros pour 3 euros et 5 centimes. Corriger, puis expliquer la différence entre 3,5 euros et la somme annoncée.
''',[
('Lire des centièmes d’euro',"Un centime est un centième d'euro ; cent centimes forment un euro.",[("Trois sommes",r'3 euros et 45 centimes font $3+\frac{45}{100}$ euros, soit $3{,}45$ euros. 275 centimes font $\frac{275}{100}=2{,}75$ euros. Huit centimes font $\frac{8}{100}=0{,}08$ euro.'+'\n\n[IMAGE_2]')],r'$3{,}45$ euros ; $2{,}75$ euros ; $0{,}08$ euro.'),
('Revenir aux centimes',"Chaque euro entier apporte cent centimes.",[("Quatre euros et trente centimes",r'Quatre euros font $4\times100=400$ centimes. Avec les 30 centimes : $400+30=430$ centimes.')],r'$4{,}30$ euros représentent 430 centimes : 4 euros et 30 centimes.'),
('Garder le zéro des dixièmes',"Cinq centimes sont cinq centièmes d'euro.",[("Cinq ou cinquante",r'3 euros et 5 centimes s’écrivent $3{,}05$ euros. $3{,}5$ euros, c’est 3 euros et 50 centimes, car $\frac{5}{10}=\frac{50}{100}$. Il y a $50-5=45$ centimes de différence.')],r'Écriture correcte : $3{,}05$ euros. $3{,}5$ euros représente 45 centimes de plus.')],
[r'$3{,}45$ euros ; $2{,}75$ euros ; $0{,}08$ euro.','430 centimes ; 4 euros et 30 centimes.',r'$3{,}05$ euros ; différence de 45 centimes.'],"Deux chiffres après la virgule dans un prix en euros repèrent les centimes. Pour cinq centimes, écrire 05, pas 50.")

ex(4402,'Problème - Colorier au-delà d’une grille unité','hard',r'''
Chaque grille entière est une unité ; chacune comporte cent cases égales. Des cases sont bleues.

[IMAGE_1]

1. Compter les cases bleues et écrire la quantité coloriée en centièmes d'unité, puis avec une virgule.
2. Colorier sept cases de plus. Donner la nouvelle quantité en centièmes, puis avec une virgule. Peut-on l'écrire avec un seul chiffre après la virgule ?
3. Après cet ajout, combien de cases restent blanches ? Quelle fraction d'unité faudrait-il encore colorier pour remplir les deux grilles ?
''',[
('Compter les grilles pleines et les petites cases',"Une grille pleine contient cent centièmes.",[("Cent puis quarante-trois",r'La première grille est pleine : 100 cases. La seconde contient quatre colonnes pleines et trois cases, soit $40+3=43$ cases. En tout : $100+43=143$.')],r'$\frac{143}{100}=1{,}43$ unité coloriée.'),
('Passer à cent cinquante cases',"Ajouter les sept centièmes aux quarante-trois de la seconde grille.",[("Une moitié de grille",r'$143+7=150$. Cent cinquante centièmes font une unité et cinquante centièmes. Cinquante centièmes font cinq dixièmes.'+'\n\n[IMAGE_2]')],r'$\frac{150}{100}=1{,}50=1{,}5$ unité coloriée.'),
('Compléter le tout de deux unités',"Deux grilles contiennent deux cents cases.",[("Cinquante manquantes",r'$200-150=50$ cases restent blanches. Cinquante centièmes d’une unité font cinq dixièmes.')],r'Il reste 50 cases, soit $\frac{50}{100}=\frac{5}{10}$ d’unité à colorier.')],
[r'143 cases ; $\frac{143}{100}=1{,}43$.',r'$\frac{150}{100}=1{,}50=1{,}5$.',r'50 cases ; $\frac{50}{100}=\frac{5}{10}$ d’unité.'],"Le dénominateur reste 100 : il concerne une grille unité, même si le dessin comporte deux grilles.")

ex(4403,'Problème - Faire avancer et reculer des compteurs','hard',r'''
Le compteur A affiche $45{,}8$ et avance d'un dixième à chaque pas. Le compteur B affiche $2{,}98$ et avance d'un centième à chaque pas.

[IMAGE_1]

1. Donner les trois affichages suivants du compteur A. Expliquer le passage à l'entier suivant.
2. Donner les trois affichages suivants du compteur B. Expliquer les échanges de petites parts.
3. Un compteur affiche $3{,}01$ et recule d'un centième à chaque pas. Donner ses trois affichages suivants. Pourquoi 45,10 ne convient-il pas après 45,9 sur le compteur A ?
''',[
('Ajouter un dixième à chaque pas',"Dix dixièmes deviennent une unité entière.",[("Trois pas",r'Après $45{,}8$, on obtient $45{,}9$, puis $46{,}0$, puis $46{,}1$. Au deuxième pas, neuf dixièmes et un dixième font dix dixièmes : une unité.')],r'$45{,}9$ ; $46{,}0$ ; $46{,}1$.'),
('Ajouter un centième à chaque pas',"Dix centièmes deviennent un dixième, puis dix dixièmes une unité.",[("Passer de 2 à 3",r'Après $2{,}98$, viennent $2{,}99$, $3{,}00$, puis $3{,}01$. Après quatre-vingt-dix-neuf centièmes, le centième ajouté complète une unité.'+'\n\n[IMAGE_2]')],r'$2{,}99$ ; $3{,}00$ ; $3{,}01$.'),
('Reculer et contrôler les rangs',"En reculant d'un centième depuis un entier, échanger une unité contre cent centièmes.",[("Trois reculs",r'Depuis $3{,}01$, on obtient $3{,}00$, puis $2{,}99$, puis $2{,}98$.'),("L’erreur",r'$45{,}10$ représente $45{,}1$, car dix centièmes font un dixième. Après $45{,}9$, il faut atteindre $46{,}0$, pas revenir à $45{,}1$.')],r'$3{,}00$ ; $2{,}99$ ; $2{,}98$. Après $45{,}9$, le compteur A affiche 46.')],
[r'$45{,}9$ ; $46{,}0$ ; $46{,}1$.',r'$2{,}99$ ; $3{,}00$ ; $3{,}01$.',r'$3{,}00$ ; $2{,}99$ ; $2{,}98$ ; 45,10 vaut 45,1, pas 46.'],"On échange dix petites parts contre une part du rang précédent ; les chiffres après la virgule ne continuent pas comme un entier séparé.")

ex(4393,'Synthèse - Lire et placer des décimaux sur des zooms','hard',r'''
La première portion va de 2 à 3, en dix intervalles égaux. La seconde agrandit l'intervalle de $3{,}1$ à $3{,}2$ et le partage aussi en dix intervalles égaux.

[IMAGE_1]

1. Lire les abscisses de A et de B sur la première portion, avec des fractions décimales puis avec une virgule.
2. Sur cette même portion, placer C d'abscisse $\frac{27}{10}$. Donner son écriture à virgule et sa décomposition en un entier et une fraction décimale.
3. Sur le zoom, lire l'abscisse de D, puis placer E d'abscisse $3{,}18$. Donner les deux abscisses en centièmes. Expliquer pourquoi un petit pas n'a pas la même valeur sur les deux portions.
''',[
('Compter des dixièmes depuis 2',"Deux unités représentent vingt dixièmes.",[("Deux points",r'A est quatre pas après 2 : $\frac{24}{10}=2{,}4$. B est huit pas après 2 : $\frac{28}{10}=2{,}8$.')],r'A : $\frac{24}{10}=2{,}4$ ; B : $\frac{28}{10}=2{,}8$.'),
('Placer vingt-sept dixièmes',"Vingt dixièmes amènent à 2 ; il reste sept dixièmes.",[("Sept pas",r'C se place sept pas après 2. Son abscisse est $\frac{27}{10}=2{,}7=2+\frac{7}{10}$.')],r'C : $2{,}7=2+\frac{7}{10}$.'),
('Lire le pas du zoom',"Un dixième partagé en dix intervalles donne des centièmes.",[("D et E",r'D est six pas après $3{,}1$ : il repère $3{,}16=\frac{316}{100}$. E se place huit pas après $3{,}1$ : il repère $3{,}18=\frac{318}{100}$.'+'\n\n[IMAGE_2]'),("Deux échelles",'Sur la première portion, dix pas font une unité : un pas vaut un dixième. Sur le zoom, dix pas font un dixième : un pas vaut un centième.')],r'D : $\frac{316}{100}=3{,}16$ ; E : $\frac{318}{100}=3{,}18$.')],
[r'A : $\frac{24}{10}=2{,}4$ ; B : $\frac{28}{10}=2{,}8$.',r'C : $\frac{27}{10}=2{,}7=2+\frac{7}{10}$.',r'D : $\frac{316}{100}=3{,}16$ ; E : $\frac{318}{100}=3{,}18$ ; pas un centième sur le zoom.'],"Le même nombre d'intervalles sur deux dessins ne signifie pas le même pas : commencer par lire les valeurs des deux bornes.")

save('exercices.txt','\n\n===\n\n'.join(EX)+'\n\n===')
save('exercices_retires.txt','''4396 # Décomposition depuis la virgule intégrée à 4395 et 4397.
4399 # Passages entre écritures intégrés à 4397.
4404 # Valeur des chiffres et décompositions intégrées à 4398 ; mesures reprises dans 322.
4405 # Liens de fractions usuelles déjà travaillés dans 318 ; dixièmes et centièmes priorisés ici.
4406 # Justification des affirmations et rôle des zéros intégrés à 4401.''')
