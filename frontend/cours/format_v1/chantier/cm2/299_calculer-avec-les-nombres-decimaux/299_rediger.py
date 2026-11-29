# -*- coding: utf-8 -*-
"""Rédaction originale locale de299, sans base de données."""
from pathlib import Path
import json
D=Path(__file__).resolve().parent
def write(n,s):
    s=s.replace('$ €','$ €')
    (D/n).write_text(s.strip()+'\n',encoding='utf8')
write('cours_300.txt',r'''
Titre: Calculer avec les nombres décimaux

<!-- optitab:1 -->
::: objectifs
- Additionner et soustraire en respectant les rangs.
- Multiplier un décimal par un entier et partager par un entier de $1$ à $9$.
- Calculer mentalement avec la valeur des chiffres, les doubles et les moitiés.
- Estimer, contrôler et résoudre des problèmes avec des unités.
:::

## I. Réunir ou retirer : les mêmes rangs ensemble

Pour une construction, on assemble $14{,}68$ m de ruban et $5{,}7$ m de ruban. Il faut réunir des mètres, des dixièmes de mètre et des centièmes de mètre.

::: methode Additionner ou soustraire
1. Écrire les unités sous les unités, les dixièmes sous les dixièmes, etc. Les virgules sont alignées.
2. Compléter au besoin par des zéros : $5{,}7=5{,}70$.
3. Calculer de droite à gauche. Dix centièmes font un dixième ; dix dixièmes font une unité.
:::

[IMAGE_1]

::: exemple Les échanges de l'addition
Centièmes : $8+0=8$. Dixièmes : $6+7=13$, soit $1$ unité et $3$ dixièmes. Unités : $4+5+1=10$, soit $1$ dizaine et $0$ unité. Le total est $20{,}38$ m.
:::

::: exemple Retirer $8{,}75$ à $20$
On écrit $20=20{,}00$. Pour soustraire, on échange à travers les zéros : $20$ devient $1$ dizaine, $9$ unités, $9$ dixièmes et $10$ centièmes. Sa valeur est toujours $20$.

[IMAGE_2]

$10-5=5$ centièmes ; $9-7=2$ dixièmes ; $9-8=1$ unité ; $1-0=1$ dizaine.

$$20-8{,}75=11{,}25$$
Contrôle : $11{,}25+8{,}75=20$.
:::

::: attention Aligner les valeurs
On n'aligne pas le dernier chiffre de chaque nombre sans regarder son rang. Dans $5{,}7$, le $7$ représente des dixièmes ; il ne va pas sous les centièmes de $14{,}68$.
:::

## II. Répéter un décimal un nombre entier de fois

Sept objets à $3{,}48$ € coûtent sept fois le même prix. On peut compter en centimes : $3{,}48$ €, c'est $348$ centimes.

[IMAGE_3]

::: methode Multiplier par un entier
1. Choisir la petite unité : ici le centime, donc le centième d'euro.
2. Effectuer le produit entier : $348\times7=2\,436$ centimes.
3. Revenir aux euros : $2\,436$ centimes représentent $24{,}36$ €.
:::

::: exemple Un entier à plusieurs chiffres
Pour $2{,}35\times12$, on compte en centièmes : $235\times12=2\,820$. Le produit vaut donc $28{,}20$.

On peut vérifier par deux groupes : $2{,}35\times10=23{,}50$ et $2{,}35\times2=4{,}70$ ; leur somme vaut $28{,}20$.
:::

::: attention Retrouver la bonne unité
Le calcul entier donne ici des centimes ou des centièmes, pas des euros ou des unités entières. Oublier ce retour placerait mal la virgule.
:::

## III. Partager un décimal par un entier

On partage $18{,}6$ L en quatre quantités égales. On cherche un quotient exact ; on ne fait pas d'arrondi.

[IMAGE_4]

::: methode Continuer dans les rangs décimaux
- $18$ unités partagées en $4$ : $4$ unités chacun, reste $2$ unités.
- Au passage aux dixièmes, écrire la virgule au quotient. Les $2$ unités restantes font $20$ dixièmes, avec les $6$ dixièmes : $26$ dixièmes.
- $26$ partagé en $4$ donne $6$ dixièmes chacun, reste $2$ dixièmes.
- Ces $2$ dixièmes font $20$ centièmes : on peut écrire $18{,}60$. $20$ partagé en $4$ donne $5$ centièmes chacun, reste $0$.
:::

::: resultat
Chaque quantité mesure $4{,}65$ L, car $18{,}6\div4=4{,}65$.

Vérification : $4{,}65\times4=18{,}60$.
:::

::: attention Le zéro du quotient
Si le dividende est plus petit que le diviseur, la partie entière du quotient vaut $0$. Par exemple $0{,}6\div3=0{,}2$. On n'oublie ni ce zéro ni la virgule.
:::

## IV. Multiplier ou diviser par $10$, $100$, $1\,000$

::: propriete La valeur de chaque chiffre change
Multiplier par $10$ multiplie par dix la valeur représentée par chaque chiffre : un centième devient un dixième, un dixième devient une unité. Multiplier par $100$ ou $1\,000$ fait gagner deux ou trois rangs vers la gauche.

Diviser fait perdre un, deux ou trois rangs vers la droite. **La virgule reste le repère des unités et des dixièmes ; ce sont les chiffres qui changent de rang.**
:::

[IMAGE_5]

::: exemple
Dans $3{,}04$, le $4$ vaut quatre centièmes. Dans $3{,}04\times100=304$, il vaut quatre unités ; le $3$ représente trois centaines.

Pour diviser $6{,}3$ par $100$, le $6$ passe des unités aux centièmes et le $3$ des dixièmes aux millièmes : le résultat est $0{,}063$.
:::

::: attention Les zéros gardent les places
On ne se contente pas d'ajouter ou d'enlever des zéros à la fin. $4{,}6\times10=46$ ; $4{,}60$ désigne toujours le même nombre que $4{,}6$.
:::

## V. Calculer mentalement par les rangs

::: exemple Additionner des dixièmes
Pour $3{,}8+4{,}7$, on additionne $38$ dixièmes et $47$ dixièmes : $38+47=85$ dixièmes, soit $8{,}5$.

Autre méthode : $3+4=7$ et $0{,}8+0{,}7=1{,}5$ ; $7+1{,}5=8{,}5$.
:::

::: exemple Agir sur le bon rang
- $5{,}423+0{,}02=5{,}443$ : on ajoute deux centièmes.
- $0{,}458+0{,}006=0{,}464$ : quatorze millièmes deviennent un centième et quatre millièmes.
- $12{,}345+3=15{,}345$ : on ajoute trois unités, les rangs décimaux restent les mêmes.
:::

::: methode Doubles et moitiés
Le double de $4{,}35$ se calcule avec les centièmes : $435\times2=870$ centièmes, soit $8{,}70$.

La moitié de $12{,}6$ se calcule en dixièmes : $126$ dixièmes partagés en deux donnent $63$ dixièmes, soit $6{,}3$.
:::

::: retenir Moitiés d'impairs à connaître en écriture à virgule
| Nombre | Sa moitié |
|---|---|
| $1$ | $0{,}5$ |
| $3$ | $1{,}5$ |
| $5$ | $2{,}5$ |
| $7$ | $3{,}5$ |
| $9$ | $4{,}5$ |
| $11$ | $5{,}5$ |
| $13$ | $6{,}5$ |
| $15$ | $7{,}5$ |
:::

## VI. Des procédures efficaces

::: methode Diviser par $4$ ou par $8$
Pour diviser par $4$, prendre deux fois de suite la moitié. Pour diviser par $8$, prendre trois fois de suite la moitié.

Exemple pour $180\div4$ : moitié de $180$, $90$ ; moitié de $90$, $45$.

Exemple pour $100\div8$ : $100\div2=50$, puis $50\div2=25$, puis $25\div2=12{,}5$.
:::

::: methode Multiplier par $5$ ou par $50$
Multiplier par $5$, c'est multiplier par $10$ puis prendre la moitié, car $10=2\times5$.

Pour $2{,}46\times5$ : $2{,}46\times10=24{,}6$, puis la moitié de $24{,}6$ vaut $12{,}3$.

Multiplier par $50$, c'est multiplier par $100$ puis prendre la moitié, car $100=2\times50$.

Pour $3{,}24\times50$ : $3{,}24\times100=324$, puis $324\div2=162$.
:::

## VII. Estimer et vérifier avec l'unité

::: methode
1. Lire la situation et choisir le calcul.
2. Prévoir un résultat proche avec des nombres commodes : $18{,}6\div4$ est proche de $20\div4=5$.
3. Faire le calcul exact, puis vérifier : un quotient par la multiplication, une différence par l'addition.
4. Répondre avec l'unité : mètres, litres, euros…
:::

::: retenir
- Je garde les mêmes rangs ensemble et je justifie les échanges.
- Je compte en dixièmes, centièmes ou millièmes quand cela simplifie le calcul.
- Pour un produit, je reviens à l'unité de départ ; pour une division, je contrôle le reste nul.
- Je déplace les chiffres dans les rangs, pas la virgule dans un tableau de numération.
- Je contrôle la cohérence et je n'oublie pas l'unité.
:::
''')
write('fiche_238.txt',r'''
Titre: Calculer avec les nombres décimaux

<!-- optitab:1 -->
::: retenir Poser et contrôler
- Somme/différence : aligner les virgules et les rangs, compléter les zéros utiles, faire les échanges.
- Produit par un entier : calculer dans une petite unité, puis revenir à l'unité de départ. $3{,}48\times7=24{,}36$.
- Division par un entier : écrire la virgule au passage aux dixièmes, poursuivre jusqu'au reste nul. $18{,}6\div4=4{,}65$ ; vérifier $4{,}65\times4=18{,}6$.
:::

::: methode Valeur des chiffres
$\times10$, $\times100$, $\times1\,000$ : les chiffres gagnent $1$, $2$, $3$ rangs vers la gauche.

$\div10$, $\div100$, $\div1\,000$ : ils perdent $1$, $2$, $3$ rangs vers la droite.

La virgule reste entre unités et dixièmes.
:::

::: methode Calcul mental
- Somme : $3{,}8+4{,}7=8{,}5$.
- Double de $4{,}35$ : $8{,}7$ ; moitié de $12{,}6$ : $6{,}3$.
- Moitié d'un impair : partager l'entier précédent, puis ajouter $0{,}5$. Moitié de $9$ : $4{,}5$.
- $\div4$ : deux moitiés ; $\div8$ : trois moitiés successives.
- $\times5$ : $\times10$ puis moitié.
- $\times50$ : $\times100$ puis moitié.
:::

::: attention Mes vérifications
Un zéro final ne multiplie pas un décimal par dix. Un produit par un entier positif peut dépasser la quantité de départ ; un partage par un entier supérieur à $1$ la réduit. Estimer, vérifier exactement et nommer l'unité.
:::
''')
EX=[]
def q(n,t,m,st,r):
    s=f'## Question {n} : {t}\n\n::: methode\n{m}\n:::\n\n'
    for h,b in st:s+=f'::: etape {h}\n{b}\n:::\n\n'
    return s+f'::: resultat\n{r}\n:::\n'
