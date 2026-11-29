# -*- coding: utf-8 -*-
"""Numération CM1 : rédaction locale originale, six chiffres au plus."""
from pathlib import Path
import json,re
D=Path(__file__).resolve().parent
def save(n,t):
 t=t.strip()+'\n';t=re.sub(r'(?<=\d) (?=\d{3}(?:\D|$))','\u00a0',t)
 (D/n).write_text(t,encoding='utf8')
save('cours_313.txt',r'''
Titre: Les nombres entiers jusqu’à 999 999

<!-- optitab:1 -->
::: objectifs
- Lire, écrire et représenter les entiers jusqu'à 999 999.
- Compter et construire des collections en faisant des échanges.
- Distinguer un chiffre, sa valeur et un nombre de paquets.
- Comparer, ranger, encadrer et placer des nombres sur une demi-droite graduée.
:::

## I. Des paquets de dix aux six rangs

Une réserve contient 236 048 fiches. Pour les compter, on peut les organiser en paquets : dix unités font une dizaine ; dix dizaines une centaine ; dix centaines un millier. **À chaque rang, dix unités donnent une unité du rang situé à gauche.**

[IMAGE_1]

::: definition Deux classes de trois chiffres
On regroupe les chiffres par trois en partant de la droite. La **classe des mille** et la **classe des unités simples** contiennent chacune trois rangs : centaines, dizaines, unités. Les abréviations CM, DM, UM désignent centaines de mille, dizaines de mille et unités de mille ; c, d, u désignent centaines, dizaines et unités.
:::

::: exemple Lire et écrire
236 048 se lit « deux-cent-trente-six-mille-quarante-huit ». On lit 236, puis « mille », puis 48. Le zéro des centaines garde sa place : 236 048 ne s'écrit pas 23 648. En lettres, **mille est invariable**. On peut relier tous les mots du nombre par des traits d'union.
:::

::: attention Les rangs absents
« Soixante-mille-huit » s'écrit **60 008** : six dizaines de mille, zéro unité de mille, zéro centaine, zéro dizaine et huit unités. Les zéros sont indispensables, même si on ne les prononce pas.
:::

::: conseil Écrire les mots du nombre
On écrit deux-cents et quatre-vingts, mais deux-cent-trois et quatre-vingt-un. Devant « mille », cent et vingt restent sans s : deux-cent-mille, quatre-vingt-mille. Mille reste toujours sans s.
:::

## II. Organiser une collection et échanger

Il peut y avoir plus de dix paquets d'un même rang. Cela ne change pas la valeur totale : on les regroupe pour obtenir une écriture avec un chiffre par rang.

[IMAGE_2]

::: exemple Des paquets à regrouper
2 milliers, 23 centaines, 14 dizaines et 19 unités donnent : 19 unités = 1 dizaine et 9 unités. Les dizaines deviennent $14+1=15$, soit 1 centaine et 5 dizaines. Les centaines deviennent $23+1=24$, soit 2 milliers et 4 centaines. Avec les 2 milliers initiaux, on obtient **4 milliers, 4 centaines, 5 dizaines et 9 unités**, donc **4 459**.
:::

::: methode Construire la quantité demandée
Pour construire 4 459, prendre 4 paquets de mille, 4 de cent, 5 de dix et 9 unités. Une autre organisation est possible : remplacer un millier par dix centaines donne 3 milliers, 14 centaines, 5 dizaines et 9 unités. **On échange, on n'ajoute pas une nouvelle quantité.**
:::

## III. Plusieurs écritures d'un même nombre

::: methode Décomposer puis recomposer
Associer chaque chiffre à la valeur de son rang. Dans 236 048 : 2 centaines de mille, 3 dizaines de mille, 6 milliers, 0 centaine, 4 dizaines et 8 unités.
:::

$$
\begin{aligned}
236\,048&=200\,000+30\,000\\
&\quad+6\,000+40+8
\end{aligned}
$$

On peut aussi faire apparaître la multiplication à chaque rang non nul :

$$
\begin{aligned}
236\,048&=2\times100\,000+3\times10\,000\\
&\quad+6\times1\,000+4\times10+8
\end{aligned}
$$

::: exemple Regrouper autrement
On peut aussi écrire 236 milliers et 48 unités, car $236\times1\,000=236\,000$, puis $236\,000+48=236\,048$. Ces écritures représentent la même quantité.
:::

::: attention Chiffre ou nombre de paquets ?
Dans 7 582, le **chiffre des dizaines est 8**. Mais le **nombre de dizaines complètes est 758**, car toutes les centaines et tous les milliers contiennent aussi des dizaines.
:::

[IMAGE_3]

::: exemple Vérifier les paquets
$758\times10=7\,580$ ; $7\,580+2=7\,582$. Il y a donc 758 dizaines complètes et 2 unités restantes. De même, il y a 75 centaines complètes et 82 unités restantes.
:::

## IV. Comparer et ranger

::: methode De gauche à droite
Sans zéro inutile au début, le nombre qui a le moins de chiffres est le plus petit. À même nombre de chiffres, comparer les chiffres depuis la gauche : **le premier rang différent décide**.
:::

[IMAGE_4]

::: exemple Lire les symboles
$62\,409<62\,490$ se lit « 62 409 est inférieur à 62 490 ». Les chiffres sont identiques jusqu'aux centaines ; aux dizaines, 0 est inférieur à 9. On peut aussi écrire $62\,490>62\,409$, « supérieur à ». Le symbole $=$ signifie « égal à ».
:::

Ranger dans l'ordre **croissant**, c'est aller du plus petit au plus grand ; dans l'ordre **décroissant**, du plus grand au plus petit.

## V. Encadrer et intercaler

::: definition Deux bornes
**Encadrer**, c'est placer le nombre entre une borne inférieure et une borne supérieure. Si l'on demande des milliers consécutifs, les deux bornes sont deux multiples de 1 000 qui se suivent. **Intercaler**, c'est proposer un entier entre deux bornes, en respectant les inégalités demandées.
:::

[IMAGE_5]

::: exemple Adapter la précision
Pour 27 436 : entre les centaines consécutives, $27\,400<27\,436<27\,500$ ; entre les milliers consécutifs, $27\,000<27\,436<28\,000$. Entre 27 400 et 27 500, on peut intercaler 27 450, mais aussi d'autres entiers.
:::

::: attention
Les bornes doivent correspondre au rang demandé. 27 000 et 28 000 conviennent pour les milliers, mais pas pour les centaines consécutives autour de 27 436. Si le nombre coïncide avec une borne, on emploie un signe d'égalité adapté, pas une inégalité stricte fausse.
:::

## VI. Lire une demi-droite graduée

[IMAGE_6]

::: methode Chercher d'abord le pas
Entre 41 000 et 43 000, il y a quatre intervalles égaux. L'écart vaut $43\,000-41\,000=2\,000$ ; chaque intervalle vaut $2\,000\div4=500$. Le point à trois intervalles de 41 000 représente $41\,000+1\,500=42\,500$.
:::

::: retenir
Lire les valeurs marquées, compter les **intervalles** et avancer du même pas. Une graduation peut valoir 1, 10, 100, 1 000, 10 000 ou 100 000. Une portion de droite n'a pas besoin de commencer à zéro ; la flèche indique le sens des nombres croissants.
:::
''')
save('fiche_251.txt',r'''
Titre: Les nombres entiers jusqu’à 999 999

<!-- optitab:1 -->
::: retenir Lire et écrire
Deux classes de trois chiffres : mille et unités simples. Six rangs : CM, DM, UM, c, d, u. Lire la classe des mille puis les unités. Garder les zéros des rangs absents. Grouper les chiffres par trois depuis la droite.
:::

::: methode Échanger et représenter
Dix unités d'un rang valent une unité du rang à gauche. On peut regrouper ou échanger sans changer le total. Pour construire une collection, préparer les paquets de mille, de cent, de dix et les unités nécessaires.
:::

::: attention Chiffre et nombre
Le chiffre d'un rang est un seul chiffre, de 0 à 9. Le nombre de dizaines, centaines ou milliers compte **tous les paquets complets**. Dans 7 582 : chiffre des dizaines 8, mais 758 dizaines complètes et 2 unités restantes.
:::

::: methode Comparer, ranger et encadrer
Comparer d'abord le nombre de chiffres, puis les rangs depuis la gauche. $<$ : inférieur ; $>$ : supérieur ; $=$ : égal. Croissant : petit vers grand ; décroissant : grand vers petit. Pour encadrer, respecter le rang demandé ; pour intercaler, vérifier les deux bornes.
:::

::: retenir Sur une droite graduée
Lire deux valeurs, compter les intervalles égaux, trouver le pas. Avancer du même pas pour lire ou placer. Ne pas supposer qu'un intervalle vaut toujours 1, ni que la portion commence à zéro.
:::
''')
EX=[]
def ex(i,typ,title,intro,questions,answers,sol,error,diff):
 t=f'=== {typ} - {title}\nId: {i}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{intro.strip()}\n\n'
 t+='\n'.join(f'{k}. {q}' for k,q in enumerate(questions,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for k,(h,m,steps,res) in enumerate(answers,1):
  t+=f'\n## Question {k} : {h}\n\n::: methode\n{m}\n:::\n'
  for sh,b in steps:t+=f'\n::: etape {sh}\n{b}\n:::\n'
  t+=f'\n::: resultat\n{res}\n:::\n'
 t+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
 t+='\n'.join(f'{k}. {s}' for k,s in enumerate(sol,1))+'\n';EX.append(t)
ex(4287,'Découverte','Lire et écrire sans perdre les zéros',r'''
Le tableau représente un nombre à six chiffres. CM, DM, UM sont les centaines, dizaines et unités de mille ; c, d, u sont les centaines, dizaines et unités simples.

[IMAGE_1]
''',[
"Écrire le nombre du tableau en chiffres, en séparant les classes, puis en lettres.",
"Écrire en chiffres « soixante-dix-mille-quarante ». Indiquer les chiffres des centaines et des unités.",
"Camille recopie le nombre du tableau sous la forme 40 278. Est-ce la même quantité ? Expliquer le rôle du zéro dans le nombre initial."
],[
("Lire les deux classes","Lire la classe des mille, puis les trois rangs des unités simples.",[("Deux groupes","La classe des mille est 402 ; celle des unités est 708. On écrit 402 708. On lit « quatre-cent-deux-mille-sept-cent-huit ».\n\n[IMAGE_2]")],"402 708 : quatre-cent-deux-mille-sept-cent-huit."),
("Placer les rangs absents","La partie après mille vaut quarante, soit 040 dans la classe des unités.",[("Écrire","Soixante-dix mille donne 70 dans la classe des mille. Quarante donne 040 dans les unités : 70 040. Le chiffre des centaines est 0 et celui des unités est 0.")],"70 040 ; chiffre des centaines 0, chiffre des unités 0."),
("Vérifier la position de chaque chiffre","La suppression d'un zéro peut déplacer les chiffres et changer la quantité.",[("Comparer","Le tableau contient 402 milliers et 708 unités. 40 278 contient seulement 40 milliers et 278 unités. Dans 402 708, le zéro des dizaines de mille et celui des dizaines gardent chacun un rang absent.")],"Non : 40 278 n'est pas 402 708. Les zéros conservent les places.")
],["402 708, quatre-cent-deux-mille-sept-cent-huit.","70 040 ; centaines 0, unités 0.","Non, les rangs et la quantité ont changé."],"Après « mille », compléter la classe des unités sur trois rangs, même si certains sont nuls.",'easy')
ex(4288,'Découverte','Regrouper une collection déjà organisée',r'''
Une réserve contient les paquets indiqués ci-dessous. Ils ne sont pas encore regroupés pour avoir moins de dix paquets à chaque rang.

[IMAGE_1]
''',[
"Calculer le nombre total d'objets à partir des quatre groupes.",
"Faire les échanges des unités vers les milliers. Donner une organisation avec moins de dix paquets à chaque rang.",
"Construire la même quantité avec seulement quatre paquets de mille, en gardant moins de dix dizaines et moins de dix unités. Combien faut-il de centaines, de dizaines et d'unités ?"
],[
("Compter la valeur de chaque paquet","Un millier vaut 1 000, une centaine 100 et une dizaine 10.",[("Quatre valeurs",r"3 milliers : $3\times1\,000=3\,000$. 24 centaines : $24\times100=2\,400$. 16 dizaines : $16\times10=160$. Il reste 27 unités."),("Réunir",r"$3\,000+2\,400=5\,400$ ; $160+27=187$ ; $5\,400+187=5\,587$.")],"La réserve contient 5 587 objets."),
("Échanger sans modifier le total","Regrouper dix unités d'un rang dans le rang à gauche.",[("Unités puis dizaines",r"27 unités donnent 2 dizaines et 7 unités. Les dizaines deviennent $16+2=18$ : 1 centaine et 8 dizaines."),("Centaines puis milliers",r"Les centaines deviennent $24+1=25$ : 2 milliers et 5 centaines. Les milliers deviennent $3+2=5$.\n\n[IMAGE_2]".replace(r'\n','\n'))],"5 milliers, 5 centaines, 8 dizaines et 7 unités."),
("Construire une autre organisation","Remplacer un millier par dix centaines.",[("Échanger un millier",r"On garde 4 milliers. Les centaines deviennent $5+10=15$ ; on garde 8 dizaines et 7 unités. Vérification : $4\,000+1\,500=5\,500$ ; $80+7=87$ ; $5\,500+87=5\,587$.")],"4 milliers, 15 centaines, 8 dizaines et 7 unités construisent aussi 5 587.")
],["5 587 objets.","5 milliers, 5 centaines, 8 dizaines, 7 unités.","4 milliers, 15 centaines, 8 dizaines, 7 unités."],"On échange des paquets : on ne compte pas à la fois les paquets remplacés et leurs remplaçants.",'easy')
ex(4290,'Découverte','Distinguer un chiffre et tous les paquets',r'''
On travaille avec le nombre **368 514**.

[IMAGE_1]
''',[
"Quel est le chiffre des dizaines de mille ? Quelle est sa valeur dans ce nombre ?",
"Quel est le chiffre des dizaines ? Combien y a-t-il de dizaines complètes et d'unités restantes ?",
"Combien y a-t-il de centaines complètes et d'unités restantes ? Vérifier les deux comptes de paquets."
],[
("Associer le chiffre à son rang","Lire les rangs depuis la droite ou utiliser le tableau.",[("Dizaines de mille",r"Le chiffre est 6. Chaque dizaine de mille vaut 10 000 ; sa valeur est $6\times10\,000=60\,000$.")],"Chiffre : 6 ; valeur : 60 000."),
("Compter toutes les dizaines","Les milliers et les centaines contiennent eux aussi des dizaines.",[("Deux réponses différentes","Le chiffre des dizaines est 1. Le nombre contient 36 851 paquets complets de dix et 4 unités restantes.\n\n[IMAGE_2]")],"Chiffre des dizaines : 1 ; nombre de dizaines : 36 851 ; reste : 4 unités."),
("Vérifier par recomposition","Multiplier le nombre de paquets par leur taille et ajouter le reste.",[("Centaines",r"Il y a 3 685 centaines et 14 unités restantes : $3\,685\times100=368\,500$, puis $368\,500+14=368\,514$."),("Dizaines",r"$36\,851\times10=368\,510$, puis $368\,510+4=368\,514$.")],"3 685 centaines complètes et 14 unités restantes. Les deux recompositions redonnent 368 514.")
],["6 ; valeur 60 000.","Chiffre 1 ; 36 851 dizaines et reste 4.","3 685 centaines et reste 14 ; recompositions vérifiées."],"Un chiffre a une seule position ; le nombre de paquets compte tout ce que contient la quantité.",'easy')
ex(4296,'Entraînement','Comparer puis ranger cinq nombres',r'''
Voici cinq nombres à classer : **86 400 ; 9 980 ; 86 040 ; 100 000 ; 85 999**.

[IMAGE_1]
''',[
"Comparer 86 400 et 86 040 en précisant le premier rang différent. Comparer aussi 9 980 et 100 000.",
"Ranger les cinq nombres dans l'ordre croissant, puis dans l'ordre décroissant.",
"Lina dit : « 85 999 est le plus grand, parce qu'il contient trois chiffres 9. » Expliquer son erreur."
],[
("Lire depuis la gauche","Comparer le nombre de chiffres, puis le premier rang différent.",[("Deux comparaisons",r"86 400 et 86 040 ont les mêmes dizaines de mille et milliers. Aux centaines, 4 dépasse 0 : $86\,400>86\,040$. 9 980 a quatre chiffres et 100 000 en a six : $9\,980<100\,000$.")],"86 400 > 86 040 ; 9 980 < 100 000."),
("Classer tous les nombres","Le nombre à quatre chiffres vient d'abord ; celui à six chiffres vient en dernier dans l'ordre croissant.",[("Croissant","9 980 < 85 999 < 86 040 < 86 400 < 100 000."),("Décroissant","100 000 > 86 400 > 86 040 > 85 999 > 9 980.\n\n[IMAGE_2]")],"Les deux ordres sont inverses l'un de l'autre."),
("La position décide","La présence du chiffre 9 ne suffit pas à comparer des nombres.",[("Corriger","85 999 n'a que cinq chiffres ; 100 000 en a six. De plus, 85 999 est inférieur à 86 040 et à 86 400 : à la première différence, 5 milliers est inférieur à 6 milliers.")],"Lina a tort : le nombre le plus grand est 100 000.")
],["86 400 > 86 040, centaines ; 9 980 < 100 000.","Croissant : 9 980 ; 85 999 ; 86 040 ; 86 400 ; 100 000. Décroissant : ordre inverse.","100 000 est le plus grand ; comparer les rangs, pas le nombre de chiffres 9."],"En ordre décroissant, commencer par le plus grand ; ne pas conserver l'ordre croissant par habitude.",'medium')
ex(4292,'Entraînement','Changer de décomposition',r'''
Le tableau représente **307 052**.

[IMAGE_1]
''',[
"Décomposer le nombre avec les valeurs des chiffres non nuls, puis sous forme d'une somme de produits.",
"L'écrire en milliers et unités. Peut-on aussi utiliser 306 milliers ? Compléter la quantité d'unités nécessaire.",
"Recomposer le nombre formé de 28 milliers, 14 centaines, 7 dizaines et 5 unités. Expliquer les regroupements."
],[
("Lire chaque rang","Chaque chiffre contribue selon sa position. Un produit indique combien on prend de chaque unité de numération.",[("Quatre valeurs","3 centaines de mille donnent 300 000 ; 7 milliers donnent 7 000 ; 5 dizaines donnent 50 ; 2 unités donnent 2. Les deux autres chiffres sont nuls."),("Somme de produits",r'''On multiplie chaque chiffre non nul par la valeur de son rang :

$$
\begin{aligned}
307\,052&=3\times100\,000\\
&\quad+7\times1\,000+5\times10+2
\end{aligned}
$$
''')],"307 052 = 300 000 + 7 000 + 50 + 2. La somme de produits représente la même quantité."),
("Regrouper puis échanger","Les deux classes donnent une première décomposition ; échanger un millier en donne une autre.",[("Deux organisations",r"307 milliers et 52 unités donnent 307 052. Avec 306 milliers, il faut $1\,000+52=1\,052$ unités.\n\n[IMAGE_2]".replace(r'\n','\n'))],"307 milliers et 52 unités ; ou 306 milliers et 1 052 unités."),
("Recomposer des paquets non normalisés","Transformer les paquets en valeurs puis additionner.",[("Calculer",r"28 milliers valent 28 000 ; 14 centaines valent 1 400 ; 7 dizaines valent 70. $28\,000+1\,400=29\,400$, puis $29\,400+70+5=29\,475$. Les 14 centaines ont apporté un millier supplémentaire.")],"Le nombre est 29 475.")
],[r"300 000 + 7 000 + 50 + 2 ; ou $3\times100\,000+7\times1\,000+5\times10+2$.","307 milliers + 52 unités ; 306 milliers + 1 052 unités.","29 475."],"Une décomposition peut contenir plus de dix paquets d'un rang ; il faut les regrouper avant de lire les chiffres.",'medium')
ex(4294,'Entraînement','Lire six pas de graduation',r'''
Chaque axe représente une portion de demi-droite. Les intervalles d'un même axe sont égaux. On doit lire certains points et en placer d'autres.

[IMAGE_1]

[IMAGE_2]

[IMAGE_3]
''',[
"Sur les axes 1 et 2, déterminer le pas ; lire A puis placer B au nombre 18 520.",
"Sur les axes 3 et 4, déterminer le pas ; lire C puis placer D au nombre 152 000.",
"Sur les axes 5 et 6, déterminer le pas ; lire E puis placer F au nombre 300 000."
],[
("De l'unité à la dizaine","Chaque axe contient quatre intervalles entre ses deux valeurs marquées.",[("Axe 1",r"$7\,424-7\,420=4$ ; quatre intervalles donnent un pas de 1. A est à trois pas de 7 420 : $7\,420+3=7\,423$."),("Axe 2",r"$18\,540-18\,500=40$ ; $40\div4=10$. B est à deux pas : $18\,500+20=18\,520$.\n\n[IMAGE_4]".replace(r'\n','\n'))],"Pas : 1 et 10. A = 7 423 ; B se place au deuxième trait après 18 500."),
("De la centaine au millier","Calculer l'écart entre les extrémités puis le partager en quatre.",[("Axe 3",r"$34\,400-34\,000=400$ ; $400\div4=100$. C est à trois pas : $34\,000+300=34\,300$."),("Axe 4",r"$154\,000-150\,000=4\,000$ ; $4\,000\div4=1\,000$. D se place à deux pas : $150\,000+2\,000=152\,000$.\n\n[IMAGE_5]".replace(r'\n','\n'))],"Pas : 100 et 1 000. C = 34 300 ; D au deuxième trait après 150 000."),
("De dix mille à cent mille","La même méthode fonctionne avec de grands intervalles.",[("Axe 5",r"$240\,000-200\,000=40\,000$ ; $40\,000\div4=10\,000$. E est à trois pas : $200\,000+30\,000=230\,000$."),("Axe 6",r"$500\,000-100\,000=400\,000$ ; $400\,000\div4=100\,000$. F est à deux pas : $100\,000+200\,000=300\,000$.\n\n[IMAGE_6]".replace(r'\n','\n'))],"Pas : 10 000 et 100 000. E = 230 000 ; F au deuxième trait après 100 000.")
],["Pas 1 et 10 ; A 7 423 ; B 18 520 au deuxième trait.","Pas 100 et 1 000 ; C 34 300 ; D 152 000 au deuxième trait.","Pas 10 000 et 100 000 ; E 230 000 ; F 300 000 au deuxième trait."],"Compter les quatre intervalles entre cinq traits, pas les cinq traits comme cinq intervalles.",'medium')
ex(4295,'Problème','Respecter les bornes et les rangs',r'''
Un compteur fictif affiche **45 678**. Une autre recherche demande un nombre **strictement entre 45 300 et 45 400**, dont le chiffre des dizaines est 7.

[IMAGE_1]
''',[
"Encadrer 45 678 entre deux dizaines consécutives, puis deux centaines consécutives, puis deux milliers consécutifs.",
"Trouver tous les entiers de la seconde recherche. Expliquer pourquoi il n'y en a pas d'autres.",
"Un compteur affiche ensuite 89 999. Quels entiers se trouvent juste avant et juste après ? Expliquer le passage au nombre suivant."
],[
("Adapter la largeur de l'encadrement","Chercher les multiples consécutifs du rang demandé.",[("Trois précisions","Dizaines : 45 670 < 45 678 < 45 680. Centaines : 45 600 < 45 678 < 45 700. Milliers : 45 000 < 45 678 < 46 000.")],"Dizaines 45 670/45 680 ; centaines 45 600/45 700 ; milliers 45 000/46 000."),
("Fixer les chiffres imposés","Entre les bornes, les premiers chiffres sont 453 ; le chiffre des dizaines est 7.",[("Dix possibilités","Les nombres sont 45 370, 45 371, 45 372, 45 373, 45 374, 45 375, 45 376, 45 377, 45 378, 45 379. Seul le chiffre des unités est libre, de 0 à 9.\n\n[IMAGE_2]")],"Dix entiers, de 45 370 à 45 379 inclus."),
("Passer une frontière de milliers","Retirer ou ajouter une unité en conservant tous les échanges.",[("Avant et après",r"$89\,999-1=89\,998$. Puis $89\,999+1=90\,000$ : les unités, dizaines, centaines et milliers se regroupent successivement.")],"Juste avant : 89 998 ; juste après : 90 000.")
],["45 670/45 680 ; 45 600/45 700 ; 45 000/46 000.","45 370 à 45 379 : dix possibilités.","89 998 et 90 000."],"Un encadrement entre milliers ne répond pas à une demande de centaines consécutives.",'hard')
ex(4300,'Problème','Construire des nombres avec six cartes',r'''
Utiliser chacune des cartes ci-dessous **une seule fois** pour former un nombre à six chiffres. On ne place pas zéro en tête.

[IMAGE_1]
''',[
"Former le plus grand et le plus petit nombre possibles. Expliquer le choix du premier chiffre.",
"Former le plus grand nombre possible strictement inférieur à 500 000.",
"Lucas propose 024679 comme plus petit nombre à six chiffres. Expliquer pourquoi il ne respecte pas la demande."
],[
("Choisir d'abord les rangs les plus forts","Pour maximiser, placer les grands chiffres à gauche. Pour minimiser, commencer par le plus petit chiffre non nul.",[("Deux constructions","Plus grand : 9, 7, 6, 4, 2, 0 donnent 976 420. Plus petit : commencer par 2, puis utiliser 0, 4, 6, 7, 9 dans l'ordre croissant : 204 679.\n\n[IMAGE_2]")],"Plus grand : 976 420. Plus petit : 204 679."),
("Ajouter une contrainte","Le premier chiffre doit être inférieur à 5 ; prendre le plus grand autorisé, puis maximiser la suite.",[("Construire","Le plus grand premier chiffre autorisé est 4. Il reste 9, 7, 6, 2, 0, placés dans cet ordre : 497 620. Ce nombre est bien inférieur à 500 000.")],"Le maximum sous la contrainte est 497 620."),
("Un zéro initial ne crée pas un nouveau rang","Lire la valeur réelle de l'écriture proposée.",[("Vérifier","024679 représente 24 679. C'est un nombre à cinq chiffres dans son écriture usuelle, pas un nombre à six chiffres. Le plus petit chiffre initial non nul disponible est 2.")],"La proposition de Lucas ne convient pas ; le minimum demandé est 204 679.")
],["976 420 et 204 679.","497 620.","024679 vaut 24 679, à cinq chiffres."],"Pour le minimum, ne pas simplement ranger toutes les cartes en commençant par zéro.",'hard')
ex(4298,'Problème','Préparer des cartons complets',r'''
Une fabrique fictive a **278 460 filtres**. Une boîte contient 100 filtres ; un carton contient 10 boîtes. On remplit les boîtes et les cartons complètement.

[IMAGE_1]
''',[
"Combien de filtres contient un carton complet ? Expliquer le lien avec les milliers.",
"Combien de cartons complets peut-on préparer ? Organiser les filtres restants en boîtes complètes et filtres isolés.",
"Combien manque-t-il de filtres pour préparer un carton complet supplémentaire ? Vérifier le nouveau total."
],[
("Regrouper des centaines","Un carton réunit dix groupes de cent filtres.",[("Un millier",r"$10\times100=1\,000$. Un carton complet correspond donc à un millier de filtres.")],"Un carton contient 1 000 filtres."),
("Lire les paquets complets","Décomposer le total en milliers puis organiser le reste en centaines et unités.",[("Cartons",r"$278\times1\,000=278\,000$ ; $278\,460-278\,000=460$."),("Reste",r"460 filtres donnent 4 boîtes de 100 et 60 filtres isolés. $4\times100=400$ ; $400+60=460$.\n\n[IMAGE_2]".replace(r'\n','\n'))],"278 cartons complets ; reste 4 boîtes complètes et 60 filtres isolés."),
("Compléter le millier suivant","Les 460 filtres du reste sont déjà disponibles pour le carton suivant.",[("Complément",r"$1\,000-460=540$. Vérification : $278\,460+540=279\,000$, soit 279 milliers.")],"Il manque 540 filtres pour atteindre 279 cartons complets.")
],["1 000 filtres, un millier.","278 cartons ; 4 boîtes et 60 filtres restants.","540 filtres ; total 279 000."],"Le chiffre des milliers ne donne pas le nombre total de cartons : il faut compter tous les milliers contenus dans le nombre.",'hard')
ex(4301,'Synthèse','Vérifier cinq inventaires',r'''
Cinq centres d'archives fictifs comptent leurs fiches. Les noms servent à identifier les centres, pas à les classer par quantité.

[IMAGE_1]
''',[
"Écrire en lettres l'inventaire de Dune. Quel est son chiffre des dizaines de mille et quelle est la valeur de ce chiffre ?",
"Ranger les cinq centres selon leurs inventaires dans l'ordre décroissant. Expliquer la première différence entre Alizé et Bouleau.",
"Encadrer l'inventaire de Bouleau entre deux milliers consécutifs, puis entre deux centaines consécutives."
],[
("Lire les classes puis le rang","Dune possède 150 milliers et 48 unités.",[("Lettres et valeur",r"150 048 se lit « cent-cinquante-mille-quarante-huit ». Son chiffre des dizaines de mille est 5, de valeur $5\times10\,000=50\,000$.")],"Cent-cinquante-mille-quarante-huit ; chiffre 5, valeur 50 000."),
("Comparer les rangs depuis la gauche","Dune a 150 milliers ; les autres centres en ont 105 ou 99. Cèdre est le seul inventaire à cinq chiffres.",[("Classer","Dune 150 048 > Bouleau 105 480 > Alizé 105 408 > Érable 105 048 > Cèdre 99 508."),("La différence décisive","Alizé et Bouleau ont les mêmes chiffres jusqu'aux centaines. Aux dizaines, Alizé a 0 et Bouleau 8 : Bouleau est plus grand.\n\n[IMAGE_2]")],"Dune, Bouleau, Alizé, Érable, Cèdre dans l'ordre décroissant."),
("Choisir les bornes du rang demandé","Utiliser l'inventaire 105 480, sans le remplacer par celui d'un autre centre.",[("Deux encadrements","Milliers : 105 000 < 105 480 < 106 000. Centaines : 105 400 < 105 480 < 105 500.")],"Milliers : 105 000/106 000 ; centaines : 105 400/105 500.")
],["Cent-cinquante-mille-quarante-huit ; 5 vaut 50 000.","Dune > Bouleau > Alizé > Érable > Cèdre ; dizaines 8 contre 0.","105 000/106 000 ; 105 400/105 500."],"Classer les quantités, pas les noms dans l'ordre alphabétique ; conserver la bonne donnée pour la suite.",'hard')
save('exercices.txt','\n===\n\n'.join(EX))
kept={4287,4288,4290,4296,4292,4294,4295,4300,4298,4301}
meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'))
save('exercices_retires.txt','\n'.join(f"{e['id']} # Regroupé dans dix tâches distinctes couvrant la numération, les représentations et les problèmes du chapitre." for e in meta['exercices'] if e['id'] not in kept))
print('312 : cours, fiche et dix exercices / trente questions rédigés ; cinq retraits documentés.')
