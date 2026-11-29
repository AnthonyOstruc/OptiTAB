# -*- coding: utf-8 -*-
from pathlib import Path
import json
D=Path(__file__).resolve().parent
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_297.txt',r'''
Titre: Les nombres décimaux jusqu’aux millièmes

<!-- optitab:1 -->
::: objectifs
- Comprendre les dixièmes, centièmes et millièmes et leurs échanges.
- Relier fractions décimales, décompositions et écriture à virgule.
- Lire les rangs, comparer, ranger, encadrer et intercaler des nombres décimaux.
- Lire et placer un nombre sur une demi-droite graduée, même avec un zoom.
- Distinguer la partie entière de l'arrondi à l'entier.
:::

## I. Partager l'unité de plus en plus finement

Un instrument mesure une longueur de **$3$ mètres et $47$ millimètres**. Un mètre contient $1\,000$ millimètres : les $47$ millimètres représentent donc $\frac{47}{1\,000}$ de mètre. La longueur s'écrit $3{,}047$ mètres. Comment retrouver la place de chaque chiffre ?

::: definition Fractions décimales
Une fraction décimale a pour dénominateur $10$, $100$, $1\,000$… Dans ce chapitre, on travaille jusqu'aux **millièmes**.

L'unité partagée en dix donne des dixièmes. Un dixième partagé en dix donne des centièmes. Un centième partagé en dix donne des millièmes.
:::

[IMAGE_1]

::: propriete Les échanges à connaître
$$1=\frac{10}{10}=\frac{100}{100}=\frac{1\,000}{1\,000}$$
$$\frac1{10}=\frac{10}{100}=\frac{100}{1\,000}$$
$$\frac1{100}=\frac{10}{1\,000}$$
Dix millièmes font un centième ; dix centièmes font un dixième ; dix dixièmes font une unité.
:::

::: exemple Des fractions usuelles à reconnaître
Une moitié contient cinquante centièmes ; un quart contient vingt-cinq centièmes ; trois quarts en contiennent soixante-quinze.

| Fraction | Écriture décimale |
|---|---|
| $\frac12$ | $0{,}5$ |
| $\frac14$ | $0{,}25$ |
| $\frac34$ | $0{,}75$ |
| $\frac32$ | $1{,}5$ |
| $\frac42$ | $2$ |
| $\frac52$ | $2{,}5$ |
| $\frac1{10}$ | $0{,}1$ |
| $\frac1{100}$ | $0{,}01$ |
| $\frac1{1\,000}$ | $0{,}001$ |

Trois demis font une unité et un demi ; quatre demis font deux unités ; cinq demis font deux unités et un demi.
:::

## II. Lire, écrire et décomposer

::: definition La virgule repère les unités
Le chiffre placé juste avant la virgule est celui des unités. À droite viennent les **dixièmes**, les **centièmes**, puis les **millièmes**. Chaque rang vaut dix fois le rang situé juste à sa droite.

Un **nombre décimal** peut s'écrire avec une fraction décimale et avec une écriture à virgule finie. C'est un seul nombre, même si plusieurs écritures le représentent.
:::

[IMAGE_2]

::: exemple Quatre écritures du même nombre
$$3{,}047=\frac{3\,047}{1\,000}$$
$$3{,}047=3+\frac{47}{1\,000}$$
$$3{,}047=3+\frac4{100}+\frac7{1\,000}$$
On lit « trois unités et quarante-sept millièmes » ou « trois unités, quatre centièmes et sept millièmes ». Le zéro des dixièmes garde la place.
:::

::: methode Passer d'une écriture à l'autre
- De la fraction à la virgule : repérer les unités entières, puis placer les parts au bon rang. $\frac{237}{100}=2+\frac{37}{100}=2{,}37$.
- De la virgule à la fraction : avec trois chiffres après la virgule, compter les millièmes. $0{,}608=\frac{608}{1\,000}$.
- Pour décomposer : lire chaque rang. $2{,}37=2+\frac3{10}+\frac7{100}$.
:::

::: attention Chiffre et nombre de groupes
Dans $12{,}305$, le **chiffre des dixièmes** est $3$, mais le nombre contient **$123$ dixièmes complets** : $12$ unités font $120$ dixièmes, auxquels on ajoute $3$ dixièmes. Il reste $5$ millièmes.

Le chiffre des unités est $2$ ; le nombre d'unités entières est $12$.
:::

## III. Les zéros n'ont pas tous le même rôle

::: propriete Les zéros tout à droite
Ajouter ou retirer des zéros **à la fin de l'écriture après la virgule** ne change pas le nombre :
$$5{,}4=5{,}40=5{,}400$$
Quatre dixièmes, quarante centièmes et quatre cents millièmes représentent la même quantité.
:::