def ex(i,t,d,eno,qs,att,sol):EX.append(f'=== {t}\nId: {i}\nDifficulté: {d}\n\nÉnoncé:\n<!-- optitab:1 -->\n{eno.strip()}\n\nÉtapes:\n<!-- optitab:1 -->\n'+'\n'.join(qs)+f'\n::: attention À vérifier\n{att}\n:::\n\nSolution:\n<!-- optitab:1 -->\n{sol.strip()}\n\n===')
ex(4011,'Découverte - Aligner les rangs pour payer','easy',r'''
Lina achète un livre à $12{,}75$ € et un jeu à $8{,}6$ €. Elle donne $30$ € au vendeur.

[IMAGE_1]

1. Estimer le prix total en utilisant $13$ € et $9$ €. Poser ensuite l'addition et calculer le prix exact. Expliquer la retenue des dixièmes.
2. Poser la soustraction pour calculer la monnaie rendue. Expliquer les échanges à travers les zéros.
3. Vérifier en réunissant le prix total et la monnaie rendue.
''',[
q(1,'Le prix total','On prévoit un ordre de grandeur, puis on aligne les unités et les rangs décimaux.', [('Estimer et préparer',r'$13+9=22$ € environ. On écrit $8{,}6=8{,}60$ pour aligner les centièmes.'),('Calculer',r'Centièmes : $5+0=5$. Dixièmes : $7+6=13$, soit une unité et trois dixièmes. Unités : $2+8+1=11$, soit une dizaine et une unité. Dizaines : $1+1=2$.'),('L’addition complétée',r'[IMAGE_2]')],r'Le prix total est $21{,}35$ €, proche des $22$ € prévus.'),
q(2,'La monnaie rendue','On écrit trente euros avec les centièmes, puis on échange sans modifier la quantité.', [('Préparer les rangs',r'$30=30{,}00$. On échange pour obtenir $2$ dizaines, $9$ unités, $9$ dixièmes et $10$ centièmes.'),('Retirer le prix',r'$10-5=5$ centièmes ; $9-3=6$ dixièmes ; $9-1=8$ unités ; $2-2=0$ dizaine.'),('La soustraction complétée',r'[IMAGE_3]')],r'Le vendeur rend $8{,}65$ €.'),
q(3,'Vérifier le paiement','Le prix et la monnaie doivent reconstituer les trente euros donnés.', [('Réunir les deux parties',r'$21{,}35+8{,}65=30{,}00$.')],r'La monnaie est vérifiée : $8{,}65$ €.')],r'Le $6$ de $8{,}6$ représente des dixièmes. L’écrire sous les centièmes ferait changer le prix du jeu.',r'''
1. Estimation $22$ € ; prix exact $21{,}35$ €.
2. $8{,}65$ €.
3. $21{,}35+8{,}65=30$.
''')
ex(4012,'Découverte - Répéter une longueur décimale','easy',r'''
Un atelier prépare $24$ rubans identiques, chacun long de $12{,}6$ cm. On veut calculer $12{,}6\times24$.

[IMAGE_1]

1. Donner une estimation en remplaçant les $24$ longueurs par $25$ longueurs de $12$ cm.
2. Calculer exactement en comptant d'abord les dixièmes de centimètre. Poser le produit entier utile et expliquer le retour aux centimètres.
3. Dans une autre fabrication, $103$ pièces mesurent chacune $4{,}08$ cm. Calculer la longueur totale en décomposant $103$ en $100+3$.
''',[
q(1,'Estimer','On utilise les nombres commodes proposés, seulement pour prévoir une grandeur proche.', [('Calcul approché',r'$25\times12=300$ cm.')],r'La longueur attendue est voisine de $300$ cm.'),
q(2,'Compter les dixièmes','Chaque ruban contient cent vingt-six dixièmes de centimètre.', [('Les produits partiels',r'$126\times4=504$ dixièmes. $126\times20=2\,520$ dixièmes.'),('Réunir et revenir à l’unité',r'$504+2\,520=3\,024$ dixièmes, soit $302{,}4$ cm.'),('Le produit en dixièmes',r'[IMAGE_2]')],r'$12{,}6\times24=302{,}4$ ; longueur totale $302{,}4$ cm.'),
q(3,'Cent pièces puis trois pièces','On calcule les deux groupes de pièces et on réunit leurs longueurs.', [('Les deux longueurs',r'$4{,}08\times100=408$ cm. $4{,}08\times3=12{,}24$ cm.'),('La longueur totale',r'$408+12{,}24=420{,}24$ cm.')],r'Les $103$ pièces mesurent au total $420{,}24$ cm.')],r'Le produit entier $3\,024$ compte des dixièmes de centimètre. Il faut revenir aux centimètres : ce n’est pas une longueur de $3\,024$ cm.',r'''
1. Environ $300$ cm.
2. $302{,}4$ cm.
3. $420{,}24$ cm.
''')
ex(4023,'Découverte - Diviser jusqu’au reste nul','easy',r'''
Poser les trois divisions. Les quotients sont exacts au plus tard au centième ; aucun arrondi n'est demandé. Contrôler chaque quotient par une multiplication.

[IMAGE_1]

1. $14{,}82\div6$.
2. $8{,}7\div6$. Expliquer pourquoi on peut écrire un zéro après le $7$.
3. $0{,}84\div7$. Expliquer le zéro avant la virgule du quotient.
''',[
q(1,'Partager quatorze unités et quatre-vingt-deux centièmes','On avance dans les rangs, en plaçant la virgule au passage aux dixièmes.', [('Unités',r'$14=6\times2+2$ : deux unités au quotient, reste deux unités.'),('Dixièmes et centièmes',r'Les deux unités font vingt dixièmes ; avec les huit dixièmes, on partage $28$ dixièmes. $28=6\times4+4$. Avec les deux centièmes, les quatre dixièmes restants font $42$ centièmes. $42=6\times7$ : reste nul.'),('La division posée',r'[IMAGE_2]')],r'$14{,}82\div6=2{,}47$. Contrôle : $2{,}47\times6=14{,}82$.'),
q(2,'Continuer au centième','Un zéro final ne change pas la valeur du dividende.', [('Unités et dixièmes',r'$8=6\times1+2$. Puis $27$ dixièmes donnent $4$ dixièmes au quotient et $3$ dixièmes de reste, car $27=6\times4+3$.'),('Les centièmes',r'On écrit $8{,}7=8{,}70$. Les trois dixièmes restants font $30$ centièmes. $30=6\times5$ : reste nul.'),('La division posée',r'[IMAGE_3]')],r'$8{,}7\div6=1{,}45$. Contrôle : $1{,}45\times6=8{,}70$.'),
q(3,'Un quotient plus petit que un','Le dividende est plus petit que le diviseur : aucune unité entière au quotient.', [('Écrire zéro unité',r'La partie entière du quotient est $0$, puis on écrit la virgule.'),('Dixièmes et centièmes',r'$8$ dixièmes partagés en $7$ donnent $1$ dixième, reste $1$ dixième. Avec les quatre centièmes, cela fait $14$ centièmes. $14=7\times2$ : reste nul.'),('La division posée',r'[IMAGE_4]')],r'$0{,}84\div7=0{,}12$. Contrôle : $0{,}12\times7=0{,}84$.')],r'On ne supprime pas le zéro de $0{,}12$. Sans lui et sans la virgule, $12$ ne représente pas le même quotient.',r'''
1. $2{,}47$.
2. $1{,}45$.
3. $0{,}12$.
''')
ex(4020,'Entraînement - Les chiffres changent de rang','medium',r'''
Utiliser la valeur des chiffres. Dans un tableau de numération, la virgule garde toujours la même place entre unités et dixièmes.

[IMAGE_1]

1. Calculer $0{,}407\times10$, $0{,}407\times100$ et $0{,}407\times1\,000$. Préciser le rang du chiffre $4$ dans chaque résultat.
2. Calculer $63\div10$, $63\div100$, $63\div1\,000$, puis $5{,}2\div100$.
3. Noé écrit $3{,}04\times100=30{,}4$. Corriger en expliquant la valeur du $4$ avant et après la multiplication.
''',[
q(1,'Multiplier','Chaque multiplication fait gagner un, deux ou trois rangs aux chiffres.', [('Un rang',r'$0{,}407\times10=4{,}07$ : le $4$ passe des dixièmes aux unités.'),('Deux puis trois rangs',r'$0{,}407\times100=40{,}7$ : le $4$ est aux dizaines. $0{,}407\times1\,000=407$ : le $4$ est aux centaines.'),('Le dernier déplacement',r'[IMAGE_2]')],r'$4{,}07$ (unités) ; $40{,}7$ (dizaines) ; $407$ (centaines).'),
q(2,'Diviser','Les chiffres perdent des rangs ; on écrit les zéros nécessaires pour garder leurs places.', [('Le nombre soixante-trois',r'$63\div10=6{,}3$ ; $63\div100=0{,}63$ ; $63\div1\,000=0{,}063$.'),('Le nombre cinq unités et deux dixièmes',r'En divisant $5{,}2$ par $100$, le $5$ passe aux centièmes et le $2$ aux millièmes : $5{,}2\div100=0{,}052$.')],r'$6{,}3$ ; $0{,}63$ ; $0{,}063$ ; $0{,}052$.'),
q(3,'Corriger le changement de valeur','Cent fois quatre centièmes font quatre unités.', [('Comparer les rangs',r'Dans $3{,}04$, le $4$ représente quatre centièmes. Après multiplication par $100$, il doit représenter quatre unités. Le $3$ passe des unités aux centaines.')],r'$3{,}04\times100=304$, et non $30{,}4$.')],r'Ajouter un zéro final ne multiplie pas le nombre : $0{,}4070=0{,}407$. C’est la valeur de chaque chiffre qui doit changer.',r'''
1. $4{,}07$ ; $40{,}7$ ; $407$. Le $4$ est aux unités, dizaines, centaines.
2. $6{,}3$ ; $0{,}63$ ; $0{,}063$ ; $0{,}052$.
3. $304$.
''')
ex(4018,'Entraînement - Calculer en dixièmes et millièmes','medium',r'''
Calculer mentalement, en expliquant les rangs utilisés.

1. $2{,}7+3{,}7$, puis $8{,}6+7{,}8$.
2. $4{,}452+0{,}03$, puis $0{,}457-0{,}003$.
3. $0{,}457+0{,}007$. Quel échange faut-il faire ?
4. $13{,}625+2$, puis $13{,}625-3$.
''',[
q(1,'Additionner des dixièmes','On compte toutes les quantités dans la même petite unité.', [('Première somme',r'$27+37=64$ dixièmes, soit $6{,}4$.'),('Deuxième somme',r'$86+78=164$ dixièmes, soit $16{,}4$. On peut aussi réunir $8+7=15$ unités et $6+8=14$ dixièmes. Ces quatorze dixièmes font une unité et quatre dixièmes : on obtient $16{,}4$.')],r'$2{,}7+3{,}7=6{,}4$ ; $8{,}6+7{,}8=16{,}4$.'),
q(2,'Agir sans échange','On ne modifie que les rangs concernés lorsque les chiffres le permettent.', [('Ajouter des centièmes',r'On ajoute trois centièmes aux cinq centièmes de $4{,}452$ : on obtient huit centièmes. Les autres rangs restent inchangés : $4{,}482$.'),('Retirer des millièmes',r'Sept millièmes moins trois millièmes font quatre millièmes : $0{,}457-0{,}003=0{,}454$.')],r'$4{,}482$ ; $0{,}454$.'),
q(3,'Échanger des millièmes','Dix millièmes forment un centième.', [('Faire l’échange',r'$7+7=14$ millièmes. On garde quatre millièmes et on ajoute un centième aux cinq déjà présents. On obtient six centièmes et quatre millièmes, avec quatre dixièmes.')],r'$0{,}457+0{,}007=0{,}464$.'),
q(4,'Ajouter ou retirer des unités','Les parties décimales ne changent pas quand on ajoute ou retire ici un nombre entier.', [('Les deux calculs',r'$13+2=15$ et $13-3=10$. On garde dans les deux cas les $625$ millièmes.')],r'$15{,}625$ ; $10{,}625$.')],r'Pour ajouter $0{,}03$, on agit sur les centièmes, pas sur les dixièmes. On regarde le rang, et non seulement le chiffre écrit.',r'''
1. $6{,}4$ ; $16{,}4$.
2. $4{,}482$ ; $0{,}454$.
3. $0{,}464$ ; dix millièmes échangés contre un centième.
4. $15{,}625$ ; $10{,}625$.
''')
ex(4022,'Entraînement - Doubles et moitiés successives','medium',r'''
1. Calculer le double de $6{,}35$ et la moitié de $13{,}6$, en utilisant des centièmes ou des dixièmes.
2. Donner en écriture à virgule les moitiés des nombres $1$, $3$, $5$, $7$, $9$, $11$, $13$ et $15$. Vérifier celle de $13$ avec son double.
3. Calculer $140\div4$ et $260\div8$ par moitiés successives. Écrire chaque moitié intermédiaire.
''',[
q(1,'Choisir une petite unité','On transforme le nombre en un nombre entier de dixièmes ou de centièmes.', [('Le double',r'$635$ centièmes doublés donnent $1\,270$ centièmes, car $635\times2=1\,270$. Cela représente $12{,}70$.'),('La moitié',r'$13{,}6$ représente $136$ dixièmes. La moitié de $136$ est $68$, donc la moitié de $13{,}6$ est $6{,}8$.')],r'Double : $12{,}7$ ; moitié : $6{,}8$.'),
q(2,'Les huit moitiés d’impairs','On partage le nombre pair précédent puis on ajoute un demi, soit zéro virgule cinq.', [('Les valeurs à connaître',r'''
| Nombre | Moitié |
|---|---|
| $1$ | $0{,}5$ |
| $3$ | $1{,}5$ |
| $5$ | $2{,}5$ |
| $7$ | $3{,}5$ |
| $9$ | $4{,}5$ |
| $11$ | $5{,}5$ |
| $13$ | $6{,}5$ |
| $15$ | $7{,}5$ |
'''),('Vérifier pour treize',r'$6{,}5+6{,}5=13$.')],r'Les moitiés sont celles du tableau ; pour $13$, c’est $6{,}5$.'),
q(3,'Prendre deux ou trois fois la moitié','Quatre vaut deux fois deux ; huit vaut deux fois deux fois deux.', [('Diviser par quatre',r'$140\div2=70$, puis $70\div2=35$.'),('Diviser par huit',r'$260\div2=130$, puis $130\div2=65$, puis $65\div2=32{,}5$.')],r'$140\div4=35$ ; $260\div8=32{,}5$.')],r'On ne prend pas deux fois la même moitié de départ : pour diviser par quatre, la deuxième moitié porte sur le résultat de la première.',r'''
1. $12{,}7$ ; $6{,}8$.
2. $0{,}5$ ; $1{,}5$ ; $2{,}5$ ; $3{,}5$ ; $4{,}5$ ; $5{,}5$ ; $6{,}5$ ; $7{,}5$.
3. $140\to70\to35$ ; $260\to130\to65\to32{,}5$.
''')
ex(4026,'Problème - Des bobines et des attaches pour l’atelier','medium',r'''
Pour décorer une salle, il faut au moins $33$ m de fil et exactement $50$ attaches. L'école possède cinq bobines de $6{,}8$ m de fil chacune. Une attache coûte $1{,}24$ €. L'école dispose de $60$ € pour acheter les attaches.

[IMAGE_1]

1. Calculer la longueur totale de fil en multipliant par $10$, puis en prenant la moitié.
2. Calculer le prix des $50$ attaches en multipliant par $100$, puis en prenant la moitié.
3. Le matériel et le budget suffisent-ils pour réaliser la décoration ? Donner l'excédent ou le manque pour chacun.
''',[
q(1,'Cinq bobines','Cinq fois une quantité, c’est la moitié de dix fois cette quantité.', [('Dix fois, puis moitié',r'$6{,}8\times10=68$ m ; la moitié de $68$ m vaut $34$ m.')],r'Les cinq bobines fournissent $34$ m de fil.'),
q(2,'Cinquante attaches','Cinquante fois le prix, c’est la moitié de cent fois le prix.', [('Cent fois, puis moitié',r'$1{,}24\times100=124$ € ; la moitié de $124$ € vaut $62$ €.')],r'Les cinquante attaches coûtent $62$ €.'),
q(3,'Décider avec deux contraintes','On vérifie séparément la quantité de fil et l’argent disponible.', [('Le fil',r'$34>33$ ; le fil suffit, avec $34-33=1$ m de plus que le besoin.'),('Le budget',r'$62>60$ ; le budget ne suffit pas. Il manque $62-60=2$ €.'),('Le bilan des contraintes',r'[IMAGE_2]')],r'Fil suffisant : $1$ m d’excédent. Budget insuffisant : $2$ € manquants.')],r'Une quantité de fil suffisante ne garantit pas que tout le projet est possible : le budget des attaches est une autre contrainte à vérifier.',r'''
1. $34$ m.
2. $62$ €.
3. Fil : $1$ m en plus ; budget : $2$ € manquants.
''')
ex(4025,'Problème - Le stock de graines','medium',r'''
Un jardin partagé possède $3{,}75$ kg de graines et en reçoit $2{,}6$ kg. Il utilise ensuite $1{,}85$ kg pour un semis. Le prochain semis demandera $4{,}8$ kg.

[IMAGE_1]

1. Calculer la masse disponible après la livraison, avant le premier semis.
2. Quelle masse reste-t-il après le premier semis ?
3. Ce reste suffit-il pour le prochain semis ? Si nécessaire, calculer la masse à ajouter. Vérifier avec une addition.
''',[
q(1,'Après la livraison','On réunit deux masses exprimées en kilogrammes.', [('Additionner les rangs',r'On écrit $2{,}6=2{,}60$. $3{,}75+2{,}60=6{,}35$ kg.')],r'Le jardin dispose de $6{,}35$ kg avant le semis.'),
q(2,'Après le premier semis','On retire la masse réellement utilisée.', [('Soustraire',r'$6{,}35-1{,}85=4{,}50$ kg. Aux dixièmes, on échange une unité pour pouvoir retirer huit dixièmes aux trois dixièmes.')],r'Il reste $4{,}5$ kg.'),
q(3,'Préparer le prochain semis','On compare le stock restant au besoin, puis on calcule le complément.', [('Comparer et compléter',r'$4{,}5<4{,}8$ : le stock ne suffit pas. $4{,}8-4{,}5=0{,}3$ kg à ajouter.'),('Contrôler',r'$4{,}5+0{,}3=4{,}8$ kg.'),('Les stocks et le besoin',r'[IMAGE_2]')],r'Il manque $0{,}3$ kg de graines.')],r'Le prochain besoin se compare au stock restant, et non aux $6{,}35$ kg disponibles avant le premier semis.',r'''
1. $6{,}35$ kg.
2. $4{,}5$ kg.
3. Non ; ajouter $0{,}3$ kg.
''')
ex(4029,'Problème - Six morceaux et leurs chutes','medium',r'''
On partage un rouleau de tissu de $64{,}8$ m en six morceaux de même longueur. Pour préparer les six morceaux, on retire ensuite une chute de $1{,}25$ m à chacun.

[IMAGE_1]

1. Poser le calcul de la longueur d'un morceau avant de retirer les chutes. Vérifier par une multiplication.
2. Quelle longueur utile reste-t-il sur chaque morceau ?
3. Calculer la longueur totale de tissu utile et la longueur totale des chutes. Vérifier que leur réunion redonne le rouleau initial.
''',[
q(1,'Partager le rouleau','On partage la longueur totale en six longueurs égales.', [('Calculer',r'$64$ unités partagées en $6$ donnent $10$ unités, reste $4$ unités. Avec les huit dixièmes, cela fait $48$ dixièmes, partagés en $6$ : $8$ dixièmes.'),('La division posée',r'[IMAGE_2]'),('Vérifier',r'$10{,}8\times6=64{,}8$ m.')],r'Chaque morceau mesure d’abord $10{,}8$ m.'),
q(2,'Retirer une chute','On retire la chute à chacun des morceaux.', [('Calculer une longueur utile',r'$10{,}80-1{,}25=9{,}55$ m.')],r'Chaque morceau fournit $9{,}55$ m de tissu utile.'),
q(3,'Contrôler l’ensemble du rouleau','On répète six fois la longueur utile et six fois celle d’une chute.', [('Les deux totaux',r'$9{,}55\times6=57{,}30$ m utiles. $1{,}25\times6=7{,}50$ m de chutes.'),('Réunir',r'$57{,}30+7{,}50=64{,}80$ m : on retrouve tout le rouleau.')],r'$57{,}3$ m utiles et $7{,}5$ m de chutes ; total $64{,}8$ m.')],r'La chute de $1{,}25$ m est retirée six fois, une fois par morceau. Retirer seulement une chute au rouleau ne représenterait pas le travail décrit.',r'''
1. $10{,}8$ m.
2. $9{,}55$ m.
3. $57{,}3$ m utiles ; $7{,}5$ m de chutes ; $64{,}8$ m au total.
''')
ex(4031,'Synthèse - Préparer des achats et vérifier la monnaie','medium',r'''
Pour une sortie, une association achète six gourdes à $3{,}45$ € chacune et quatre kits de jeu à $8{,}75$ € chacun. Elle paie avec $60$ €.

[IMAGE_1]

1. Estimer la dépense totale en utilisant $3{,}50$ € par gourde et $9$ € par kit.
2. Calculer exactement le prix des six gourdes, puis celui des quatre kits.
3. Quel est le prix total exact ? Comparer à l'estimation.
4. Combien doit-on rendre à l'association ? Vérifier avec le prix total et la monnaie rendue.
''',[
q(1,'Estimer les achats','On utilise les prix proches proposés pour prévoir l’ordre de grandeur.', [('Les deux groupes approchés',r'$3{,}50\times6=21$ € ; $9\times4=36$ €.'),('Le total approché',r'$21+36=57$ €.')],r'On prévoit une dépense voisine de $57$ €.'),
q(2,'Calculer les prix exacts','Chaque prix est répété un nombre entier de fois.', [('Les gourdes',r'$345$ centimes multipliés par $6$ donnent $2\,070$ centimes, soit $20{,}70$ €.'),('Les kits',r'$875$ centimes multipliés par $4$ donnent $3\,500$ centimes, soit $35$ €.')],r'Gourdes : $20{,}70$ € ; kits : $35$ €.'),
q(3,'Réunir les achats','On additionne les deux dépenses, qui sont dans la même unité.', [('Le total exact',r'$20{,}70+35{,}00=55{,}70$ €. Le résultat est proche des $57$ € prévus.')],r'Le prix total est $55{,}70$ €.'),
q(4,'La monnaie rendue','On cherche le complément du prix jusqu’à la somme donnée.', [('Calculer le complément',r'$60{,}00-55{,}70=4{,}30$ €.'),('Contrôler',r'$55{,}70+4{,}30=60{,}00$ €.'),('Le paiement complété',r'[IMAGE_2]')],r'L’association doit recevoir $4{,}30$ € de monnaie.')],r'On ne multiplie pas les deux prix entre eux. On répète le prix de chaque objet, puis on additionne les deux groupes d’achats.',r'''
1. Environ $57$ €.
2. $20{,}70$ € ; $35$ €.
3. $55{,}70$ €.
4. $4{,}30$ €.
''')
write('exercices.txt','\n\n'.join(EX))
keep={4011,4012,4023,4020,4018,4022,4026,4025,4029,4031}
why={4013:'rangs consolidés dans4020',4015:'doubles et moitiés approfondis dans4022',4016:'erreurs et partages repris dans4023',4014:'divisions par10,100,1000 regroupées avec les multiplications dans4020',4017:'achats à étapes conservés en synthèse4031',4019:'produit décimal par entier expliqué dans4012 et appliqué dans4026',4021:'procédures de rang regroupées dans4020',4024:'doublon des achats, synthèse4031 conservée',4027:'procédures de rang déjà couvertes, problèmes diversifiés',4028:'procédures par100 reprises dans4020 et4026',4030:'partages et contrôle du tout traités dans4023 et4029'}
m=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'))
write('exercices_retires.txt','\n'.join(f"{e['id']} # {e['titre']} — {why[e['id']]}." for e in m['exercices'] if e['id'] not in keep))
print('Cours, fiche et dix exercices rédigés.')
