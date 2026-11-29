# -*- coding: utf-8 -*-
from pathlib import Path
import re
D=Path(__file__).resolve().parent
def save(name,t):
 t=re.sub(r'(?<=\d) (?=\d{3}(?:\D|$))','\u00a0',t.strip()+'\n');(D/name).write_text(t,encoding='utf8')
save('cours_315.txt',r'''
Titre: Multiplier des entiers

<!-- optitab:1 -->
::: objectifs
- Comprendre les groupes égaux et utiliser les tables de multiplication.
- Calculer mentalement par changement de rang, doubles ou décomposition.
- Poser une multiplication, y compris avec un zéro dans le multiplicateur.
- Résoudre des problèmes, contrôler les produits et reconnaître des multiples.
:::

## I. Des groupes de même taille

Quatre boîtes contiennent chacune 32 craies. On peut additionner $32+32+32+32=128$, ou calculer $4\times32=128$. La multiplication compte ici **quatre groupes de trente-deux**.

[IMAGE_1]

::: definition Produit et facteurs
Les nombres multipliés sont les **facteurs** ; le résultat est le **produit**. On peut changer l'ordre des facteurs sans changer le produit : $4\times32=32\times4$. Cela ne raconte pas forcément les mêmes groupes, mais le total reste le même.
:::

::: retenir Les tables servent de points d'appui
Connaître les tables permet de calculer et de compléter un facteur manquant : $7\times6=42$, donc le facteur manquant dans $7\times\ldots=42$ est 6. Multiplier par 1 conserve le nombre ; multiplier par 0 donne 0. Par exemple, $15\times1=15$ et $15\times0=0$.
:::

## II. Calculer de tête en comprenant les nombres

::: methode Multiplier par 10, 100 ou 1 000
Chaque chiffre prend une valeur dix, cent ou mille fois plus grande. Il passe d'un, deux ou trois rangs vers la gauche. Des zéros occupent les rangs devenus vides à droite dans l'écriture d'un entier. Par exemple, $34\times100=3\,400$ : 3 dizaines deviennent 3 milliers ; 4 unités deviennent 4 centaines.
:::

[IMAGE_2]

::: exemple Dizaines et centaines entières
$7\times60=7\times6\times10=420$. De même, $8\times400=32\times100=3\,200$. Dans $20\times50$, on compte $2\times5=10$ centaines : le produit vaut **1 000**. Le sens des rangs évite de compter les zéros au hasard.
:::

::: methode Utiliser les doubles et les moitiés
Multiplier par 4, c'est doubler deux fois. Multiplier par 8, c'est doubler trois fois. Le double de 26 est 52, celui de 52 est 104, celui de 104 est 208 : $26\times8=208$.

Pour multiplier par 5, multiplier par 10 puis prendre la moitié. Ainsi, $86\times10=860$, puis $860\div2=430$ : $86\times5=430$. Les doubles usuels se mémorisent : par exemple 25 donne 50, 75 donne 150 et 250 donne 500.
:::

[IMAGE_3]

::: methode Décomposer un facteur
14 groupes de 32, ce sont 10 groupes et encore 4 groupes de 32 :

$$
\begin{aligned}
32\times14&=32\times(10+4)\\
&=320+128\\
&=448
\end{aligned}
$$

On multiplie **chaque partie** puis on réunit les produits. Les parenthèses indiquent ce qui est regroupé ; on peut aussi calculer leur contenu en premier.
:::

## III. Poser avec un multiplicateur à un chiffre

::: methode Garder la valeur des retenues
Aligner les unités. Commencer par les unités du premier facteur, multiplier par le chiffre du second facteur et ajouter la retenue précédente. Noter le chiffre du rang et reporter les dizaines obtenues au rang suivant.
:::

[IMAGE_4]

::: exemple Une retenue n'est pas multipliée une seconde fois
Pour $376\times4$ : $6\times4=24$, écrire 4 et retenir 2 dizaines. Puis $7\times4+2=30$, écrire 0 et retenir 3 centaines. Enfin $3\times4+3=15$, écrire les 15 centaines restantes. Le résultat est **1 504**. Une estimation, $400\times4=1\,600$, donne un ordre de grandeur cohérent.
:::

## IV. Poser avec plusieurs chiffres

::: methode Des produits partiels
Pour $326\times24$, calculer d'abord $326\times4=1\,304$, puis $326\times20=6\,520$. La deuxième ligne représente **vingt groupes**, pas deux groupes. Enfin $1\,304+6\,520=7\,824$.
:::

[IMAGE_5]

::: exemple Un zéro au milieu
Pour $512\times203$, séparer 203 en 200, 0 dizaine et 3 unités. Les produits partiels sont $512\times3=1\,536$, $512\times0=0$, et $512\times200=102\,400$. Leur somme vaut **103 936**. La ligne des centaines garde ses deux zéros de position, même si la ligne des dizaines est nulle.
:::

[IMAGE_6]

::: attention
Un chiffre 2 dans les centaines signifie 200, pas 2. Écrire la valeur de chaque ligne, puis vérifier l'alignement avant d'additionner. Les retenues de chaque produit partiel sont calculées séparément.
:::

## V. Modéliser une situation

::: exemple Comparer « fois autant » et « de plus »
Un rayon contient 124 livres. Un autre en contient quatre fois autant : $4\times124=496$ livres. Ce n'est pas $124+4=128$. « Quatre fois autant » décrit quatre groupes identiques ; « quatre de plus » décrit un ajout de quatre.
:::

[IMAGE_7]

::: exemple Compter des choix sans oubli
Avec 2 tee-shirts et 3 pantalons, chaque tee-shirt s'associe à chacun des 3 pantalons. Un tableau comporte $2\times3=6$ tenues possibles. Compter par lignes ou par colonnes donne le même résultat.
:::

[IMAGE_8]

::: methode Plusieurs étapes
Chercher d'abord les groupes égaux et calculer chaque quantité. Ensuite, réunir ou comparer selon la question. Une multiplication ne remplace une addition que si les groupes sont de même taille.
:::

## VI. Reconnaître des multiples et contrôler

::: definition Multiple et diviseur
Un multiple d'un entier s'obtient en multipliant cet entier par un entier. Par exemple, $8\times7=56$ : 56 est un multiple de 7 et 7 est un diviseur de 56. Les partages et la recherche d'autres diviseurs seront repris au chapitre suivant.
:::

::: retenir Trois critères utiles
Un entier est multiple de 2 si son chiffre des unités est 0, 2, 4, 6 ou 8 ; multiple de 5 si ce chiffre est 0 ou 5 ; multiple de 10 si ce chiffre est 0. Ainsi 130 est multiple des trois nombres, 145 est multiple de 5 seulement parmi eux.
:::

::: conseil Vérifier avant de conclure
Estimer avec des nombres proches, puis contrôler par une décomposition ou une autre méthode. $326\times24$ est proche de $300\times25=7\,500$ ; on écrit $326\times24\approx7\,500$. L'estimation ne prouve pas tous les chiffres. Terminer le problème par une phrase avec l'unité.
:::
''')
save('fiche_253.txt',r'''
Titre: Multiplier des entiers

<!-- optitab:1 -->
::: retenir Sens et vocabulaire
Un produit compte des groupes égaux. Les nombres multipliés sont les facteurs. Changer leur ordre conserve le produit. Multiplier par 1 conserve le nombre ; par 0 donne 0.
:::

::: methode De tête
Par 10, 100, 1 000 : chaque chiffre gagne un, deux ou trois rangs. Par 4 : doubler deux fois ; par 8 : doubler trois fois. Par 5 : multiplier par 10 puis prendre la moitié. Décomposer un facteur, multiplier chaque partie, puis additionner.
:::

::: methode En colonnes
À un chiffre : multiplier depuis les unités et ajouter les retenues. À plusieurs chiffres : un produit partiel par rang, puis une addition. Un chiffre des dizaines représente des dizaines de groupes ; un chiffre des centaines, des centaines de groupes. Garder les zéros de position.
:::

::: attention Donner du sens
« Trois fois autant » signifie trois groupes de la quantité de départ ; « trois de plus » signifie ajouter trois. Dans un tableau de choix, associer chaque choix d'une catégorie à chacun de l'autre.
:::

::: retenir Multiples et contrôle
Multiples de 2 : unités 0, 2, 4, 6, 8 ; de 5 : unités 0 ou 5 ; de 10 : unités 0. Estimer, vérifier autrement et répondre avec l'unité. Une estimation plausible ne remplace pas le calcul exact.
:::
''')
EX=[]
def ex(i,typ,title,intro,qs,ans,sol,error,diff):
 t=f'=== {typ} - {title}\nId: {i}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{intro.strip()}\n\n'
 t+='\n'.join(f'{k}. {q}' for k,q in enumerate(qs,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for k,(h,m,steps,res) in enumerate(ans,1):
  t+=f'\n## Question {k} : {h}\n\n::: methode\n{m}\n:::\n'
  for sh,b in steps:t+=f'\n::: etape {sh}\n{b}\n:::\n'
  t+=f'\n::: resultat\n{res}\n:::\n'
 t+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{k}. {v}' for k,v in enumerate(sol,1))+'\n';EX.append(t)
ex(4318,'Découverte','Compter des groupes égaux','''Six sachets contiennent chacun 24 perles.

[IMAGE_1]''',[
"Écrire le total sous forme d'une addition répétée puis d'un produit, et calculer.",
r"Utiliser les tables pour calculer $8\times7$, $9\times4$ et compléter $\ldots\times8=56$.",
r"Expliquer pourquoi $6\times24$ et $24\times6$ donnent le même nombre de perles, même si les groupes décrits diffèrent."
],[
('Compter les sachets','Il y a six termes identiques, pas un ajout de six perles.',[('Réunir',r'$24+24+24+24+24+24=144$. Donc $6\times24=144$.'+'\n\n[IMAGE_2]')],'Il y a 144 perles.'),
('Retrouver les faits des tables','Une égalité à trou demande le facteur qui convient.',[('Calculer',r'$8\times7=56$ et $9\times4=36$. Puis $7\times8=56$ : le facteur manquant est 7.')],'56 ; 36 ; facteur 7.'),
('Changer l’ordre des facteurs','L’ordre des facteurs ne change pas le produit.',[('Interpréter','Six groupes de 24 et vingt-quatre groupes de 6 ont le même total : 144. Le nombre de sachets ne décrit plus la même organisation, mais la quantité de perles est conservée.')],'Les deux produits valent 144.')
],["144 perles ; six termes 24 ou 6 × 24.","56 ; 36 ; 7.","Même produit, organisations différentes."],"24 + 6 ne compte pas six sachets de 24 : il ne donne qu’un sachet et six perles.",'easy')
ex(4319,'Découverte','Faire changer les chiffres de rang','''On travaille uniquement avec des entiers. Le tableau de numération aide à comprendre la multiplication par 10.

[IMAGE_1]''',[
r"Calculer $13\times10$, $204\times100$ et $7\times1\,000$.",
r"Dans $58\times10$, quelle est la nouvelle valeur du chiffre 5 ? Expliquer sans dire seulement « j'ajoute un zéro ».",
r"Calculer $8\times40$, $6\times700$ et $30\times60$ en nommant les dizaines ou centaines comptées."
],[
('Changer les valeurs de position','Chaque chiffre gagne un, deux ou trois rangs.',[('Trois produits',r'$13\times10=130$, $204\times100=20\,400$ et $7\times1\,000=7\,000$.'+'\n\n[IMAGE_2]')],'130 ; 20 400 ; 7 000.'),
('Suivre un chiffre','Les cinq dizaines de 58 deviennent cinq centaines.',[('Valeur',r'$58\times10=580$. Le chiffre 5 représente maintenant 500 au lieu de 50.')],'Le chiffre 5 vaut 500, soit cinq centaines.'),
('Compter des unités plus grandes','Multiplier les quantités de dizaines ou de centaines, puis restituer leur valeur.',[('Dizaines',r'$8\times4=32$ dizaines : $8\times40=320$.'),('Centaines',r'$6\times7=42$ centaines : $6\times700=4\,200$. Dans $30\times60$, il y a $3\times6=18$ centaines, soit 1 800.')],'320 ; 4 200 ; 1 800.')
],["130 ; 20 400 ; 7 000.","500, cinq centaines.","320 ; 4 200 ; 1 800."],"Multiplier par 10 ne signifie pas ajouter dix : c'est la valeur de chaque chiffre qui est multipliée par dix.",'easy')
ex(4321,'Découverte','Utiliser les doubles et une moitié','''Calculer mentalement en écrivant les résultats intermédiaires. Les trois flèches représentent trois doubles successifs.

[IMAGE_1]''',[
r"Calculer $45\times4$ par deux doubles, puis $23\times8$ par trois doubles.",
r"Calculer $136\times5$ et $78\times5$ en multipliant par 10 puis en prenant la moitié.",
"Donner les doubles de 17, 35, 75, 150 et 600. Expliquer en quoi ces faits aident pour les deux premières questions."
],[
('Doubler le bon nombre de fois','Deux doubles multiplient par quatre ; trois doubles par huit.',[('Par quatre',r'$45\times2=90$, puis $90\times2=180$.'),('Par huit',r'$23\times2=46$, puis $46\times2=92$, puis $92\times2=184$.'+'\n\n[IMAGE_2]')],'180 et 184.'),
('Prendre la moitié de dix groupes','La moitié de dix groupes égaux donne cinq groupes.',[('Deux calculs',r'$136\times10=1\,360$, puis $1\,360\div2=680$. $78\times10=780$, puis $780\div2=390$.')],'680 et 390.'),
('Mémoriser des doubles usuels','Doubler, c’est ajouter le nombre à lui-même.',[('Cinq faits',r'$17+17=34$ ; $35+35=70$ ; $75+75=150$ ; $150+150=300$ ; $600+600=1\,200$.'),('Utilité','Ces faits évitent de recompter et aident à enchaîner des doubles ou à reconnaître une moitié.')],'34 ; 70 ; 150 ; 300 ; 1 200.')
],["180 ; 184.","680 ; 390.","34 ; 70 ; 150 ; 300 ; 1 200."],"Multiplier par 8 demande trois doubles, pas huit doubles. Conserver les intermédiaires aide la mémoire.",'easy')
ex(4320,'Entraînement','Comprendre chaque retenue','''On cherche le produit de 548 par 6. Les colonnes sont alignées par les unités ; M, C, D, U désignent milliers, centaines, dizaines, unités.

[IMAGE_1]''',[
"Estimer le produit en remplaçant 548 par 550.",
r"Poser et calculer $548\times6$, en expliquant les retenues.",
"Vérifier le produit en calculant séparément six fois 500, six fois 40 et six fois 8."
],[
('Prévoir l’ordre de grandeur','Un nombre proche permet un premier contrôle.',[('Estimer',r'$550\times6=3\,300$, donc $548\times6\approx3\,300$.')],'Le produit doit être proche de 3 300.'),
('Multiplier depuis les unités','Ajouter la retenue après la multiplication du chiffre courant.',[('Unités',r'$8\times6=48$ : écrire 8 et retenir 4 dizaines.'),('Dizaines',r'$4\times6+4=28$ : écrire 8 et retenir 2 centaines.'),('Centaines',r'$5\times6+2=32$ : écrire 32 devant les deux chiffres déjà trouvés.'+'\n\n[IMAGE_2]')],'Le produit est 3 288.'),
('Recomposer les parties','Six groupes de 548 contiennent six groupes de chacune de ses parties.',[('Calculs',r'$500\times6=3\,000$, $40\times6=240$, $8\times6=48$.'),('Réunir',r'$3\,000+240+48=3\,288$.')],'La vérification retrouve 3 288.')
],["Environ 3 300.","3 288.","3 000 + 240 + 48 = 3 288."],"La retenue précédente s'ajoute au produit du rang courant ; elle n'est pas multipliée une seconde fois.",'medium')
ex(4322,'Entraînement','Garder la valeur de chaque ligne','''Calculer les deux produits en séparant les rangs du multiplicateur. Une ligne correspondant à zéro dizaine peut être écrite pour expliquer son rôle.

[IMAGE_1]

[IMAGE_2]''',[
r"Poser et calculer $427\times36$. Donner la valeur de chaque produit partiel.",
r"Poser et calculer $684\times207$. Expliquer le zéro du milieu et la valeur du chiffre 2.",
r"Lina écrit que $684\times207$ vaut $684\times7+684\times2$. Expliquer son erreur et montrer qu'une estimation permet ici de la repérer."
],[
('Séparer unités et dizaines','36 correspond à 6 unités et 3 dizaines.',[('Par six',r'$7\times6=42$ : unité 2, retenue 4. $2\times6+4=16$ : dizaine 6, retenue 1. $4\times6+1=25$. Donc $427\times6=2\,562$.'),('Par trente',r'$427\times3=1\,281$, donc $427\times30=12\,810$. $2\,562+12\,810=15\,372$.'+'\n\n[IMAGE_3]')],'Les lignes valent 2 562 et 12 810 ; le produit vaut 15 372.'),
('Séparer trois rangs','207 contient 7 unités, 0 dizaine et 2 centaines.',[('Par sept',r'$4\times7=28$, puis $8\times7+2=58$, puis $6\times7+5=47$. Donc $684\times7=4\,788$.'),('Par zéro et par deux cents',r'$684\times0=0$. $684\times2=1\,368$, donc $684\times200=136\,800$. $4\,788+136\,800=141\,588$.'+'\n\n[IMAGE_4]')],'Les lignes valent 4 788, 0 et 136 800 ; le produit vaut 141 588.'),
('Vérifier le rang et la taille','Le chiffre 2 désigne deux centaines ; il faut multiplier par 200.',[('Erreur',r'Lina calcule seulement $4\,788+1\,368=6\,156$ : elle remplace 207 groupes par 9 groupes.'),('Estimation',r'$700\times200=140\,000$ : 6 156 est bien trop petit. L’estimation est cohérente avec 141 588.')],'Lina a oublié la valeur des centaines : sa seconde ligne doit être 136 800.')
],["15 372 ; lignes 2 562 et 12 810.","141 588 ; lignes 4 788, 0, 136 800.","2 signifie 200 ; le résultat doit être proche de 140 000."],"Décaler une ligne ne consiste pas à laisser un espace au hasard : sa position traduit des dizaines ou des centaines de groupes.",'medium')
ex(4323,'Entraînement','Distribuer et respecter les parenthèses','''Un lot comporte 28 objets. Pour compter 13 lots, on peut les répartir en 10 lots et 3 lots.

[IMAGE_1]''',[
r"Calculer $28\times13$ sans poser, en utilisant le schéma.",
r"Calculer $21\times46$ en séparant 21 en 20 et 1. Expliquer les deux produits partiels.",
r"Calculer $7\times(20-4)$ puis $7\times20-4$. Les deux expressions ont-elles la même valeur ?"
],[
('Partager les groupes','13 lots, ce sont 10 lots puis 3 lots de même taille.',[('Deux parties',r'$28\times10=280$ et $28\times3=84$.'),('Total',r'$280+84=364$.'+'\n\n[IMAGE_2]')],'Le produit est 364.'),
('Décomposer dans l’autre sens','Vingt et un groupes de 46 se séparent en vingt groupes et un groupe.',[('Produits partiels',r'$20\times46=920$, puis $1\times46=46$.'),('Réunir',r'$920+46=966$.')],'Le produit est 966.'),
('Faire d’abord le calcul regroupé','Les parenthèses changent ici le nombre de groupes à multiplier.',[('Première expression',r'$20-4=16$, puis $7\times16=112$.'),('Seconde expression',r'$7\times20=140$, puis $140-4=136$. Dans la première expression, on retire quatre groupes de 7, pas seulement quatre objets.')],'Les valeurs sont 112 et 136 ; elles sont différentes.')
],["364.","966.","112 et 136 ; non."],"Dans une décomposition, multiplier toutes les parties concernées. Les parenthèses doivent être lues avant de calculer.",'medium')
ex(4326,'Problème','Distinguer fois autant et de plus','''Noé possède 146 cartes. Lina en possède **trois fois autant**. Le schéma représente les groupes de même taille.

[IMAGE_1]''',[
"Combien Lina possède-t-elle de cartes ? Justifier l'opération.",
"Combien de cartes possèdent-ils ensemble ? Représenter le nombre total de groupes.",
"De combien Lina dépasse-t-elle Noé ? Que donnerait une collection de seulement trois cartes de plus que celle de Noé ?"
],[
('Compter trois groupes','Trois fois autant signifie trois quantités de 146 cartes.',[('Multiplier',r'$146\times3=438$.'+'\n\n[IMAGE_2]')],'Lina possède 438 cartes.'),
('Réunir les collections','Noé possède un groupe et Lina trois groupes : cela fait quatre groupes.',[('Total',r'$146+438=584$. On retrouve $146\times4=584$.')],'Ils possèdent ensemble 584 cartes.'),
('Calculer deux écarts différents','« De plus » concerne une différence, pas un nombre de groupes.',[('Écart réel',r'$438-146=292$.'),('Trois de plus',r'$146+3=149$. Cela ne donne pas les 438 cartes de Lina.')],'Lina a 292 cartes de plus ; seulement trois de plus donnerait 149 cartes.')
],["438 cartes.","584 cartes, quatre groupes de 146.","292 de plus ; trois de plus donnerait 149."],"Ne pas remplacer « trois fois autant » par « trois de plus » : les deux expressions décrivent des situations différentes.",'hard')
ex(4329,'Problème','Organiser tous les choix','''Une formule propose une boisson parmi eau, jus, lait, thé et un sandwich parmi fromage, œuf, poulet. Le tableau aide à lister tous les couples. Chaque boisson peut être associée à chaque sandwich.

[IMAGE_1]''',[
"Lister les formules boisson-sandwich sans oubli ni doublon, puis donner leur nombre.",
"Chaque formule peut être complétée par une pomme ou une poire. Combien de formules complètes cela donne-t-il ?",
"Tom propose d'additionner quatre boissons et trois sandwiches pour trouver le nombre de formules. Pourquoi cela ne compte-t-il pas les couples ?"
],[
('Organiser par boisson','Pour chaque boisson, reprendre les trois sandwiches.',[('Liste','Eau-fromage, eau-œuf, eau-poulet ; jus-fromage, jus-œuf, jus-poulet ; lait-fromage, lait-œuf, lait-poulet ; thé-fromage, thé-œuf, thé-poulet.'),('Compter',r'Quatre lignes de trois couples donnent $4\times3=12$ formules.'+'\n\n[IMAGE_2]')],'Il y a 12 formules boisson-sandwich.'),
('Compléter chaque couple','Chacune des douze formules reçoit deux choix de fruit.',[('Doubler',r'$12\times2=24$.')],'Il y a 24 formules complètes.'),
('Compter des associations','Une formule contient une boisson ET un sandwich.',[('Expliquer','Additionner 4 et 3 compte les choix séparés, pas leurs associations. Une boisson seule ne constitue pas une formule, et chaque boisson accompagne trois sandwiches.')],'Il faut multiplier les nombres de choix : 4 × 3, pas les additionner.')
],["12 couples, quatre lignes de trois.","24 formules.","Une formule est un couple ; multiplier 4 par 3."],"Lister chaque couple une seule fois. Ajouter une catégorie multiplie les possibilités de chaque couple déjà trouvé.",'hard')
ex(4327,'Problème','Réunir deux commandes','''Un atelier reçoit 18 boîtes de 125 feutres et 24 boîtes de 36 crayons. Les boîtes sont complètes. Il souhaite réunir au moins 3 000 objets d'écriture au total.

[IMAGE_1]''',[
"Calculer séparément le nombre de feutres et le nombre de crayons.",
"Combien d'objets d'écriture l'atelier reçoit-il en tout ?",
"L'objectif est-il atteint ? Calculer le nombre d'objets en plus ou en moins par rapport à 3 000."
],[
('Calculer deux tailles de groupes','Les boîtes de feutres et les boîtes de crayons n’ont pas le même contenu.',[('Feutres',r'$125\times10=1\,250$ et $125\times8=1\,000$ ; $1\,250+1\,000=2\,250$.'),('Crayons',r'$36\times20=720$ et $36\times4=144$ ; $720+144=864$.'+'\n\n[IMAGE_2]')],'2 250 feutres et 864 crayons.'),
('Réunir les deux catégories','Les deux nombres comptent maintenant des objets, pas des boîtes.',[('Additionner',r'$2\,250+864=3\,114$.')],'L’atelier reçoit 3 114 objets d’écriture.'),
('Comparer à l’objectif','Le total est supérieur à 3 000 ; chercher l’excédent.',[('Écart',r'$3\,114-3\,000=114$.')],'Oui, avec 114 objets de plus que l’objectif.')
],["2 250 feutres ; 864 crayons.","3 114 objets.","Oui ; 114 de plus."],"On ne peut pas multiplier le total des boîtes par un contenu unique : les deux types de boîtes ont des tailles différentes.",'hard')
ex(4331,'Synthèse','Conserver un produit et reconnaître des multiples','''On compare des produits, puis on classe des entiers grâce à leur chiffre des unités.

[IMAGE_1]''',[
r"Maya dit que $24\times35$ et $12\times70$ sont égaux. Expliquer sa transformation et vérifier les deux produits.",
r"Peut-on aussi remplacer $24\times35$ par $48\times70$ sans changer le produit ? Justifier et calculer.",
"Parmi 840, 675 et 1 008, quels nombres sont multiples de 2 ? de 5 ? de 10 ? Justifier avec les unités."
],[
('Compenser les facteurs','Un facteur est divisé par deux pendant que l’autre double : la quantité totale se conserve.',[('Premier produit',r'$24\times30=720$, $24\times5=120$, puis $720+120=840$.'),('Second produit',r'$12\times7=84$, donc $12\times70=840$.'+'\n\n[IMAGE_2]')],'Maya a raison : les deux produits valent 840.'),
('Doubler deux facteurs','Deux fois plus de groupes ET deux fois plus dans chaque groupe multiplient le total par quatre.',[('Calculer',r'$48\times7=336$, donc $48\times70=3\,360$. $840\times4=3\,360$.')],'Non : le nouveau produit vaut 3 360, quatre fois le produit initial.'),
('Examiner les unités','Les unités de 840, 675 et 1 008 sont respectivement 0, 5 et 8.',[('Trois critères','840 est multiple de 2, 5 et 10. 675 est multiple de 5 mais pas de 2 ni de 10. 1 008 est multiple de 2 mais pas de 5 ni de 10.')],'De 2 : 840 et 1 008 ; de 5 : 840 et 675 ; de 10 : 840.')
],["Oui ; 840 dans les deux cas.","Non ; 3 360, quatre fois plus.","De 2 : 840 et 1 008 ; de 5 : 840 et 675 ; de 10 : 840."],"Conserver un produit exige de compenser les facteurs. Les doubler tous les deux ne conserve pas le résultat.",'hard')
save('exercices.txt','\n===\n\n'.join(EX))
save('exercices_retires.txt','''4317 # Tables — intégrées à 4318 et dans les calculs de tout le chapitre.
4324 # Dizaines entre elles — intégré à 4319 avec explication des rangs.
4325 # Facteur caché — intégré à 4318 ; étude des inconnues dans 316.
4328 # Salle de spectacle — structure répétitive, remplacée par la commande mixte 4327.
4330 # Économie — structure répétitive ; problèmes multiplicatifs variés conservés.
''')
print('314 rédigé : cours, fiche, dix exercices, trente questions.')