::: attention Les zéros de position sont utiles
$5{,}04$ n'est pas égal à $5{,}4$ : quatre centièmes ne sont pas quatre dixièmes. Dans $3{,}047$, supprimer le zéro donne $3{,}47$ et change la valeur.

La virgule n'est pas un mur entre deux entiers : $4{,}8$ est plus grand que $4{,}75$, même si $8<75$.
:::

## IV. Comparer, ranger, encadrer et intercaler

::: methode Comparer les mêmes rangs
Comparer les parties entières. Si elles sont égales, comparer les dixièmes, puis les centièmes et enfin les millièmes. Des zéros finaux aident à aligner les rangs.

$4{,}8=4{,}800$ et $4{,}75=4{,}750$ : $4{,}800>4{,}750$.

Ranger dans l'ordre **croissant**, c'est aller du plus petit au plus grand ; dans l'ordre **décroissant**, c'est l'inverse.
:::

::: exemple Encadrer $6{,}238$
- Entre deux entiers consécutifs : $6<6{,}238<7$.
- Entre deux dixièmes consécutifs : $6{,}2<6{,}238<6{,}3$.
- Entre deux centièmes consécutifs : $6{,}23<6{,}238<6{,}24$.
:::

::: methode Intercaler
Choisir un nombre qui respecte les deux bornes. Entre $1{,}99$ et $2$, on peut écrire $1{,}995$ : c'est plus grand que $1{,}990$ et plus petit que $2{,}000$.

« Strictement entre » interdit de reprendre les bornes. Entre $1{,}996$ et $1{,}997$, il n'y a aucun nombre avec **au plus trois chiffres après la virgule** : ce sont deux millièmes consécutifs.
:::

## V. Lire une graduation et continuer une suite

[IMAGE_3]

::: methode Le pas se lit entre les graduations
Entre $4{,}23$ et $4{,}24$, il y a dix intervalles pour un écart d'un centième. Chaque pas vaut donc **un millième**, soit $0{,}001$. $A$, au cinquième pas, repère $4{,}235$.

Un zoom agrandit le dessin, pas la valeur des nombres. Toujours lire les bornes et compter les **intervalles**, pas les traits.
:::

::: methode Avancer d'un rang régulier
- De $0{,}1$ en $0{,}1$ : $2{,}8$ ; $2{,}9$ ; $3{,}0$ ; $3{,}1$.
- De $0{,}01$ en $0{,}01$ : $0{,}98$ ; $0{,}99$ ; $1{,}00$ ; $1{,}01$.
- De $0{,}001$ en $0{,}001$ : $0{,}998$ ; $0{,}999$ ; $1{,}000$ ; $1{,}001$.

À chaque passage de dix parts à une part du rang supérieur, on fait l'échange : dix millièmes deviennent un centième, par exemple.
:::

## VI. Partie entière ou arrondi ?

::: definition Deux questions différentes
La **partie entière** compte les unités entières : celle de $3{,}8$ est $3$.

L'**arrondi à l'entier** est l'entier le plus proche : celui de $3{,}8$ est $4$. C'est une **approximation**, pas la valeur exacte.
:::

[IMAGE_4]

::: methode Observer les dixièmes
- Si le chiffre des dixièmes est inférieur à $5$, garder la partie entière.
- S'il est supérieur ou égal à $5$, choisir l'entier suivant.

À mi-chemin, on choisit l'entier supérieur : **$3{,}5$ s'arrondit à $4$**. $9{,}499$ s'arrondit à $9$ ; $9{,}500$ et $9{,}501$ s'arrondissent à $10$.
:::

::: retenir
Je relie les écritures aux parts de l'unité. Je garde les zéros de position et je compare les mêmes rangs. Je lis le pas avant de placer un point. Je distingue toujours le nombre exact, sa partie entière et son arrondi.
:::
''')
write('fiche_235.txt',r'''
Titre: Les nombres décimaux jusqu’aux millièmes

<!-- optitab:1 -->
::: retenir Les rangs et les échanges
**Unités | dixièmes | centièmes | millièmes**

$1$ unité = $10$ dixièmes = $100$ centièmes = $1\,000$ millièmes.

$1$ dixième = $10$ centièmes ; $1$ centième = $10$ millièmes.

$\frac12=0{,}5$ ; $\frac14=0{,}25$ ; $\frac34=0{,}75$.
:::

