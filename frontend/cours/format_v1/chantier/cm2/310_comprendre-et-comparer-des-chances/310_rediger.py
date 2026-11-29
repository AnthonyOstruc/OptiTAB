# -*- coding: utf-8 -*-
"""Chances au CM2, rédaction originale, opérations locales seulement."""
from pathlib import Path
import json
D=Path(__file__).resolve().parent
def save(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf8')
save('cours_311.txt',r'''
Titre: Comprendre et comparer des chances

<!-- optitab:1 -->
::: objectifs
- Lister les résultats possibles et ceux qui vérifient une condition.
- Dire « a chances sur b » quand les résultats ont les mêmes chances.
- Comparer des chances, notamment à une chance sur deux.
- Comprendre l'indépendance et recenser une expérience en deux étapes.
:::

## I. Ce qui peut arriver

On lance un dé classique : on ne peut pas annoncer avec certitude le prochain numéro. Mais on peut lister **1, 2, 3, 4, 5 et 6** : tous les résultats possibles sont connus.

::: definition Les mots du hasard
Une **expérience aléatoire** a un résultat qu'on ne connaît pas avec certitude à l'avance. Une **issue** est un résultat possible. Un **évènement** est une condition : par exemple « obtenir un nombre pair ». Les issues **favorables** sont celles qui vérifient cette condition.
:::

[IMAGE_3]

::: exemple Possible, impossible, certain
« Obtenir un pair » est réalisé par 2, 4 ou 6 : c'est possible sans être certain. « Obtenir 8 » est impossible : aucune face ne porte 8. « Obtenir un nombre de 1 à 6 » est certain : toutes les faces conviennent.
:::

## II. Des issues qui ont les mêmes chances

::: definition Équiprobables
Des issues sont **équiprobables** si chacune a la même chance de se produire. On suppose un dé ou une pièce équilibrés, des cartes bien mélangées, ou des jetons identiques au toucher tirés sans regarder. On vérifie ces conditions avant de compter.
:::

[IMAGE_1]

::: exemple Une roue régulière
Sur cette roue équilibrée, les quatre secteurs sont superposables. Chaque numéro a **1 chance sur 4**. « Obtenir un pair » retient les numéros 2 et 4 : **2 chances sur 4**, soit une chance sur deux.
:::

::: methode Dire « a chances sur b »
1. Choisir les issues élémentaires qui ont les mêmes chances.
2. Compter **b issues au total**.
3. Lister et compter **a issues favorables**.
4. Dire « a chances sur b », en expliquant ce qu'on cherche.
:::

[IMAGE_4]

::: exemple Compter les jetons, pas les couleurs
Le sac contient 2 jetons rouges, 3 verts et 5 bleus, identiques au toucher. Total : $2+3+5=10$. Chaque **jeton** a la même chance d'être tiré ; les **couleurs** n'ont pas les mêmes chances. Rouge : 2 chances sur 10 ; vert : 3 sur 10 ; bleu : 5 sur 10.
:::

::: attention
Trois couleurs ne donnent pas automatiquement une chance sur trois par couleur. De même, trois secteurs de tailles différentes ne donnent pas une chance sur trois par secteur. Il faut des issues de mêmes chances.
:::

## III. Comparer les chances

::: methode Un même total
Sur le même total d'issues, plus il y a d'issues favorables, plus l'évènement est probable. Sur 10 jetons, 5 chances sur 10 dépassent 3 chances sur 10.
:::

::: methode Comparer à une chance sur deux
Comparer le nombre favorable à la **moitié du total**. Sur 10 issues, la moitié vaut 5 : 3 chances sur 10 sont moins qu'une chance sur deux ; 5 sur 10 sont égales à une chance sur deux ; 7 sur 10 sont plus qu'une chance sur deux.
:::

::: exemple Quand les totaux diffèrent
3 jetons rouges parmi 6 donnent une chance sur deux. 4 rouges parmi 10 donnent moins d'une chance sur deux, car la moitié de 10 vaut 5. Le sac qui contient 4 rouges n'est donc pas le meilleur : le total compte aussi.
:::

::: retenir Aucune issue, ou toutes les issues
Impossible : **0 chance sur b**. Certain : **b chances sur b**. Un évènement et son contraire se partagent toutes les issues : avec le dé, « obtenir 6 » a 1 chance sur 6 et « ne pas obtenir 6 » en a 5 sur 6.
:::

## IV. La pièce n'a pas de mémoire

::: propriete Répéter dans les mêmes conditions
Pour les lancers successifs d'une pièce équilibrée, le résultat précédent ne change pas les chances du suivant : à chaque nouveau lancer, **pile a une chance sur deux et face a une chance sur deux**. C'est l'indépendance des lancers.
:::

[IMAGE_5]

::: attention
Après trois piles, face n'est pas « obligé de rattraper ». Une chance sur deux ne garantit pas une alternance ni exactement cinq piles sur dix lancers. Les chances décrivent les résultats possibles ; elles n'annoncent pas le prochain résultat.
:::

::: remarque Garder les mêmes conditions
Pour répéter un tirage dans un sac sans changer les chances, remettre le jeton puis mélanger. Sans remise, le contenu change : on ne peut plus reprendre automatiquement le même compte au tirage suivant.
:::

## V. Deux étapes : garder l'ordre

On lance deux fois une pièce équilibrée. P signifie pile et F signifie face.

[IMAGE_2]

::: methode Avec un arbre
À partir de chaque premier résultat, tracer **tous** les résultats du second lancer. Chaque chemin donne un couple ordonné. P puis F et F puis P sont deux chemins différents. Les quatre chemins ont ici les mêmes chances.
:::

::: exemple Exactement une fois pile
Les issues sont (P ; P), (P ; F), (F ; P) et (F ; F). Chacune a 1 chance sur 4. Exactement un pile : (P ; F) et (F ; P), donc **2 chances sur 4**. Au moins un pile ajoute (P ; P), donc **3 chances sur 4**.
:::

## VI. Un tableau pour ne rien oublier

On tourne deux fois une roue à quatre secteurs égaux. Le premier numéro donne la ligne, le second donne la colonne.

[IMAGE_6]

::: exemple Chaque case est une issue
Il y a $4\times4=16$ couples équiprobables. (2 ; 3) signifie 2 **au premier tour**, puis 3 **au second** : 1 chance sur 16. Les couples (1 ; 4), (2 ; 3), (3 ; 2) et (4 ; 1) donnent une somme de 5 : 4 chances sur 16.
:::

::: attention
Les sommes ne sont pas toutes équiprobables : la somme 2 vient seulement de (1 ; 1), alors que la somme 5 vient de quatre couples. On compte les couples de mêmes chances, pas seulement les différentes sommes.
:::

::: retenir
**Préciser les conditions → lister les issues de mêmes chances → sélectionner les favorables → compter → comparer.** Pour deux étapes : arbre ou tableau, sans oublier l'ordre. On exprime ici les probabilités en mots, « a chances sur b », sans calcul décimal ni pourcentage.
:::
''')
save('fiche_249.txt',r'''
Titre: Comprendre et comparer des chances

<!-- optitab:1 -->
::: retenir Les mots
**Issue** : résultat possible. **Évènement** : condition à vérifier. **Favorable** : qui vérifie cette condition. **Équiprobables** : qui ont les mêmes chances.
:::

::: methode Compter des chances
Vérifier les conditions : dé ou pièce équilibrés, cartes mélangées, jetons identiques tirés sans regarder. Lister les issues de mêmes chances. Compter les favorables, puis le total : **a chances sur b**.
Impossible : 0 sur b. Certain : b sur b.
:::

::: methode Comparer
- Même total : comparer les nombres favorables.
- Avec une chance sur deux : comparer le nombre favorable à la moitié du total.
- Totaux différents : ne pas regarder seulement le nombre d'objets favorables ; ramener à un même total ou comparer à la moitié quand cela suffit.
:::

::: retenir Deux étapes
Faire un arbre ou un tableau. Garder l'ordre : (P ; F) est différent de (F ; P). Deux lancers d'une pièce donnent quatre couples équiprobables ; deux tours d'une roue à quatre secteurs égaux en donnent seize.
:::

::: attention
Les résultats précédents ne modifient pas les chances d'un nouveau lancer indépendant. Une chance sur deux n'impose pas une alternance. Des couleurs en nombres différents ou des secteurs de tailles différentes ne sont pas équiprobables. Sans remise, le contenu d'un sac change.
:::
''')
EX=[]
def ex(i,typ,title,intro,questions,answers,solutions,error,diff):
 t=f'=== {typ} - {title}\nId: {i}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{intro.strip()}\n\n'
 t+='\n'.join(f'{k}. {q}' for k,q in enumerate(questions,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for k,(head,meth,steps,res) in enumerate(answers,1):
  t+=f'\n## Question {k} : {head}\n\n::: methode\n{meth}\n:::\n'
  for h,b in steps:t+=f'\n::: etape {h}\n{b}\n:::\n'
  t+=f'\n::: resultat\n{res}\n:::\n'
 t+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
 t+='\n'.join(f'{k}. {s}' for k,s in enumerate(solutions,1))+'\n';EX.append(t)
ex(4242,'Découverte','Lister avant de compter avec un dé',r'''
On lance un dé classique **équilibré**, numéroté de 1 à 6.

[IMAGE_1]
''',[
"Lister toutes les issues. Pourquoi ont-elles les mêmes chances ?",
"Lister les issues favorables pour obtenir un nombre pair, un multiple de 3, puis un diviseur de 10. Donner chaque compte de chances.",
"Obtenir un nombre de 1 à 6 est-il certain ? Obtenir 8 est-il possible ? Donner les deux comptes."
],[
("Toutes les issues","Relever les six numéros du dé équilibré.",[("Six résultats","Les issues sont 1, 2, 3, 4, 5 et 6. Le dé est équilibré : chacune des six faces a la même chance d'être obtenue.")],"Six issues équiprobables : 1, 2, 3, 4, 5, 6."),
("Trois conditions différentes","Tester chacun des six nombres, sans ajouter de nombre absent du dé.",[("Faire les listes","Pairs : 2, 4, 6, soit 3 chances sur 6. Multiples de 3 : 3 et 6, soit 2 chances sur 6. Diviseurs de 10 présents sur le dé : 1, 2 et 5, soit 3 chances sur 6.\n\n[IMAGE_2]")],"Pair : 3 sur 6 ; multiple de 3 : 2 sur 6 ; diviseur de 10 : 3 sur 6."),
("Certain ou impossible","Chercher si toutes les issues ou aucune vérifient la condition.",[("Les deux extrêmes","Les six numéros sont entre 1 et 6 : 6 chances sur 6, certain. Aucune face ne porte 8 : 0 chance sur 6, impossible.")],"De 1 à 6 : certain, 6 sur 6. Obtenir 8 : impossible, 0 sur 6.")
],["1, 2, 3, 4, 5, 6, mêmes chances.","Pairs 2,4,6 ; multiples de 3 : 3,6 ; diviseurs de 10 : 1,2,5.","Certain : 6 sur 6 ; impossible : 0 sur 6."],"10 est un diviseur de 10, mais ce n'est pas une issue de ce dé.",'easy')
ex(4243,'Découverte','Les jetons n’ont pas les mêmes couleurs',r'''
Un sac contient 2 jetons rouges (R), 3 verts (V) et 5 bleus (B). Tous ont même forme, même masse et même taille. On mélange et on tire un jeton sans regarder.

[IMAGE_1]
''',[
"Combien de jetons y a-t-il ? Qu'est-ce qui a la même chance : chaque jeton ou chaque couleur ?",
"Donner les chances d'obtenir rouge, vert et bleu.",
"Comparer « bleu » et « pas bleu ». Ont-ils moins, autant ou plus d'une chance sur deux de se produire ?"
],[
("Choisir les issues équiprobables","Compter les objets physiques tirés au hasard.",[("Total",r"$2+3+5=10$ jetons. Chacun peut être tiré avec la même chance. Les couleurs regroupent des nombres de jetons différents.")],"10 jetons équiprobables ; les trois couleurs ne sont pas équiprobables."),
("Compter les favorables","Garder 10 comme total pour chaque couleur.",[("Trois comptes","Rouge : 2 jetons sur 10. Vert : 3 sur 10. Bleu : 5 sur 10.\n\n[IMAGE_2]")],"Rouge : 2 chances sur 10 ; vert : 3 sur 10 ; bleu : 5 sur 10."),
("Un évènement et son contraire","Compter aussi les jetons qui ne sont pas bleus.",[("Comparer à la moitié",r"Pas bleu : $2+3=5$ jetons. La moitié de 10 vaut $10\div2=5$ ; les deux évènements ont chacun 5 chances sur 10.")],"Autant de chances : bleu et pas bleu ont chacun une chance sur deux.")
],["10 jetons ; chaque jeton a la même chance.","Rouge 2 sur 10, vert 3 sur 10, bleu 5 sur 10.","Bleu 5 sur 10, pas bleu 5 sur 10 : une chance sur deux chacun."],"Trois couleurs ne signifient pas une chance sur trois pour chacune.",'easy')
ex(4246,'Découverte','Vérifier les secteurs avant de compter',r'''
Les deux roues tournent sans favoriser une direction. La roue A comporte quatre secteurs égaux. La roue B comporte une moitié et deux quarts. Un numéro est associé à chaque secteur.

[IMAGE_1]
''',[
"Sur A, lister les numéros possibles et donner les chances d'obtenir le numéro 2.",
"Sur B, Lina dit : « Il y a trois numéros, donc une chance sur trois pour chacun. » Expliquer son erreur.",
"Partager mentalement le grand secteur de B en deux quarts égaux. Donner les chances de chaque numéro en comptant les quatre quarts."
],[
("Des secteurs superposables","Sur A, les quatre secteurs ont même taille et mêmes chances.",[("Lister","A peut donner 1, 2, 3 ou 4. Le numéro 2 occupe un seul des quatre secteurs égaux.")],"Sur A, obtenir 2 a 1 chance sur 4."),
("Repérer des tailles différentes","Comparer les secteurs de B, et pas seulement le nombre de numéros.",[("Moitié et quarts","Le secteur 1 de B occupe une moitié ; chacun des secteurs 2 et 3 occupe un quart. Le 1 occupe deux fois plus de place : les trois numéros ne sont pas équiprobables.")],"Lina a tort : le numéro 1 a davantage de chances que 2 ou 3."),
("Compter avec quatre parts égales","Utiliser le quart comme issue élémentaire équiprobable.",[("Décomposer","La moitié du numéro 1 contient deux quarts. Le numéro 2 contient un quart, et le numéro 3 un quart.\n\n[IMAGE_2]")],"Sur B : numéro 1, 2 chances sur 4 ; numéros 2 et 3, 1 chance sur 4 chacun.")
],["1,2,3,4 ; numéro 2 : 1 sur 4.","Tailles différentes : pas les mêmes chances.","Sur B : 1 vaut 2 sur 4 ; 2 et 3 valent chacun 1 sur 4."],"La règle du comptage direct s'applique à des issues de mêmes chances, pas à des secteurs quelconques.",'easy')
ex(4249,'Entraînement','Trier les cartes favorables',r'''
On tire au hasard une carte d'un jeu de **52 cartes**, bien mélangé, sans joker. Il contient quatre familles : cœur et carreau sont rouges ; pique et trèfle sont noirs. Chaque famille possède les 13 rangs : **as, 2, 3, 4, 5, 6, 7, 8, 9, 10, valet, dame, roi**. Une **figure** est un valet, une dame ou un roi.

[IMAGE_1]
''',[
"Lister les quatre rois, puis toutes les figures en les organisant par famille. Donner les deux comptes de chances.",
"Lister les as rouges, puis les cartes correspondant à « le neuf de trèfle ». Donner les deux comptes de chances.",
"Comparer les chances d'obtenir un pique et celles d'obtenir un as. Comparer chacune à une chance sur deux."
],[
("Lister sans oubli","Prendre les rangs demandés dans chacune des quatre familles.",[("Rois","Roi de cœur, roi de carreau, roi de pique, roi de trèfle : 4 cartes, donc 4 chances sur 52."),("Figures",r"Valet, dame, roi de cœur ; valet, dame, roi de carreau ; valet, dame, roi de pique ; valet, dame, roi de trèfle. Cela fait 3 figures par famille, soit $3\times4=12$ cartes et 12 chances sur 52.")],"Rois : 4 sur 52. Figures : 12 sur 52."),
("Croiser rang et famille","Garder seulement les cartes qui vérifient toute la description.",[("Deux listes","As rouges : as de cœur et as de carreau, donc 2 chances sur 52. Neuf de trèfle : une seule carte, donc 1 chance sur 52.\n\n[IMAGE_2]")],"As rouge : 2 chances sur 52 ; neuf de trèfle : 1 chance sur 52."),
("Comparer sur le même total","Compter une famille entière puis un rang dans les quatre familles.",[("Piques et as","Il y a 13 piques et 4 as : 13 chances sur 52 contre 4 chances sur 52. Le pique est plus probable."),("La moitié",r"$52\div2=26$. Les nombres favorables 13 et 4 sont tous deux inférieurs à 26.")],"Pique est plus probable qu'as ; les deux ont moins d'une chance sur deux.")
],["4 rois, 12 figures : 4 et 12 chances sur 52.","As cœur et carreau : 2 sur 52 ; neuf trèfle : 1 sur 52.","Pique 13 sur 52 dépasse as 4 sur 52 ; les deux sont sous la moitié."],"L'as n'est pas une figure : seules les cartes valet, dame et roi le sont dans cet exercice.",'medium')
ex(4255,'Entraînement','Comparer deux sacs de tailles différentes',r'''
Chaque tirage se fait sans regarder, après mélange, parmi des jetons identiques au toucher. Le sac A contient **3 rouges et 3 bleus**. Le sac B contient **4 rouges et 6 bleus**. On veut obtenir rouge.

[IMAGE_1]
''',[
"Donner le total et les chances de rouge pour chaque sac.",
"Comparer chaque compte à une chance sur deux. Quel sac offre le plus de chances de rouge ?",
"Comment vérifier la comparaison en exprimant les deux comptes sur 30 issues ? Répondre à « quatre rouges, c'est forcément mieux que trois »."
],[
("Compter aussi le total","Les favorables sont les rouges ; le total réunit rouges et bleus.",[("Deux sacs",r"A : $3+3=6$, donc 3 chances sur 6. B : $4+6=10$, donc 4 chances sur 10.")],"A : 3 sur 6. B : 4 sur 10."),
("Utiliser la moitié","Comparer au même repère : une chance sur deux.",[("Comparer",r"A : la moitié de 6 est 3, donc exactement une chance sur deux. B : la moitié de 10 est 5 ; 4 est inférieur à 5, donc moins d'une chance sur deux.")],"Le sac A offre davantage de chances de rouge."),
("Mettre sur un même total","Multiplier de la même façon le favorable et le total d'un compte.",[("Trente issues",r"A : cinq groupes identiques donnent $3\times5=15$ favorables sur $6\times5=30$. B : trois groupes donnent $4\times3=12$ favorables sur $10\times3=30$. On compare 15 à 12.\n\n[IMAGE_2]".replace(r'\n','\n'))],"15 chances sur 30 dépassent 12 chances sur 30. Le nombre de rouges seul ne suffit pas.")
],["A 3 sur 6 ; B 4 sur 10.","A : une chance sur deux ; B : moins ; choisir A.","A 15 sur 30, B 12 sur 30 : le total compte aussi."],"Comparer 3 et 4 sans examiner les totaux 6 et 10 conduit au mauvais choix.",'medium')
ex(4251,'Entraînement','La pièce ne doit rien rattraper',r'''
Une même pièce équilibrée a donné **pile, pile, pile** lors de trois lancers. On la lance encore dans les mêmes conditions.

[IMAGE_1]

Mila dit : « Face a plus de chances maintenant, pour rattraper les piles. »
''',[
"Au quatrième lancer, quels résultats sont possibles ? Donner les chances de chacun.",
"Mila a-t-elle raison ? Expliquer le rôle des trois premiers résultats.",
"Une chance sur deux garantit-elle exactement cinq piles sur dix lancers ? Et que faut-il faire lors de tirages répétés dans un sac pour garder le même contenu ?"
],[
("Un nouveau lancer","Les conditions du lancer et l'équilibre de la pièce sont inchangés.",[("Deux possibilités","Pile et face restent les deux issues équiprobables. Chacune a 1 chance sur 2.\n\n[IMAGE_2]")],"Pile : 1 chance sur 2 ; face : 1 chance sur 2."),
("Comprendre l'indépendance","Les résultats passés n'agissent pas sur le prochain lancer.",[("Corriger l'affirmation","Mila a tort : la pièce n'a pas de mémoire et ne doit rien rattraper. Trois piles n'empêchent ni un quatrième pile ni une face.")],"Les trois premiers lancers ne changent pas les chances du quatrième."),
("Distinguer chance et résultat imposé","Une chance ne fixe pas le nombre exact de succès dans une petite série.",[("Dix lancers","Il peut y avoir cinq piles, mais aussi un autre nombre : ce n'est pas une garantie."),("Le sac","Remettre le jeton tiré et mélanger avant de recommencer. Sans remise, le contenu change ; les mêmes chances ne peuvent pas être reprises automatiquement.")],"Pas de garantie de cinq piles. Pour un sac : remise et mélange gardent le contenu identique.")
],["Pile et face : 1 sur 2 chacun.","Non : résultats précédents sans effet.","Non ; dans le sac, remettre et mélanger."],"Une chance sur deux ne signifie ni alternance obligatoire ni rattrapage.",'medium')
ex(4252,'Problème','Compléter l’arbre de deux lancers',r'''
On lance deux fois de suite une pièce équilibrée. P signifie pile et F signifie face. Les deux lancers sont indépendants.

[IMAGE_1]
''',[
"Reproduire et compléter l'arbre. Lister les couples dans l'ordre des lancers. Pourquoi (P ; F) et (F ; P) sont-ils différents ?",
"Donner les chances d'obtenir exactement un pile, puis au moins un pile.",
"Donner les chances d'obtenir deux résultats identiques. Comparer cet évènement à « exactement un pile »."
],[
("Recenser chaque chemin","Après chaque premier résultat, conserver les deux possibilités du second.",[("Quatre couples","(P ; P), (P ; F), (F ; P), (F ; F) : quatre issues équiprobables. (P ; F) commence par pile ; (F ; P) commence par face : ce ne sont pas les mêmes chemins.\n\n[IMAGE_2]")],"Quatre couples ordonnés, chacun avec 1 chance sur 4."),
("Lire exactement et au moins","Sélectionner les couples qui vérifient chaque condition.",[("Exactement un pile","(P ; F) et (F ; P) conviennent : 2 chances sur 4."),("Au moins un pile","On garde aussi (P ; P). Trois couples conviennent : 3 chances sur 4.")],"Exactement un pile : 2 sur 4. Au moins un pile : 3 sur 4."),
("Deux résultats identiques","Chercher les couples dont les deux lettres sont les mêmes.",[("Comparer","(P ; P) et (F ; F) : 2 chances sur 4. Exactement un pile a aussi 2 chances sur 4.")],"Même chance : 2 sur 4, soit une chance sur deux, pour chacun des deux évènements.")
],["PP, PF, FP, FF ; l'ordre distingue PF et FP.","Exactement un P : 2 sur 4 ; au moins un P : 3 sur 4.","PP ou FF : 2 sur 4 ; égalité avec exactement un P."],"« Au moins un » inclut deux piles ; « exactement un » les exclut.",'hard')
ex(4254,'Problème','Recenser deux tours de roue dans un tableau',r'''
On tourne deux fois, indépendamment, la même roue équilibrée à quatre secteurs égaux numérotés 1, 2, 3, 4. La ligne donne le premier tour, la colonne le second.

[IMAGE_1]
''',[
"Reproduire le tableau et compléter les seize couples ordonnés. Donner les chances d'obtenir 2 puis 3.",
"Lister les couples qui donnent une somme de 5 et donner les chances de cet évènement.",
"Les sommes de 2 à 8 ont-elles toutes les mêmes chances ? Comparer les sommes 2 et 5."
],[
("Une case par couple","Pour chaque ligne, faire varier le second numéro de 1 à 4.",[("Remplir le tableau",r"Il y a $4\times4=16$ cases. La case ligne 2, colonne 3 est le couple (2 ; 3).\n\n[IMAGE_2]".replace(r'\n','\n'))],"16 couples équiprobables ; obtenir (2 ; 3) a 1 chance sur 16."),
("Choisir la somme 5","Pour chaque premier numéro, chercher le second qui complète jusqu'à 5.",[("Quatre couples","(1 ; 4), (2 ; 3), (3 ; 2), (4 ; 1) : quatre cases parmi seize.")],"La somme 5 a 4 chances sur 16."),
("Comparer des nombres de couples","Les couples ont les mêmes chances ; les sommes regroupent des nombres de couples différents.",[("Somme 2 ou 5","La somme 2 vient seulement de (1 ; 1) : 1 chance sur 16. La somme 5 vient de quatre couples : 4 chances sur 16.")],"Non : la somme 5 est plus probable que la somme 2.")
],["16 couples ; (2 ; 3) : 1 sur 16.","(1;4), (2;3), (3;2), (4;1) : 4 sur 16.","Non : somme 2, 1 sur 16 ; somme 5, 4 sur 16."],"Ne pas compter les sept sommes comme sept issues équiprobables.",'hard')
ex(4257,'Problème','Fabriquer puis modifier un sac',r'''
Huit jetons sont identiques au toucher. On peut colorier chaque jeton en vert (V) ou en bleu (B). On tire ensuite un jeton sans regarder, après mélange. On veut d'abord **3 chances sur 8 d'obtenir vert**.

[IMAGE_1]
''',[
"Proposer un coloriage des huit jetons qui respecte la demande, et expliquer les conditions du tirage.",
"Donner les chances d'obtenir bleu. Vert est-il plus ou moins probable qu'une chance sur deux ?",
"Recolorier le moins de jetons possible pour que vert ait exactement une chance sur deux. Expliquer pourquoi zéro changement ne suffit pas."
],[
("Construire les issues favorables","Il faut trois verts parmi huit jetons de mêmes chances.",[("Un exemple","Colorier 3 jetons en vert et 5 en bleu. L'ordre des couleurs dans le dessin ne change pas le tirage ; les jetons sont mélangés et tirés sans regarder.\n\n[IMAGE_2]")],"3 verts et 5 bleus donnent 3 chances sur 8 d'obtenir vert."),
("Comparer à la moitié","Les bleus sont les jetons non verts.",[("Deux comptes",r"$8-3=5$ bleus : 5 chances sur 8. La moitié de 8 vaut $8\div2=4$ ; 3 est inférieur à 4.")],"Bleu : 5 chances sur 8. Vert a moins d'une chance sur deux."),
("Modifier le minimum","Une chance sur deux demande la moitié des huit jetons en vert.",[("Quatre verts",r"Il faut 4 verts. Recolorier un seul bleu en vert fait passer de 3 à 4 verts : $4+4=8$. Sans changement, il reste 3 verts, donc la demande n'est pas respectée.")],"Un seul changement suffit et est nécessaire : un bleu devient vert.")
],["Exemple : V,V,V,B,B,B,B,B, tirage au hasard.","Bleu 5 sur 8 ; vert sous la moitié.","Recolorier un bleu en vert : 4 verts, 4 bleus."],"Les jetons doivent rester identiques au toucher : on ne doit pas reconnaître les verts sans les voir.",'hard')
ex(4262,'Synthèse','Comparer et rééquilibrer deux jeux',r'''
Deux jeux fictifs sont proposés, sans argent.

**Jeu A** : tirer sans regarder un jeton d'un sac mélangé contenant 3 jetons verts et 5 bleus, identiques au toucher. Vert fait gagner.

**Jeu B** : tourner deux fois indépendamment une roue équilibrée à quatre secteurs égaux numérotés 1 à 4. La somme 5 fait gagner.

[IMAGE_1]
''',[
"Donner les chances de gagner à A et à B en justifiant les issues favorables.",
"Quel jeu donne le plus de chances de gagner ? Expliquer en exprimant les deux comptes sur 16.",
"On garde les seize couples possibles du jeu B. Ajouter le moins de couples gagnants possible, sans retirer les anciens, pour donner à B les mêmes chances que A. Proposer ces couples et vérifier."
],[
("Compter dans chaque expérience","A compte des jetons ; B compte des couples ordonnés.",[("Jeu A",r"$3+5=8$ jetons, dont 3 verts : 3 chances sur 8."),("Jeu B","Les quatre couples (1 ; 4), (2 ; 3), (3 ; 2), (4 ; 1) gagnent parmi 16 : 4 chances sur 16.")],"A : 3 sur 8. B : 4 sur 16."),
("Comparer à total égal","Deux copies du compte de A donnent un total de seize.",[("Même total",r"$3\times2=6$ et $8\times2=16$. A correspond à 6 chances sur 16, contre 4 sur 16 pour B. Comme 6 dépasse 4, A est plus favorable.")],"Le jeu A offre davantage de chances de gagner."),
("Construire une règle de même chance","B doit avoir six cases gagnantes au lieu de quatre.",[("Deux nouvelles cases",r"$6-4=2$ : il faut ajouter deux couples. Par exemple (1 ; 1) et (4 ; 4), qui ne donnaient pas une somme de 5.\n\n[IMAGE_2]".replace(r'\n','\n')),("Vérifier","Les quatre anciens couples et les deux nouveaux font six couples différents parmi seize. On obtient 6 chances sur 16, autant que A. Un seul ajout ne donnerait que 5 sur 16.")],"Ajouter deux couples, par exemple (1 ; 1) et (4 ; 4) : 6 chances sur 16, comme A.")
],["A 3 sur 8 ; B 4 sur 16.","A : 6 sur 16 dépasse 4 sur 16.","Ajouter deux couples distincts non gagnants, par exemple (1;1) et (4;4)."],"Ajouter une règle ne doit pas compter deux fois un couple qui était déjà gagnant.",'hard')
save('exercices.txt','\n===\n\n'.join(EX))
kept={4242,4243,4246,4249,4255,4251,4252,4254,4257,4262}
meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'))
save('exercices_retires.txt','\n'.join(f"{e['id']} # Variante remplacée par dix tâches distinctes : issues, équiprobabilité, comparaison, indépendance, arbre, tableau et création de règle." for e in meta['exercices'] if e['id'] not in kept))
print('310 : cours, fiche, dix exercices et trente questions rédigés.')
