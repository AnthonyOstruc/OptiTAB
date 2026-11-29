# -*- coding: utf-8 -*-
"""Égalités et pensée informatique CM2, rédaction locale originale."""
from pathlib import Path
import json,re
D=Path(__file__).resolve().parent
def save(n,t):
 t=re.sub(r'(\d|\$[^$\n]+\$) +(g\b|€)',lambda m:m[1]+'\u00a0'+m[2],t.strip()+'\n')
 (D/n).write_text(t,encoding='utf8')
save('cours_312.txt',r'''
Titre: Égalités, régularités et programmes

<!-- optitab:1 -->
::: objectifs
- Compléter une égalité et trouver des nombres représentés par des symboles.
- Expliquer une règle de suite et calculer un terme ou un motif éloigné.
- Exécuter, produire et vérifier un programme de calcul de trois instructions au plus.
- Décrire et tester un déplacement en tenant compte de l'orientation.
:::

## I. Deux côtés, une même valeur

Une égalité comme $18+7=30-5$ dit que **les deux côtés valent 25**. Le signe égal n'annonce pas seulement « la réponse » : il relie deux écritures du même nombre.

::: methode Trouver un nombre manquant
Calculer le côté connu ou chercher ce qui manque. Pour $347=20+\square$, on retire 20 à 347 : $347-20=327$. Vérifier en remplaçant le carré : $20+327=347$.
:::

On peut aussi **remonter les opérations**. Pour $(3\times\square)-4=20$, avant le retrait de 4, on avait $20+4=24$. Le nombre de départ vaut $24\div3=8$.

[IMAGE_3]

::: attention
Vérifier dans l'égalité initiale : $3\times8=24$ puis $24-4=20$. On ne fait pas les opérations au hasard, et on ne change pas un côté sans conserver la même valeur de l'autre côté.
:::

## II. Un symbole garde la même valeur

Dans une même énigme, deux triangles identiques représentent le même nombre ; un rond peut représenter un autre nombre. Une lettre peut aussi servir à désigner une quantité inconnue, sans connaître sa valeur au départ.

[IMAGE_4]

::: exemple Trouver puis vérifier
Deux triangles font 18 : un triangle vaut $18\div2=9$. Un triangle et un rond font 14 : le rond vaut $14-9=5$. Vérification : $9+9=18$ et $9+5=14$.
:::

::: methode Des quantités liées
Pour un problème avec plusieurs inconnues, dessiner des **parts égales** pour les quantités identiques et isoler ce qui est en plus. Par exemple, deux enfants ont 34 billes en tout ; l'un en a 6 de plus que l'autre.
:::

[IMAGE_7]

::: exemple Enlever la différence
Sans les 6 billes supplémentaires, on aurait $34-6=28$ billes réparties en deux parts égales. Une part vaut $28\div2=14$. L'autre enfant en a $14+6=20$. Vérifier : $14+20=34$ et $20-14=6$.
:::

## III. Des règles pour poursuivre une suite

::: methode Observer et expliquer
Comparer plusieurs passages. Chercher si l'on ajoute un même nombre, si l'on multiplie, si les écarts changent ou si deux opérations alternent. Formuler une règle possible, puis la vérifier sur **tous les passages donnés**. Si une règle est imposée, la respecter.
:::

::: exemple Plusieurs types de règles
- $5;8;11;14$ : ajouter 3 donne ensuite 17, 20, 23.
- $4;12;36;108$ : multiplier par 3 donne ensuite 324.
- $7;15;31;63$ : doubler puis ajouter 1 donne ensuite 127.
- $50;59;56;65;62;71$ : alterner « ajouter 9 » et « retirer 3 » donne ensuite 68.
:::

::: attention Une règle possible
Deux nombres ne fixent pas une règle unique : après 2 puis 4, « ajouter 2 » donne 6 et « doubler » donne 8. Même avec davantage de termes, on précise la règle choisie plutôt que de prétendre qu'une continuation est toujours la seule possible.
:::

## IV. Aller loin sans tout écrire

::: methode Du rang à la valeur
Dans la suite qui commence à 5 et ajoute 3, le premier nombre est au **rang 1**. Au rang 100, il y a **99 ajouts** après le premier : $99\times3=297$, puis $297+5=302$.
:::

[IMAGE_5]

::: exemple Une autre organisation
On peut aussi remarquer : rang 1, $2+1\times3=5$ ; rang 2, $2+2\times3=8$. Au rang 100 : $100\times3=300$, puis $300+2=302$. Les deux méthodes donnent le même nombre.
:::

Les motifs aussi peuvent suivre une règle. Ici, on ajoute un carreau au bout de chacune des quatre branches de la croix à chaque étape.

[IMAGE_1]

::: exemple Compter les ajouts
Étapes 1, 2 et 3 : 5, 9 et 13 carreaux. À l'étape 10, il y a neuf ajouts de quatre : $9\times4=36$, puis $36+5=41$ carreaux. Il faut distinguer **numéro d'étape** et **nombre d'ajouts**.
:::

## V. Un programme transforme un nombre

Choisir un nombre entier ; **ajouter 2 ; multiplier le résultat par 4 ; retirer 3**. Ce programme comporte trois instructions de calcul.

[IMAGE_6]

::: methode Exécuter et contrôler
Garder chaque résultat intermédiaire. Avec 6 : $6+2=8$, puis $8\times4=32$, puis $32-3=29$. Avec 10 : $10+2=12$, puis $12\times4=48$, puis $48-3=45$.
:::

::: attention L'ordre compte
« Ajouter 2 puis multiplier par 4 » transforme 6 en 32 ; « multiplier par 4 puis ajouter 2 » le transforme en 26. Chaque instruction agit sur le résultat précédent.
:::

::: methode Produire un programme
Écrire une instruction par ligne, puis tester. Pour transformer 4 en 23, on peut multiplier par 5 puis ajouter 3 : $4\times5=20$, puis $20+3=23$. D'autres programmes conviennent ; on les vérifie. Ici, les programmes de calcul ont **trois instructions au plus**.
:::

::: conseil Vérifier avec un outil
Si l'on dispose d'un tableur ou d'un logiciel de programmation par blocs, on peut y saisir les instructions et afficher chaque résultat intermédiaire. Avec une entrée 6, on doit voir 8, 32 puis 29. Le raisonnement et la vérification sur papier restent possibles.
:::

## VI. Avancer, reculer et tourner

Un personnage se décrit par sa **position** et la **direction qu'il regarde**. Sur les quadrillages de ce chapitre, les colonnes vont de gauche à droite et les numéros de lignes de bas en haut.

[IMAGE_2]

::: definition Des instructions précises
- **Avancer** : se déplacer dans la direction du regard.
- **Reculer** : se déplacer en sens contraire du regard, sans changer d'orientation.
- **Quart de tour à droite ou à gauche** : tourner de 90° sur place.
- **Demi-tour** : regarder dans la direction opposée, sans changer de case.
:::

::: exemple Position et orientation
Au départ, le robot est en B2 et regarde vers la droite de la page. Avancer de deux cases le mène en D2. Tourner d'un quart de tour à gauche l'oriente vers le haut sans le déplacer. Avancer d'une case le mène en D3, toujours orienté vers le haut.
:::

::: methode Produire et tester un chemin
Préciser le départ et l'orientation. Écrire les instructions dans l'ordre, vérifier les cases intermédiaires et éviter les obstacles. Après chaque instruction, noter position **et** orientation. Les programmes de déplacement peuvent comporter plus de trois instructions ; la limite de trois concerne ici les programmes de calcul.
:::

::: attention
La droite du personnage dépend de son regard. S'il regarde vers le bas de la page, sa droite est vers la gauche de la page. Tourner n'est pas avancer. Si un robot est disponible en classe, on peut tester le code et corriger les erreurs de trajet.
:::

::: retenir
Chercher une règle, garder les étapes intermédiaires et **vérifier dans la situation de départ**. Égalité : mêmes valeurs. Symboles : mêmes quantités. Suite : règle expliquée. Programme : ordre respecté. Chemin : position et orientation contrôlées.
:::
''')
save('fiche_250.txt',r'''
Titre: Égalités, régularités et programmes

<!-- optitab:1 -->
::: retenir Égalités et symboles
Le signe égal relie deux écritures d'une même valeur. Trouver le nombre manquant puis le remplacer pour vérifier. Un même symbole garde la même valeur dans l'énigme. Des parts identiques aident à représenter les inconnues.
:::

::: methode Suites et motifs
Formuler une règle possible et la vérifier à chaque passage. Avec une règle donnée, continuer en la respectant. Pour atteindre une étape lointaine, compter les ajouts après la première : au rang 100, il y a 99 passages. Exemple : partir de 5 et ajouter 3 donne 302 au rang 100.
:::

::: methode Programme de calcul
Trois instructions au plus. Appliquer chacune au résultat précédent et garder les intermédiaires. Pour remonter, défaire les opérations dans l'ordre inverse. Pour produire un programme, écrire les instructions puis tester plusieurs entrées.
:::

::: retenir Coder un déplacement
Préciser départ et orientation. Avancer suit le regard ; reculer va en sens contraire sans tourner. Quart de tour = 90° sur place ; demi-tour = direction opposée sur place. Vérifier position et orientation après chaque instruction, ainsi que les obstacles.
:::

::: attention
L'ordre des instructions compte. Tourner ne change pas de case. Le rang n'est pas le nombre d'ajouts. Les seuls premiers termes d'une suite ne prouvent pas qu'une règle est unique.
:::
''')
EX=[]
def ex(i,typ,title,intro,questions,answers,solutions,error,diff):
 t=f'=== {typ} - {title}\nId: {i}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{intro.strip()}\n\n'
 t+='\n'.join(f'{k}. {q}' for k,q in enumerate(questions,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for k,(h,m,steps,res) in enumerate(answers,1):
  t+=f'\n## Question {k} : {h}\n\n::: methode\n{m}\n:::\n'
  for sh,body in steps:t+=f'\n::: etape {sh}\n{body}\n:::\n'
  t+=f'\n::: resultat\n{res}\n:::\n'
 t+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
 t+='\n'.join(f'{k}. {s}' for k,s in enumerate(solutions,1))+'\n';EX.append(t)
ex(4263,'Découverte','Garder la même valeur des deux côtés',r'''
Chaque carré est un nombre à trouver. **Dans cet exercice, chaque égalité est indépendante** : le carré peut changer de valeur d'une égalité à l'autre. Remplacer chaque carré et vérifier.

[IMAGE_1]

Le schéma aide pour l'égalité à deux opérations de la question 3.
''',[
r"Compléter $347=20+\square$ et $\square-1=3999$. Expliquer le sens du signe égal.",
r"Compléter $24\times5=\square\times10$ et $144+237=\square+239$.",
r"Compléter $(2\times\square)-5=23$ et $142-54=\square-57$."
],[
("Une égalité, deux valeurs égales","Chercher le complément ou défaire un retrait.",[("Deux calculs",r"$347-20=327$ ; vérification : $20+327=347$. Pour l'autre égalité, $3999+1=4000$ ; $4000-1=3999$. Le signe égal relie les mêmes valeurs, même si le résultat connu est à gauche.")],"Première égalité : 327. Deuxième : 4000."),
("Un produit et une somme","Comparer les deux côtés, puis vérifier avec le nombre trouvé.",[("Produit",r"$24\times5=120$ ; $120\div10=12$. Vérification : $12\times10=120$."),("Somme",r"$144+237=381$ ; $381-239=142$. Vérification : $142+239=381$. On pouvait aussi retirer 2 à 144 puisque 239 dépasse 237 de 2.")],"Produit : 12. Somme : 142."),
("Remonter les opérations","Dans chaque égalité, chercher la valeur juste avant la dernière opération.",[("Deux opérations",r"Avant de retirer 5, on a $23+5=28$. Avant de multiplier par 2 : $28\div2=14$. Vérification : $2\times14=28$, puis $28-5=23$.\n\n[IMAGE_2]".replace(r'\n','\n')),("Différence",r"$142-54=88$. Il faut donc un nombre qui, diminué de 57, donne 88 : $88+57=145$. Vérification : $145-57=88$.")],"Deux opérations : 14. Différence : 145.")
],["327 et 4000 ; mêmes valeurs de chaque côté.","12 et 142.","14 et 145."],"Les carrés sont indépendants ici ; dans une même énigme de symboles, un symbole identique garderait sa valeur.",'easy')
ex(4264,'Découverte','Comparer deux pesées pour trouver les masses',r'''
Toutes les paires de ciseaux ont la même masse, notée S ; tous les crayons ont la même masse, notée C. Les pesées fictives donnent : **deux paires de ciseaux et un crayon : 50 g ; une paire de ciseaux et un crayon : 30 g**.

[IMAGE_1]

Les lettres représentent les objets ; les tailles des cases ne représentent pas leurs masses.
''',[
"Comparer les deux pesées. Quelle est la masse d'une paire de ciseaux ?",
"En déduire la masse d'un crayon.",
"Vérifier les deux pesées avec les masses trouvées. Les lettres peuvent-elles changer de valeur entre les lignes ?"
],[
("Enlever la même collection","La première pesée contient une paire de ciseaux de plus que la seconde.",[("Différence",r"Une paire de ciseaux et un crayon sont présents dans les deux pesées. Ce qui reste dans la première est une paire de ciseaux. $50-30=20$ g.")],"Une paire de ciseaux pèse 20 g."),
("Retirer la masse connue","Utiliser la pesée d'une paire de ciseaux et d'un crayon.",[("Crayon",r"$30-20=10$ g.\n\n[IMAGE_2]".replace(r'\n','\n'))],"Un crayon pèse 10 g."),
("Contrôler les deux lignes","Remplacer chaque objet par la même masse à chaque apparition.",[("Deux vérifications",r"Première : $20+20+10=50$ g. Deuxième : $20+10=30$ g. Les deux pesées sont respectées."),("Même symbole","S garde la valeur 20 g et C garde la valeur 10 g dans toute cette énigme.")],"Les masses 20 g et 10 g vérifient les deux pesées ; les lettres gardent leur valeur.")
],["Ciseaux : 20 g.","Crayon : 10 g.","20 + 20 + 10 = 50 et 20 + 10 = 30 ; mêmes valeurs pour les lettres."],"La différence des deux masses totales correspond à l'objet supplémentaire, pas à un nouveau total à partager au hasard.",'easy')
ex(4265,'Découverte','Proposer une règle et la vérifier',r'''
On observe les débuts de suites suivants.

[IMAGE_1]

Pour les deux premières questions, utiliser les règles précisées dans la question.
''',[
"Suite A : 5 ; 8 ; 11 ; 14. Vérifier la règle « ajouter 3 », puis donner les trois termes suivants.",
"Suite B : 4 ; 12 ; 36 ; 108. Vérifier la règle « multiplier par 3 », puis donner les trois termes suivants.",
"Nora voit seulement 2 ; 4 et dit : « Le suivant est forcément 6. » Donner deux règles possibles et les deux termes suivants pour chacune."
],[
("Vérifier les écarts","Tester l'ajout de 3 à chaque passage avant de continuer.",[("Tester",r"$5+3=8$, $8+3=11$, $11+3=14$."),("Poursuivre",r"$14+3=17$, $17+3=20$, $20+3=23$.")],"Suite A : 17 ; 20 ; 23."),
("Vérifier les produits","Multiplier le dernier résultat par 3 à chaque étape.",[("Tester",r"$4\times3=12$, $12\times3=36$, $36\times3=108$."),("Poursuivre",r"$108\times3=324$, $324\times3=972$, $972\times3=2916$.\n\n[IMAGE_2]".replace(r'\n','\n'))],"Suite B : 324 ; 972 ; 2916."),
("Une continuation n'est pas imposée sans règle","Chercher deux règles qui conviennent aux deux premiers termes.",[("Deux exemples","Ajouter 2 : 2 ; 4 ; 6 ; 8. Doubler : 2 ; 4 ; 8 ; 16. Les deux règles conviennent au début donné et donnent des suites différentes.")],"Nora a tort : 6 est possible, mais 8 aussi avec une autre règle.")
],["17 ; 20 ; 23.","324 ; 972 ; 2916.","Ajouter 2 : 6 puis 8 ; doubler : 8 puis 16."],"On ne choisit pas une règle après un seul passage sans la tester sur les autres termes disponibles.",'easy')
ex(4267,'Entraînement','Exécuter et remonter trois instructions',r'''
Programme P : **ajouter 2 ; multiplier le résultat par 4 ; retirer 3**.

[IMAGE_1]
''',[
"Exécuter P avec 6 puis avec 10, en conservant tous les résultats intermédiaires.",
"Un élève exécute à la place « multiplier par 4 ; ajouter 2 ; retirer 3 ». Comparer sa sortie à celle de P pour l'entrée 6.",
"P donne une sortie de 77. Retrouver le nombre choisi au départ, puis vérifier en avançant."
],[
("Suivre les trois instructions","Chaque instruction agit sur le résultat qui vient d'être obtenu.",[("Entrée 6",r"$6+2=8$, puis $8\times4=32$, puis $32-3=29$."),("Entrée 10",r"$10+2=12$, puis $12\times4=48$, puis $48-3=45$.\n\n[IMAGE_2]".replace(r'\n','\n'))],"Avec 6 : 8, 32, 29. Avec 10 : 12, 48, 45."),
("L'ordre change le calcul","Exécuter le programme modifié sans le confondre avec P.",[("Comparer",r"Programme modifié : $6\times4=24$, puis $24+2=26$, puis $26-3=23$. P donnait 29, pas 23.")],"L'élève obtient 23 au lieu de 29 : l'ordre n'est pas interchangeable."),
("Défaire en ordre inverse","Défaire le retrait, puis le produit, puis l'ajout.",[("Remonter",r"$77+3=80$, puis $80\div4=20$, puis $20-2=18$."),("Vérifier",r"$18+2=20$, puis $20\times4=80$, puis $80-3=77$.")],"Le nombre de départ était 18.")
],["6 donne 8,32,29 ; 10 donne 12,48,45.","23 au lieu de 29.","18 ; vérification : 20,80,77."],"Pour remonter un programme, inverser les opérations et leur ordre ; ne pas seulement lire les mêmes instructions à l'envers.",'medium')
ex(4273,'Entraînement','Compter les branches d’un motif',r'''
À l'étape 1, la croix contient un centre et un carreau sur chacune de ses quatre branches. À chaque étape, **chaque branche gagne un carreau**, tandis que le centre reste unique.

[IMAGE_1]
''',[
"Dessiner l'étape 4 et expliquer son nombre de carreaux sans compter le centre plusieurs fois.",
"Calculer le nombre de carreaux aux étapes 10 et 100, sans dessiner toutes les étapes.",
"À quelle étape obtient-on 33 carreaux ? Vérifier."
],[
("Centre et quatre branches","À l'étape 4, chaque branche comporte quatre carreaux hors du centre.",[("Compter",r"$4\times4=16$ carreaux dans les branches, puis $16+1=17$ avec le centre.\n\n[IMAGE_2]".replace(r'\n','\n'))],"Étape 4 : 17 carreaux."),
("Relier étape et longueur de branche","À l'étape demandée, compter quatre branches de cette longueur et un centre.",[("Étape 10",r"$4\times10=40$ ; $40+1=41$ carreaux."),("Étape 100",r"$4\times100=400$ ; $400+1=401$ carreaux. Autre contrôle : après les 5 carreaux initiaux, 99 ajouts de 4 donnent $99\times4=396$, puis $396+5=401$.")],"Étape 10 : 41 ; étape 100 : 401 carreaux."),
("Trouver le rang du motif","Retirer le centre puis partager entre les quatre branches.",[("Retrouver l'étape",r"$33-1=32$ carreaux hors du centre ; $32\div4=8$ par branche. Étape 8. Vérification : $4\times8=32$, puis $32+1=33$.")],"33 carreaux correspondent à l'étape 8.")
],["17 carreaux.","41 et 401 carreaux.","Étape 8."],"À l'étape 100, il y a 99 ajouts après l'étape 1, et le centre ne se compte qu'une fois.",'medium')
ex(4275,'Entraînement','Produire et tester un programme',r'''
Une machine applique un programme en **deux instructions** : multiplier l'entrée par un même entier, puis ajouter un même entier. Voici trois essais.

[IMAGE_1]
''',[
"Proposer un programme qui transforme 3 en 17, 5 en 27 et 8 en 42. Expliquer comment le trouver.",
"Vérifier les trois essais, puis calculer la sortie pour une entrée 20.",
"Inventer deux programmes différents de deux instructions qui transforment 4 en 23. Les tester, puis les comparer avec l'entrée 5."
],[
("Chercher le multiplicateur et le complément","Comparer deux entrées et leurs sorties, puis tester une proposition.",[("Trouver une règle",r"De 3 à 5, l'entrée augmente de $5-3=2$ ; la sortie augmente de $27-17=10$. Cela suggère $10\div2=5$ par unité d'entrée. Pour 3, $3\times5=15$ ; il manque $17-15=2$. Programme proposé : multiplier par 5 ; ajouter 2.")],"Multiplier par 5, puis ajouter 2."),
("Tester sur toutes les données","Une règle proposée doit convenir aux trois essais.",[("Trois vérifications",r"$3\times5=15$, $15+2=17$ ; $5\times5=25$, $25+2=27$ ; $8\times5=40$, $40+2=42$."),("Entrée 20",r"$20\times5=100$, puis $100+2=102$.\n\n[IMAGE_2]".replace(r'\n','\n'))],"Les trois essais sont vérifiés. Pour 20, la sortie est 102."),
("Plusieurs programmes pour une même entrée","Chercher deux produits proches de 23 et ajuster en une seconde instruction.",[("Deux exemples",r"Programme A : multiplier par 5 ; ajouter 3. Avec 4 : $4\times5=20$, $20+3=23$. Programme B : multiplier par 6 ; retirer 1. Avec 4 : $4\times6=24$, $24-1=23$."),("Un autre test",r"Avec 5 : A donne $5\times5=25$, puis $25+3=28$. B donne $5\times6=30$, puis $30-1=29$.")],"Deux programmes conviennent pour 4 mais ne donnent pas la même sortie pour 5 : 28 et 29.")
],["Multiplier par 5 puis ajouter 2.","Essais vérifiés ; 20 donne 102.","Exemples : ×5 puis +3 ; ×6 puis −1. Pour 5 : 28 et 29."],"Un seul essai commun ne prouve pas que deux programmes produisent toujours les mêmes résultats.",'medium')
ex(4278,'Problème','Représenter trois quantités inconnues',r'''
Un sachet contient **161 billes** rouges, vertes et bleues. Il y a **quatre fois autant de rouges que de vertes**. Il y a **11 bleues de plus que de vertes**. On cherche les trois quantités.

[IMAGE_1]

Les parts marquées « ? » sont toutes égales ; le schéma sert au raisonnement et n'est pas à l'échelle.
''',[
"Expliquer le schéma : combien de parts égales et quelle quantité supplémentaire composent le total ?",
"Calculer les nombres de billes vertes, rouges et bleues.",
"Vérifier le total et les deux relations de l'énoncé."
],[
("Prendre les vertes comme une part","Traduire chaque relation en parts de même valeur.",[("Six parts et un supplément","Vertes : une part. Rouges : quatre parts. Bleues : une part et 11 billes. On a donc quatre parts, une part et une part, soit six parts égales, plus 11 billes.")],"161 billes représentent six parts égales et 11 billes supplémentaires."),
("Retirer le supplément puis partager","Les six parts restantes ont toutes la même valeur.",[("Une part",r"$161-11=150$ ; $150\div6=25$ billes. C'est le nombre de vertes."),("Les deux autres couleurs",r"Rouges : $4\times25=100$. Bleues : $25+11=36$.\n\n[IMAGE_2]".replace(r'\n','\n'))],"25 vertes, 100 rouges et 36 bleues."),
("Revenir à toutes les conditions","Un résultat doit respecter les trois informations, pas seulement le total.",[("Total",r"$100+25+36=161$."),("Relations",r"$100=4\times25$ ; $36-25=11$. Les deux relations sont vérifiées.")],"Total 161, rouges quatre fois les vertes et bleues 11 de plus : tout est vérifié.")
],["Six parts égales et 11 billes.","25 vertes, 100 rouges, 36 bleues.","100 + 25 + 36 = 161 ; 100 = 4 × 25 ; 36 − 25 = 11."],"« Quatre fois autant » demande quatre parts, et non une part plus quatre billes.",'hard')
ex(4279,'Problème','Expliquer des régularités qui changent',r'''
Deux suites suivent les règles indiquées ci-dessous.

[IMAGE_1]
''',[
"Suite A : 50 ; 59 ; 56 ; 65 ; 62 ; 71. Continuer avec la règle « ajouter 9 puis retirer 3, en alternance » : donner les trois termes suivants.",
"Suite B : 7 ; 15 ; 31 ; 63. Vérifier la règle « doubler puis ajouter 1 », puis donner les trois termes suivants.",
"Pour B, une autre description dit : « ajouter 8, puis 16, puis 32, puis doubler chaque nouvel ajout ». La vérifier sur les trois termes suivants. Les deux descriptions donnent-elles les mêmes termes demandés ?"
],[
("Garder la prochaine opération","Le dernier passage de 62 à 71 était un ajout de 9 ; le suivant est donc un retrait de 3.",[("Trois étapes",r"$71-3=68$, puis $68+9=77$, puis $77-3=74$.")],"Suite A : 68 ; 77 ; 74."),
("Appliquer les deux opérations dans l'ordre","Doubler le dernier terme, puis ajouter 1.",[("Vérifier le début",r"$7\times2=14$, $14+1=15$ ; $15\times2=30$, $30+1=31$ ; $31\times2=62$, $62+1=63$."),("Poursuivre",r"$63\times2=126$, $126+1=127$ ; $127\times2=254$, $254+1=255$ ; $255\times2=510$, $510+1=511$.\n\n[IMAGE_2]".replace(r'\n','\n'))],"Suite B : 127 ; 255 ; 511."),
("Décrire les ajouts","Observer les différences successives et doubler chaque ajout.",[("Même continuation",r"Les premiers écarts sont $15-7=8$, $31-15=16$, $63-31=32$. Les ajouts suivants sont 64, 128 et 256. On a $63+64=127$, $127+128=255$, $255+256=511$."),("Comparer les descriptions","Les deux descriptions donnent ici les mêmes trois nombres. On a vérifié les passages demandés. Si aucune règle n'était précisée, les premiers termes ne suffiraient pas à imposer une seule continuation.")],"Oui : les deux descriptions donnent 127 ; 255 ; 511 pour les trois termes demandés.")
],["68 ; 77 ; 74.","127 ; 255 ; 511.","Ajouts 64,128,256 : mêmes termes ; pas de règle unique imposée par le seul début."],"Dans une alternance, noter l'opération à appliquer ensuite ; dans une règle composée, conserver l'ordre des deux actions.",'hard')
ex(4283,'Problème','Coder un aller et un retour avec obstacles',r'''
Les colonnes A à E vont de gauche à droite ; les lignes 1 à 5 vont de bas en haut. Le robot part de **B2 en regardant vers la droite de la page**. D2 et D3 sont des obstacles interdits. Il doit passer par C4.

[IMAGE_1]

Une instruction « avancer de 2 » fait parcourir deux cases successives. Tourner se fait sur place.
''',[
"Exécuter : avancer de 1 ; quart de tour à gauche ; avancer de 2 ; quart de tour à droite ; avancer de 2. Donner les positions intermédiaires, l'arrivée et l'orientation finale.",
"Depuis cette arrivée et cette orientation, produire un programme de retour en B2 passant par C4 et évitant les obstacles. Utiliser un demi-tour au début et vérifier les étapes.",
"On revient à l'arrivée de l'aller, orienté vers la droite de la page. Exécuter seulement : quart de tour à gauche ; reculer de 1. Donner position et orientation finales."
],[
("Suivre position et orientation","Après chaque déplacement ou rotation, mettre à jour les deux informations.",[("L'aller","B2 vers la droite : avancer de 1 mène en C2. Quart de tour à gauche : vers le haut, toujours C2. Avancer de 2 : C3 puis C4. Quart de tour à droite : vers la droite, toujours C4. Avancer de 2 : D4 puis E4. Aucun obstacle n'est traversé.\n\n[IMAGE_2]")],"Arrivée en E4, regard vers la droite de la page, passage par C4."),
("Produire le retour","Faire face au trajet de retour puis décrire chaque tronçon.",[("Un programme possible","Demi-tour ; avancer de 2 ; quart de tour à gauche ; avancer de 2 ; quart de tour à droite ; avancer de 1."),("Vérifier","E4 vers la droite → demi-tour, vers la gauche. Avancer de 2 : D4 puis C4. Tourner à gauche quand on regarde à gauche oriente vers le bas. Avancer de 2 : C3 puis C2. Tourner à droite quand on regarde vers le bas oriente vers la gauche. Avancer de 1 : B2. D2 et D3 sont évités.")],"Retour en B2 en regardant vers la gauche, via C4 et C2, sans obstacle."),
("Reculer sans changer de regard","Tourner modifie l'orientation ; reculer modifie la position en sens contraire du regard.",[("Deux instructions","Depuis E4 vers la droite, quart de tour à gauche : E4 vers le haut. Reculer de 1 : E3, toujours vers le haut.\n\n[IMAGE_3]")],"Position E3, regard vers le haut de la page.")
],["B2 → C2 → C4 → E4, regard final à droite.","Demi-tour ; avancer 2 ; gauche ; avancer 2 ; droite ; avancer 1 : B2 vers la gauche.","E3, regard vers le haut."],"Tourner à gauche dépend du regard du robot ; reculer ne le fait pas tourner.",'hard')
ex(4282,'Synthèse','Préparer une commande avec un budget',r'''
Un lot coûte **2 €** et les frais fixes d'une commande sont **5 €**, quel que soit le nombre de lots. Le nombre de lots est un entier positif. On ne commande qu'une fois.

[IMAGE_1]
''',[
"Produire un programme de calcul de trois instructions au plus qui donne le prix à partir du nombre de lots. L'exécuter pour 12 lots.",
"Une commande coûte 45 €. Retrouver le nombre de lots et vérifier.",
"Avec un budget de 50 €, combien de lots peut-on commander au maximum ? Vérifier que le lot suivant dépasse le budget. Le programme « ajouter 3 ; multiplier par 2 ; retirer 1 » donne-t-il aussi le bon prix pour ce maximum ?"
],[
("Séparer prix des lots et frais fixes","Les frais fixes sont ajoutés une seule fois.",[("Programme et test",r"Multiplier par 2 ; ajouter 5. Pour 12 lots : $12\times2=24$ €, puis $24+5=29$ €.\n\n[IMAGE_2]".replace(r'\n','\n'))],"Programme : multiplier par 2 puis ajouter 5. Douze lots coûtent 29 €."),
("Remonter le prix","Retirer d'abord les frais, puis partager par le prix d'un lot.",[("Nombre de lots",r"$45-5=40$ € pour les lots ; $40\div2=20$ lots."),("Vérification",r"$20\times2=40$ €, puis $40+5=45$ €.")],"La commande de 45 € contient 20 lots."),
("Respecter le budget et le nombre entier","Chercher combien de lots entiers peuvent être payés après les frais.",[("Maximum",r"$50-5=45$ € pour les lots. Or $22\times2=44$ et $23\times2=46$. Donc 22 lots coûtent $44+5=49$ €, tandis que 23 coûtent $46+5=51$ €, au-delà du budget."),("Tester le programme de trois instructions",r"Avec 22 : $22+3=25$, puis $25\times2=50$, puis $50-1=49$ €. Il donne aussi le bon prix pour 22 lots.")],"Maximum : 22 lots pour 49 €. Vingt-trois lots coûtent 51 €. Le programme proposé donne bien 49 € pour 22.")
],["×2 puis +5 ; 12 lots coûtent 29 €.","20 lots, vérifiés par 40 + 5 = 45 €.","22 lots : 49 € ; 23 : 51 €. Programme proposé avec 22 : 25,50,49."],"Les frais fixes ne sont pas multipliés par le nombre de lots ; un budget ne permet pas d'acheter une fraction de lot.",'hard')
save('exercices.txt','\n===\n\n'.join(EX))
kept={4263,4264,4265,4267,4273,4275,4278,4279,4283,4282}
meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'))
save('exercices_retires.txt','\n'.join(f"{e['id']} # Variante remplacée par dix tâches distinctes couvrant égalités, symboles, suites, motifs, programmes et déplacements." for e in meta['exercices'] if e['id'] not in kept))
print('311 : cours, fiche, dix exercices et trente questions rédigés.')