::: methode Quatre écritures
$$3{,}047=\frac{3\,047}{1\,000}=3+\frac{47}{1\,000}$$
$$3{,}047=3+\frac4{100}+\frac7{1\,000}$$
« Trois unités et quarante-sept millièmes ». Le zéro garde le rang des dixièmes. $5{,}4=5{,}400$, mais $5{,}04\ne5{,}4$.
:::

::: methode Comparer et se repérer
- Comparer les mêmes rangs, de gauche à droite ; ajouter des zéros finaux si utile.
- Encadrer : choisir les bornes consécutives du rang demandé.
- Intercaler : respecter les deux bornes ; en millièmes, $1{,}995$ est entre $1{,}99$ et $2$.
- Graduation : lire les bornes, compter les intervalles et trouver le pas. Un zoom ne change pas la valeur des nombres.
:::

::: methode Partie entière et arrondi
$3{,}8$ : partie entière **$3$**, arrondi **$4$**.

Pour arrondir à l'entier, regarder les dixièmes : de $0$ à $4$, garder la partie entière ; de $5$ à $9$, prendre l'entier suivant. À mi-chemin, $3{,}5$ s'arrondit à $4$.
:::

::: attention
Chiffre et nombre de groupes diffèrent : dans $12{,}305$, chiffre des dixièmes $3$, nombre de dixièmes complets $123$. Un arrondi est une approximation, pas une égalité exacte.
:::
''')
EX=[]
def nl(s):return s.replace(r'\n','\n')
def ex(eid,title,diff,intro,qs,cor,sol,attention):
    b=f'=== {title}\nId: {eid}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{intro}\n\n'
    b+='\n'.join(f'{i}. {q}' for i,q in enumerate(qs,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
    for i,(titre,meth,etapes,result) in enumerate(cor,1):
        b+=f'\n## Question {i} : {titre}\n\n::: methode\n{meth}\n:::\n'
        for t,c in etapes:b+=f'\n::: etape {t}\n{c}\n:::\n'
        b+=f'\n::: resultat\n{result}\n:::\n'
    b+=f'\n::: attention Erreur fréquente\n{attention}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
    b+='\n'.join(f'{i}. {q}' for i,q in enumerate(sol,1));EX.append(b)

ex(3948,'Découverte - Des parts de l’unité','easy',nl(r'Chaque carré entier représente une unité et contient cent petites cases égales.\n\n[IMAGE_1]'),[
r'Combien de centièmes font une unité ? un dixième ? Combien de millièmes font un centième ?',r'Reproduire le support et représenter $\frac{143}{100}$. Donner une écriture avec un entier et une fraction inférieure à $1$, puis une écriture à virgule.',r'Compléter les écritures décimales de $\frac12$, $\frac14$ et $\frac34$ en utilisant des centièmes. Écrire aussi $\frac32$, $\frac42$ et $\frac52$ avec un entier et, si besoin, des dixièmes.'],[
('Échanger des parts','Chaque rang se partage en dix parts du rang suivant.',[('Compter les échanges',r'Une unité contient dix dixièmes et chaque dixième contient dix centièmes : $10\times10=100$ centièmes. Un dixième contient $10$ centièmes. Un centième contient $10$ millièmes.')],r'**$100$ centièmes ; $10$ centièmes ; $10$ millièmes.**'),
('Représenter une fraction supérieure à $1$','Regrouper d’abord les centièmes en unités entières.',[('Partager les $143$ centièmes',nl(r'$143=100+43$ : cent centièmes remplissent le premier carré ; on colorie encore $43$ cases du second, soit quatre lignes de dix et trois cases.\n\n[IMAGE_2]'))],r'**$\frac{143}{100}=1+\frac{43}{100}=1{,}43$.**'),
('Reconnaître les fractions usuelles','Partager l’unité en moitiés ou en quarts, puis regrouper les parts.',[('Trouver les centièmes',r'La moitié de cent cases en contient $50$ : $\frac12=\frac{50}{100}=0{,}50=0{,}5$. Un quart en contient $25$ : $\frac14=\frac{25}{100}=0{,}25$. Trois quarts en contiennent $75$ : $\frac34=\frac{75}{100}=0{,}75$.'),('Regrouper des demis',r'Trois demis font une unité et un demi : $\frac32=1+\frac12=1{,}5$. Quatre demis font deux unités : $\frac42=2$. Cinq demis font deux unités et un demi : $\frac52=2+\frac12=2{,}5$.')],nl(r'**$\frac12=0{,}5$ ; $\frac14=0{,}25$ ; $\frac34=0{,}75$.**\n\n**$\frac32=1{,}5$ ; $\frac42=2$ ; $\frac52=2{,}5$.**'))],
[r'$100$ ; $10$ ; $10$.',r'$1+\frac{43}{100}=1{,}43$.',nl(r'$0{,}5$ ; $0{,}25$ ; $0{,}75$ ;\n$1{,}5$ ; $2$ ; $2{,}5$.')],r'Le dénominateur indique la taille des parts : $143$ centièmes dépassent une unité, ils ne représentent pas $0{,}143$.')

ex(3949,'Découverte - D’une écriture à l’autre','easy',nl(r'Le tableau peut aider à placer les chiffres ; la virgule se situe après les unités.\n\n[IMAGE_1]'),[
r'Écrire $\frac{237}{100}$ avec une virgule, avec un entier et une fraction inférieure à $1$, puis par rangs.',r'Écrire « six unités et quarante-cinq millièmes » avec une virgule. Donner la fraction décimale correspondante et la décomposition par rangs.',r'Lire $4{,}207$ de deux façons et l’écrire comme fraction décimale puis comme entier plus une fraction inférieure à $1$.'],[
('Coder des centièmes','Regrouper cent centièmes par unité, puis lire les rangs.',[('Séparer unités et reste',r'$237=2\times100+37$. Les $37$ centièmes font trois dixièmes et sept centièmes.')],r'**$2{,}37=2+\frac{37}{100}$.** Par rangs : **$2+\frac3{10}+\frac7{100}$.**'),
('Placer des millièmes','Quarante-cinq millièmes font quatre centièmes et cinq millièmes.',[('Garder le rang vide',nl(r'Il n’y a aucun dixième : on écrit un zéro à ce rang. Les chiffres sont $6$ unités, $0$ dixième, $4$ centièmes et $5$ millièmes. Les six unités font $6\,000$ millièmes, avec encore $45$ millièmes.\n\n[IMAGE_2]'))],r'**$6{,}045=\frac{6\,045}{1\,000}$.** Par rangs : **$6+\frac4{100}+\frac5{1\,000}$.**'),
('Lire et retrouver les parts','Lire le nombre de millièmes ou détailler les rangs.',[('Deux lectures',r'On peut lire « quatre unités et deux cent sept millièmes » ou « quatre unités, deux dixièmes et sept millièmes ». Quatre unités font $4\,000$ millièmes, et on ajoute $207$ millièmes.')],r'**$4{,}207=\frac{4\,207}{1\,000}=4+\frac{207}{1\,000}$.**')],
[r'$2{,}37=2+\frac{37}{100}=2+\frac3{10}+\frac7{100}$.',r'$6{,}045=\frac{6\,045}{1\,000}=6+\frac4{100}+\frac5{1\,000}$.',nl(r'Quatre unités et deux cent sept millièmes ; quatre unités, deux dixièmes et sept millièmes.\n$\frac{4\,207}{1\,000}=4+\frac{207}{1\,000}$.')],r'Dans $6{,}045$, le zéro des dixièmes est indispensable. $6{,}45$ ne représente pas la même quantité.')

ex(3950,'Découverte - Zéros, chiffres et groupes','easy',nl(r'On compare des étiquettes et on lit le nombre $12{,}305$. Le tableau de rangs est à compléter.\n\n[IMAGE_1]'),[
r'Parmi $5{,}4$, $5{,}40$, $5{,}400$ et $5{,}04$, quelles écritures désignent le même nombre ? Justifier.',r'Dans $12{,}305$, donner le chiffre des unités, celui des dixièmes, celui des centièmes et celui des millièmes.',r'Combien $12{,}305$ contient-il d’unités entières ? de dixièmes complets ? de centièmes complets ? de millièmes ?'],[
('Choisir les écritures égales','Seuls les zéros finaux après la virgule peuvent être retirés sans déplacer les autres chiffres.',[('Revenir aux parts',r'Quatre dixièmes font quarante centièmes ou quatre cents millièmes : $5{,}4=5{,}40=5{,}400$. Dans $5{,}04$, le $4$ représente quatre centièmes ; la quantité est plus petite.')],r'**$5{,}4$, $5{,}40$ et $5{,}400$** désignent le même nombre ; **$5{,}04$ est différent**.'),
('Lire chaque chiffre','Repérer les unités juste avant la virgule, puis les trois rangs à droite.',[('Compléter le tableau',nl(r'$12{,}305$ contient une dizaine, deux unités, trois dixièmes, zéro centième et cinq millièmes.\n\n[IMAGE_2]'))],r'Unités : **$2$** ; dixièmes : **$3$** ; centièmes : **$0$** ; millièmes : **$5$**.'),
('Compter tous les groupes','Un nombre de groupes tient compte aussi des rangs plus grands.',[('Compter par taille de part',r'Il y a $12$ unités entières. Ces unités font $120$ dixièmes ; avec $3$ dixièmes, cela donne $123$ dixièmes complets. Ils font $1\,230$ centièmes complets. Avec les $5$ millièmes restants, le nombre contient $12\,305$ millièmes.')],r'**$12$ unités ; $123$ dixièmes ; $1\,230$ centièmes ; $12\,305$ millièmes.**')],
[r'$5{,}4=5{,}40=5{,}400$ ; $5{,}04$ est différent.',r'$2$ ; $3$ ; $0$ ; $5$.',r'$12$ ; $123$ ; $1\,230$ ; $12\,305$.'],r'Un chiffre est un seul symbole. Le nombre de dixièmes compte tous les dixièmes contenus dans les unités et les dizaines.')

ex(3958,'Entraînement - Ranger des écritures mélangées','medium',r'Voici cinq étiquettes : $4{,}305$ ; $\frac{43}{10}$ ; $\frac{4\,309}{1\,000}$ ; $4{,}35$ ; $4{,}03$.',[
r'Les écrire toutes avec trois chiffres après la virgule et les ranger dans l’ordre croissant.',r'Donner le rangement décroissant. Nino affirme que $4{,}35$ est plus petit que $4{,}305$ car $35<305$. Expliquer son erreur.'],[
('Comparer des rangs alignés','Exprimer chaque étiquette en millièmes pour comparer les mêmes tailles de parts.',[('Réécrire',r'$\frac{43}{10}=4{,}3=4{,}300$ ; $\frac{4\,309}{1\,000}=4{,}309$ ; $4{,}35=4{,}350$ ; $4{,}03=4{,}030$. Les cinq parties entières valent $4$.'),('Comparer les chiffres',r'$030<300<305<309<350$ quand on compte les millièmes après les quatre unités.')],nl(r'**Ordre croissant :** $4{,}03<4{,}3<4{,}305$,\npuis $4{,}305<4{,}309<4{,}35$.')),
('Inverser le rangement et vérifier une erreur','Ranger du plus grand au plus petit et comparer des rangs de même valeur.',[('Remettre les centièmes à leur place',r'Dans $4{,}35$, il y a cinq centièmes ; dans $4{,}305$, il n’y en a aucun. Les dixièmes sont égaux, mais $5>0$ au rang des centièmes. Comparer $35$ et $305$ mélange des centièmes et des millièmes.')],nl(r'**Ordre décroissant :** $4{,}35>4{,}309>4{,}305$,\npuis $4{,}305>4{,}3>4{,}03$. **Nino a tort.**'))],
[nl(r'$4{,}03<4{,}3<4{,}305$,\npuis $4{,}305<4{,}309<4{,}35$.'),nl(r'$4{,}35>4{,}309>4{,}305$,\npuis $4{,}305>4{,}3>4{,}03$. Nino mélange les rangs.')],r'Le nombre de chiffres après la virgule ne permet pas de comparer les valeurs.')

ex(3954,'Entraînement - Des suites qui changent de rang','medium',r'Continuer chaque suite en écrivant les trois nombres suivants. Expliquer l’échange effectué au passage du nombre entier.',[
r'De $0{,}1$ en $0{,}1$ : $2{,}8$ ; $2{,}9$ ; …',r'De $0{,}01$ en $0{,}01$ : $0{,}98$ ; $0{,}99$ ; …',r'De $0{,}001$ en $0{,}001$ : $0{,}998$ ; $0{,}999$ ; …'],[
('Avancer d’un dixième','Compter les dixièmes et échanger dix dixièmes contre une unité.',[('Passer de $2{,}9$ au suivant',r'Deux unités et neuf dixièmes, puis encore un dixième, donnent trois unités. Ensuite viennent trois unités et un dixième, puis trois unités et deux dixièmes.')],r'Les trois suivants sont **$3{,}0$ ; $3{,}1$ ; $3{,}2$**.'),
('Avancer d’un centième','Compter les centièmes jusqu’à cent pour former une unité.',[('Passer de $0{,}99$ au suivant',r'Quatre-vingt-dix-neuf centièmes, puis un centième, donnent cent centièmes : $1{,}00$. On poursuit avec un centième, puis deux centièmes de plus.')],r'Les trois suivants sont **$1{,}00$ ; $1{,}01$ ; $1{,}02$**.'),
('Avancer d’un millième','Mille millièmes font une unité.',[('Effectuer les échanges',r'À $999$ millièmes, ajouter un millième donne $1\,000$ millièmes, soit $1{,}000$. Les suivants comptent $1\,001$ puis $1\,002$ millièmes.')],r'Les trois suivants sont **$1{,}000$ ; $1{,}001$ ; $1{,}002$**.')],
[r'$3{,}0$ ; $3{,}1$ ; $3{,}2$.',r'$1{,}00$ ; $1{,}01$ ; $1{,}02$.',r'$1{,}000$ ; $1{,}001$ ; $1{,}002$.'],r'Après $0{,}999$ en avançant d’un millième, on obtient $1{,}000$, pas $0{,}1000$.')

ex(3960,'Entraînement - Trois graduations, trois pas','medium',nl(r'Les trois dessins montrent des portions de demi-droites graduées.\n\n[IMAGE_1]'),[
r'Sur la première, déterminer le pas et lire le nombre repéré par $A$. L’écrire aussi comme fraction de dénominateur $10$.',r'Sur la deuxième, déterminer le pas et lire $B$. Donner la fraction décimale de dénominateur $100$ correspondante.',r'Sur la troisième, déterminer le pas, lire $C$ et placer $D$ au nombre $4{,}238$. Écrire $C$ sous forme d’une fraction de dénominateur $1\,000$.'],[
('Lire des dixièmes','Compter les intervalles entre les deux valeurs connues.',[('Trouver le pas puis le point',r'De $0{,}6$ à $1{,}0$, quatre intervalles couvrent quatre dixièmes. Chaque pas vaut $0{,}1$. $A$ est au deuxième pas après $0{,}6$ : on passe par $0{,}7$, puis $0{,}8$.')],r'Pas **$0{,}1$** ; **$A$ repère $0{,}8=\frac8{10}$**.'),
('Lire des centièmes','Lire les bornes et compter dix intervalles.',[('Trouver le pas puis avancer',r'De $2{,}30$ à $2{,}40$, les dix intervalles couvrent un dixième, soit dix centièmes. Chaque pas vaut $0{,}01$. $B$ est sept pas après $2{,}30$, donc $2{,}37$.')],r'Pas **$0{,}01$** ; **$B$ repère $2{,}37=\frac{237}{100}$**.'),
('Lire et placer des millièmes','Un centième partagé en dix intervalles donne des millièmes.',[('Lire $C$',r'Entre $4{,}230$ et $4{,}240$, chaque pas vaut $0{,}001$. $C$ est au quatrième pas : $4{,}234$.'),('Placer $D$',nl(r'$4{,}238$ est au huitième pas après $4{,}230$, ou quatre pas après $C$.\n\n[IMAGE_2]'))],r'Pas **$0{,}001$** ; **$C$ repère $4{,}234=\frac{4\,234}{1\,000}$** ; $D$ est au huitième pas.')],
[r'$0{,}1$ ; $A=0{,}8=\frac8{10}$.',r'$0{,}01$ ; $B=2{,}37=\frac{237}{100}$.',r'$0{,}001$ ; $C=4{,}234=\frac{4\,234}{1\,000}$ ; $D$ au huitième pas.'],r'Le dessin le plus large n’a pas forcément le plus grand pas. Il faut lire les nombres, puis compter les intervalles.')

ex(3965,'Problème - Le podium du saut','medium',r'Au saut en longueur, Aya réalise $3{,}205$ m, Lou $3{,}25$ m et Mia $3{,}209$ m. Le record de leur groupe est $3{,}210$ m.',[
r'Établir le podium, de la meilleure performance à la troisième. Justifier en comparant les mêmes rangs.',r'Qui bat le record du groupe ? Le fait d’avoir la même partie entière suffit-il pour décider ?'],[
('Classer les performances','Une plus grande longueur donne une meilleure performance.',[('Écrire en millièmes de mètre',r'Lou : $3{,}25=3{,}250$ m. Les trois nombres ont trois unités et deux dixièmes. Lou a cinq centièmes, contre zéro pour Aya et Mia. Entre celles-ci, $209$ millièmes sont plus grands que $205$ millièmes.')],r'**$1$ : Lou ; $2$ : Mia ; $3$ : Aya.** $3{,}250>3{,}209>3{,}205$.'),
('Comparer au record','Comparer chaque performance exacte à $3{,}210$ m.',[('Tester les candidats',r'$3{,}250>3{,}210$ : Lou bat le record. $3{,}209<3{,}210$ et $3{,}205<3{,}210$ : Mia et Aya ne le battent pas. Toutes les parties entières valent $3$, mais les parties décimales diffèrent.')],r'**Lou seule bat le record.** La partie entière ne suffit pas à comparer les sauts.')],
[r'Lou, puis Mia, puis Aya.',r'Lou seule. Non, il faut comparer aussi les rangs après la virgule.'],r'Pour un saut, la plus grande longueur gagne. $3{,}25$ représente $3{,}250$ m, pas $3{,}025$ m.')

ex(3966,'Problème - Les étiquettes des sachets','medium',nl(r'Une balance affiche les masses en kilogrammes avec au plus trois chiffres après la virgule. Pour un lot, on accepte seulement les sachets de masse strictement comprise entre $1{,}99$ kg et $2$ kg. Une étiquette indique $1{,}996$ kg.\n\n[IMAGE_1]'),[
r'Encadrer $1{,}996$ entre deux entiers consécutifs, puis entre deux dixièmes consécutifs, puis entre deux centièmes consécutifs.',r'La consigne du lot demande en plus un chiffre des millièmes pair. Quelles sont toutes les masses affichables acceptées ?',r'Une étiquette doit être strictement entre $1{,}996$ kg et $1{,}997$ kg, avec au plus trois chiffres après la virgule. Est-ce possible ? Expliquer.'],[
('Choisir les bonnes bornes','Respecter le rang de précision demandé.',[('Repérer les voisins',r'Le nombre est après $1$ et avant $2$. Au dixième, il est après $1{,}9$ et avant $2{,}0$. Au centième, il est après $1{,}99$ et avant $2{,}00$.')],nl(r'**$1<1{,}996<2$.**\n\n**$1{,}9<1{,}996<2{,}0$.**\n\n**$1{,}99<1{,}996<2{,}00$.**')),
('Chercher toutes les étiquettes','Écrire les candidats en millièmes, sans reprendre les bornes.',[('Éliminer les chiffres interdits',nl(r'Les nombres possibles commencent par $1{,}99$ et finissent par un chiffre de $1$ à $9$. Les chiffres pairs sont $2$, $4$, $6$, $8$. Le chiffre $0$ redonnerait la borne $1{,}990=1{,}99$, exclue.\n\n[IMAGE_2]'))],r'**$1{,}992$ kg ; $1{,}994$ kg ; $1{,}996$ kg ; $1{,}998$ kg.**'),
('Vérifier s’il reste une place','Deux millièmes consécutifs n’ont aucun millième entre eux.',[('Compter les millièmes',r'$1{,}996=\frac{1\,996}{1\,000}$ et $1{,}997=\frac{1\,997}{1\,000}$. Il n’existe aucun entier strictement entre $1\,996$ et $1\,997$ pour compter un nombre intermédiaire de millièmes.')],r'**Non, avec au plus trois chiffres après la virgule.**')],
[nl(r'$1<1{,}996<2$ ;\n$1{,}9<1{,}996<2{,}0$ ;\n$1{,}99<1{,}996<2{,}00$.'),r'$1{,}992$ ; $1{,}994$ ; $1{,}996$ ; $1{,}998$ kg.',r'Non avec la précision demandée.'],r'Une borne strictement exclue ne peut pas devenir une réponse en ajoutant simplement un zéro final.')

ex(3968,'Problème - L’écran arrondit la mesure','medium',nl(r'Un instrument conserve les longueurs exactes en mémoire et peut afficher une approximation au mètre près. On étudie $3{,}8$ m, puis $9{,}499$ m, $9{,}500$ m et $9{,}501$ m.\n\n[IMAGE_1]'),[
r'Donner la partie entière de $3{,}8$, puis son arrondi à l’entier. Pourquoi les réponses diffèrent-elles ?',r'Quel entier l’écran affiche-t-il pour chacune des trois longueurs proches de $9{,}5$ m ? Justifier aussi le cas exactement à mi-chemin.',r'Deux longueurs ont le même affichage arrondi. Sont-elles forcément égales ? Utiliser les données pour répondre.'],[
('Distinguer deux informations','La partie entière compte les unités complètes ; l’arrondi cherche l’entier le plus proche.',[('Lire puis situer',r'$3{,}8$ contient trois unités entières et huit dixièmes. Il est plus proche de $4$ que de $3$ : il dépasse le milieu $3{,}5$.')],r'Partie entière **$3$** ; arrondi **$4$**. La mesure exacte reste **$3{,}8$ m**.'),
('Arrondir autour du milieu','Comparer au milieu $9{,}5$ entre $9$ et $10$.',[('Traiter les trois cas',nl(r'$9{,}499<9{,}500$ : le premier nombre est du côté de $9$. $9{,}500=9{,}5$ est exactement au milieu : par convention, on choisit $10$. $9{,}501>9{,}500$ est du côté de $10$.\n\n[IMAGE_2]'))],r'Affichages arrondis : **$9$ m ; $10$ m ; $10$ m**.'),
('Vérifier ce que dit l’affichage','Un arrondi peut être commun à plusieurs valeurs exactes.',[('Comparer deux valeurs conservées',r'$9{,}500$ m et $9{,}501$ m s’affichent toutes deux $10$ m après arrondi, mais $9{,}500<9{,}501$.')],r'**Non.** Un même arrondi ne garantit pas des mesures égales.')],
[r'$3$ ; $4$.',r'$9$ m ; $10$ m ; $10$ m.',r'Non : $9{,}500$ m et $9{,}501$ m sont différentes malgré leur arrondi commun.'],r'On n’écrit pas $9{,}501=10$. On dit « son arrondi à l’entier est $10$ ».')

ex(3967,'Synthèse - La borne du parcours','hard',nl(r'Un parcours est repéré en kilomètres depuis son départ. Les trois dessins agrandissent successivement une portion de la même demi-droite. Une borne $P$ est marquée sur le dernier zoom.\n\n[IMAGE_1]'),[
r'Lire la position de $P$ en kilomètres. L’écrire avec une virgule, comme fraction décimale et comme entier plus une fraction inférieure à $1$.',r'Encadrer cette position entre deux centièmes consécutifs. Donner sa partie entière et son arrondi à l’entier, en précisant ce qui est exact et ce qui est approché.',r'On veut installer une borne entre $P$ et la position $33{,}920$ km, avec une position exprimable en millièmes de kilomètre. Donner toutes les possibilités, puis placer $R$ à $33{,}918$ km.'],[
('Lire trois zooms','Identifier la valeur d’un intervalle sur le dernier dessin.',[('Suivre les agrandissements',r'Le premier dessin va de $33$ à $34$ avec des pas de $0{,}1$. Le deuxième va de $33{,}9$ à $34{,}0$ avec des pas de $0{,}01$. Le dernier va de $33{,}91$ à $33{,}92$ : dix pas couvrent un centième, donc chaque pas vaut $0{,}001$.'),('Lire le sixième pas',r'$P$ est six pas après $33{,}910$ : on lit $33{,}916$. Ce sont $33\,916$ millièmes de kilomètre, soit $33$ unités et $916$ millièmes.')],r'**$P$ est à $33{,}916$ km.** $\frac{33\,916}{1\,000}=33+\frac{916}{1\,000}$. '),
('Encadrer et arrondir','Utiliser les bornes du dernier zoom puis les unités et dixièmes.',[('Séparer les deux questions',r'$33{,}910<33{,}916<33{,}920$ donne l’encadrement au centième. La partie entière est $33$. Le chiffre des dixièmes est $9$, donc l’entier le plus proche est $34$.')],r'**$33{,}91<33{,}916<33{,}92$.** Partie entière exacte : **$33$**. Arrondi à l’entier : **$34$**, qui est une approximation.'),
('Choisir les positions intermédiaires','Compter les millièmes strictement entre les deux positions en kilomètres.',[('Lister sans les bornes',r'Après $33{,}916$, les millièmes successifs sont $33{,}917$, $33{,}918$, $33{,}919$, puis $33{,}920$. Cette dernière valeur est la borne exclue.'),('Placer $R$',nl(r'$R$ est au huitième pas après $33{,}910$, deux pas à droite de $P$.\n\n[IMAGE_2]'))],r'Positions possibles : **$33{,}917$ ; $33{,}918$ ; $33{,}919$ km**. $R$ est au huitième pas.')],
[nl(r'$33{,}916$ km ;\n$\frac{33\,916}{1\,000}=33+\frac{916}{1\,000}$.'),r'$33{,}91<33{,}916<33{,}92$ ; partie entière $33$, arrondi $34$.',r'$33{,}917$ ; $33{,}918$ ; $33{,}919$ km ; $R$ au huitième pas.'],r'Un zoom n’ajoute pas d’unités : il agrandit seulement une portion du parcours. L’arrondi à $34$ km ne remplace pas la position exacte de la borne.')

write('exercices.txt','\n\n===\n\n'.join(EX))
gardes={3948,3949,3950,3958,3954,3960,3965,3966,3968,3967}
meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
write('exercices_retires.txt','\n'.join(f"{e['id']} # {e['titre']} — capacité reprise dans une tâche conservée plus complète ; variante retirée pour garder dix exercices distincts." for e in meta['exercices'] if e['id'] not in gardes))
print('296 : cours, fiche et dix exercices rédigés.')
