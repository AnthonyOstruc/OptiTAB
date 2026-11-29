# -*- coding: utf-8 -*-
"""Rédaction locale : calcul entier CM1, raisonnement et contrôles."""
from pathlib import Path
import re
D=Path(__file__).resolve().parent
def save(name,t):
 t=re.sub(r'(?<=\d) (?=\d{3}(?:\D|$))','\u00a0',t.strip()+'\n')
 (D/name).write_text(t,encoding='utf8')
save('cours_314.txt',r'''
Titre: Additionner et soustraire

<!-- optitab:1 -->
::: objectifs
- Choisir une addition ou une soustraction selon ce que l'on cherche.
- Calculer de tête ou en colonnes, en comprenant les retenues et les échanges.
- Estimer, vérifier et résoudre des problèmes en une, deux ou trois étapes.
:::

## I. Réunir, compléter, comparer

Une réserve contient 360 jetons, dont 134 rouges. Les autres sont bleus. Le total est connu ; on cherche une partie : $360-134=226$. Le contrôle $134+226=360$ reconstitue le tout.

[IMAGE_1]

::: definition Les mots des opérations
Une **addition** réunit des parties ou traduit un ajout. Les nombres ajoutés sont les **termes** ; le résultat est la **somme**. Une **soustraction** permet de trouver un reste, une partie manquante ou un écart ; son résultat est une **différence**.
:::

::: propriete Des liens utiles
$8+7=15$, donc $15-8=7$ et $15-7=8$. Une addition permet de vérifier une soustraction. On peut changer l'ordre des termes d'une addition, mais pas celui des deux nombres d'une soustraction : ici, on retire une quantité plus petite à une quantité plus grande ou égale.
:::

## II. Poser une addition

::: methode Les mêmes rangs dans la même colonne
Aligner les unités, les dizaines, les centaines, puis les milliers. Dans les tableaux : U = unités, D = dizaines, C = centaines, M = milliers et DM = dizaines de mille. Commencer à droite. Quand une colonne donne dix unités de son rang, échanger ces dix unités contre une unité du rang à gauche : c'est la **retenue**. La noter dans la colonne qui doit la recevoir.
:::

[IMAGE_2]

::: exemple Trois retenues successives
Pour $2\,867+1\,548$, les unités donnent $7+8=15$ : écrire 5 et retenir 1 dizaine. Les dizaines donnent $6+4+1=11$ : écrire 1 et retenir 1 centaine. Les centaines donnent $8+5+1=14$ : écrire 4 et retenir 1 millier. Enfin, $2+1+1=4$ milliers. La somme est **4 415**.
:::

::: attention
La retenue vient de la colonne située à droite. Il faut l'ajouter une seule fois. Des nombres qui n'ont pas la même longueur restent alignés par les unités.
:::

## III. Soustraire en faisant des échanges

::: methode Garder la valeur du premier nombre
Si un rang ne contient pas assez d'unités, échanger une unité du rang à gauche contre dix unités du rang courant. S'il y a un zéro, chercher plus à gauche un rang disponible. Écrire les quantités après les échanges avant de soustraire.
:::

[IMAGE_3]

::: exemple Traverser un rang nul
Pour $6\,024-1\,587$, échanger d'abord une des 2 dizaines contre 10 unités : on a 1 dizaine et 14 unités. Pour retirer 8 dizaines, il faut encore échanger : le rang des centaines est nul, donc on transforme un millier en 10 centaines, puis une centaine en 10 dizaines. On dispose finalement de **5 milliers, 9 centaines, 11 dizaines et 14 unités**.

On peut alors calculer : $14-7=7$, $11-8=3$, $9-5=4$, $5-1=4$. La différence est **4 437**. Contrôle : $4\,437+1\,587=6\,024$.
:::

::: attention L'ordre compte
On ne retire pas le plus petit chiffre du plus grand dans chaque colonne. On respecte le premier nombre et l'on fait les échanges nécessaires. Les écritures 11 dizaines ou 14 unités dans le tableau décrivent des **quantités après échanges**, pas des chiffres nouveaux du nombre initial.
:::

## IV. Choisir une procédure mentale

::: methode Passer par une dizaine ronde
Pour ajouter 8, 18, 28 ou 38, ajouter 10, 20, 30 ou 40, puis retirer 2. Pour ajouter 9, 19, 29 ou 39, retirer seulement 1 après la dizaine ronde.

Pour soustraire ces nombres, retirer la dizaine ronde puis **rendre** 2 ou 1. Par exemple, $582-38=582-40+2=544$. On a d'abord retiré 2 de trop.
:::

[IMAGE_4]

::: exemple Regrouper et compléter
On peut changer l'ordre et regrouper les termes d'une **somme** pour simplifier :

$$
\begin{aligned}
175+286+25&=(175+25)+286\\
&=200+286\\
&=486
\end{aligned}
$$

Pour compléter 672 à 1 000 : $672+28=700$, puis $700+300=1\,000$. Il manque $28+300=328$. Les tables d'addition et les compléments à 10, 100 ou 1 000 aident à calculer de tête.
:::

::: conseil Conserver une différence
Ajouter le même nombre aux deux nombres d'une soustraction garde leur écart : $726-199=727-200=527$. Cela déplace les deux nombres ensemble. Ne pas déplacer un seul des deux sans compenser.
:::

## V. Estimer puis vérifier

::: methode Distinguer approximation et résultat exact
Avant de poser $2\,867+1\,548$, prendre des nombres proches : $2\,900+1\,500=4\,400$. On écrit $2\,867+1\,548\approx4\,400$ : le symbole $\approx$ signifie « est environ égal à ». Le résultat exact 4 415 est cohérent avec cette estimation.

Une estimation peut repérer une grosse erreur. Elle ne prouve pas que tous les chiffres sont justes. Pour contrôler exactement une différence, additionner le résultat et la quantité retirée ; pour une somme, soustraire un terme au résultat.
:::

## VI. Résoudre une histoire en plusieurs étapes

::: methode Suivre les quantités
Lire ce qui est connu et ce qui est cherché. Dessiner un tout partagé, une comparaison ou les changements successifs. Calculer une étape après l'autre. Répondre avec l'unité et vérifier.
:::

[IMAGE_5]

::: exemple Deux transformations
Une réserve possède 684 cahiers. On en distribue 127 puis on reçoit 58 cahiers. Après la distribution : $684-127=557$. Après l'arrivée : $557+58=615$. Il reste **615 cahiers**.
:::

::: attention Les parenthèses guident le calcul
Dans $750-(230+120)$, on calcule d'abord la quantité totale à retirer : $230+120=350$, puis $750-350=400$. Dans $750-230+120$, on retire 230 puis on ajoute 120 : on obtient $520+120=640$. Ces histoires sont différentes. Dans une expression sans parenthèses ne contenant que des additions et soustractions, on calcule de gauche à droite.
:::

[IMAGE_6]

::: exemple « De plus » n'impose pas d'additionner
Léa a 214 images, soit 37 de plus que Yan. Yan en a moins : $214-37=177$. Ensemble : $214+177=391$ images. Le schéma aide à repérer qui possède la plus grande quantité.
:::

::: retenir
Choisir l'opération d'après le sens de l'histoire. Aligner les rangs, noter les retenues ou les échanges. Estimer pour contrôler l'ordre de grandeur ; utiliser l'opération inverse pour vérifier exactement. Chaque réponse doit correspondre à la question et garder la bonne unité.
:::
''')
save('fiche_252.txt',r'''
Titre: Additionner et soustraire

<!-- optitab:1 -->
::: retenir Choisir l'opération
Addition : réunir ou ajouter ; résultat = somme, nombres ajoutés = termes. Soustraction : reste, écart ou partie manquante ; résultat = différence. Dessiner les quantités avant de se fier au mot « plus » ou « moins ».
:::

::: methode En colonnes
Aligner les mêmes rangs. Commencer par les unités. Addition : noter et ajouter chaque retenue. Soustraction : échanger une unité du rang à gauche contre dix du rang courant ; franchir les zéros sans perdre les échanges.
:::

::: methode De tête
Ajouter 8, 18, 28, 38 : ajouter la dizaine ronde, puis retirer 2. Ajouter 9, 19, 29, 39 : retirer 1 après la dizaine ronde. Pour soustraire, retirer la dizaine ronde puis rendre 2 ou 1. Regrouper les termes d'une somme et chercher les compléments aux nombres ronds.
:::

::: attention Parenthèses et ordre
Calculer d'abord les parenthèses. Sans parenthèses, dans une expression composée uniquement de + et de −, calculer de gauche à droite. Changer l'ordre des termes d'une somme est possible ; changer librement celui d'une soustraction ne l'est pas.
:::

::: retenir Contrôler
$\approx$ annonce une estimation, pas une égalité exacte. Une différence se vérifie avec une addition ; une somme avec une soustraction. Dans un problème : schéma, étapes, calculs, phrase avec l'unité, vérification.
:::
''')
EX=[]
def ex(i,typ,title,intro,qs,ans,sol,error,diff):
 t=f'=== {typ} - {title}\nId: {i}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{intro.strip()}\n\n'
 t+='\n'.join(f'{k}. {q}' for k,q in enumerate(qs,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for k,(head,m,steps,res) in enumerate(ans,1):
  t+=f'\n## Question {k} : {head}\n\n::: methode\n{m}\n:::\n'
  for title,body in steps:t+=f'\n::: etape {title}\n{body}\n:::\n'
  t+=f'\n::: resultat\n{res}\n:::\n'
 t+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
 t+='\n'.join(f'{k}. {a}' for k,a in enumerate(sol,1))+'\n';EX.append(t)
ex(4302,'Découverte','Comprendre les retenues',r'''
Les deux opérations sont à compléter en colonnes. Les lettres désignent les rangs : DM = dizaines de mille, M = milliers, C = centaines, D = dizaines, U = unités.

[IMAGE_1]

[IMAGE_2]
''',[
r"Poser et calculer $4\,876+3\,587$. Expliquer chaque retenue.",
r"Poser et calculer $62\,435+8\,976$. Pourquoi les deux premiers chiffres ne sont-ils pas alignés à gauche ?",
"Estimer la deuxième somme au millier, puis la vérifier exactement avec une soustraction."
],[
('Additionner rang par rang','Commencer par les unités et reporter chaque dizaine obtenue dans le rang suivant.',[
('Unités et dizaines',r'$6+7=13$ : écrire 3, retenir 1 dizaine. $7+8+1=16$ : écrire 6, retenir 1 centaine.'),
('Centaines et milliers',r'$8+5+1=14$ : écrire 4, retenir 1 millier. $4+3+1=8$. La somme est 8 463.'+'\n\n[IMAGE_3]')],'La somme est 8 463.'),
('Aligner les unités','8 976 a quatre chiffres ; son 6 doit être sous le 5 des unités de 62 435.',[
('Quatre échanges',r'$5+6=11$ : unité 1, retenue 1. $3+7+1=11$ : dizaine 1, retenue 1. $4+9+1=14$ : centaine 4, retenue 1. $2+8+1=11$ : millier 1, retenue 1. $6+1=7$ dizaines de mille.'+'\n\n[IMAGE_4]')],'La somme est 71 411 ; les nombres sont alignés par les unités.'),
('Contrôler à deux niveaux','Une estimation contrôle la taille ; une opération inverse contrôle la valeur exacte.',[
('Estimer',r'$62\,000+9\,000=71\,000$, donc $62\,435+8\,976\approx71\,000$.'),
('Vérifier',r'$71\,411-8\,976=62\,435$ : on retrouve le premier terme.')],'Estimation : 71 000. Le contrôle exact confirme 71 411.')
],["8 463.","71 411 ; aligner les unités.","Environ 71 000 ; 71 411 − 8 976 = 62 435."],"Une retenue oubliée change le résultat. Un zéro absent à gauche n'autorise pas à décaler les unités.",'easy')
ex(4303,'Découverte','Échanger à travers les zéros',r'''
Compléter les deux soustractions en gardant la valeur du nombre de départ.

[IMAGE_1]

[IMAGE_2]
''',[
r"Calculer $5\,003-1\,768$. Décrire les échanges nécessaires.",
r"Calculer $80\,000-24\,657$. Écrire les quantités disponibles à chaque rang après les échanges.",
"Vérifier les deux différences par des additions. La seconde différence pourrait-elle dépasser 80 000 ?"
],[
('Rejoindre un rang disponible','Pour retirer 8 unités, transformer un millier en centaines, puis une centaine en dizaines, puis une dizaine en unités.',[
('Les quantités après échanges','5 milliers, 0 centaine, 0 dizaine, 3 unités deviennent 4 milliers, 9 centaines, 9 dizaines et 13 unités.'),
('Retirer',r'$13-8=5$ ; $9-6=3$ ; $9-7=2$ ; $4-1=3$.'+'\n\n[IMAGE_3]')],'La différence est 3 235.'),
('Propager les échanges','Un échange se poursuit de rang en rang jusqu’aux unités.',[
('Distribuer un dix-millier','80 000 devient 7 dizaines de mille, 9 milliers, 9 centaines, 9 dizaines et 10 unités. Cela vaut toujours 80 000.'),
('Retirer dans chaque rang',r'$10-7=3$ ; $9-5=4$ ; $9-6=3$ ; $9-4=5$ ; $7-2=5$.'+'\n\n[IMAGE_4]')],'La différence est 55 343.'),
('Retrouver les premiers nombres','Additionner la quantité retirée et le résultat.',[
('Deux contrôles',r'$3\,235+1\,768=5\,003$ et $55\,343+24\,657=80\,000$.'),
('Comparer','On a retiré une quantité positive à 80 000 : le résultat est inférieur à 80 000.')],'Les deux additions retrouvent les nombres de départ ; 55 343 est inférieur à 80 000.')
],["3 235.","55 343 ; après échanges : 7 DM, 9 M, 9 C, 9 D, 10 U.","3 235 + 1 768 = 5 003 ; 55 343 + 24 657 = 80 000. Non."],"Un zéro ne peut pas donner une unité qu'il ne possède pas : chercher plus à gauche et noter toute la chaîne d'échanges.",'easy')
ex(4305,'Découverte','Passer par une dizaine ronde',r'''
Calculer de tête. Le dessin propose deux déplacements : compléter les cases avec les nombres intermédiaires et finaux.

[IMAGE_1]
''',[
r"Calculer $256+8$, $256+9$, $256+18$ et $256+19$ en passant par 10 ou 20.",
r"Calculer $643-28$, $643-29$, $643-38$ et $643-39$ en passant par 30 ou 40.",
r"Pour calculer $643-198$, Zoé propose $645-200$. A-t-elle raison ? Expliquer puis calculer."
],[
('Ajouter puis corriger','8 et 18 sont deux unités avant une dizaine ronde ; 9 et 19 une unité avant.',[
('Ajouter 8 ou 9',r'$256+10=266$, puis $266-2=264$ et $266-1=265$.'),
('Ajouter 18 ou 19',r'$256+20=276$, puis $276-2=274$ et $276-1=275$.'+'\n\n[IMAGE_2]')],'264 ; 265 ; 274 ; 275.'),
('Retirer puis rendre','Retirer 30 au lieu de 28 enlève 2 de trop : il faut les rendre.',[
('Autour de 30',r'$643-30=613$, puis $613+2=615$ et $613+1=614$.'),
('Autour de 40',r'$643-40=603$, puis $603+2=605$ et $603+1=604$.')],'615 ; 614 ; 605 ; 604.'),
('Garder le même écart','Ajouter la même quantité aux deux nombres conserve leur différence.',[
('Déplacer les deux nombres','643 et 198 sont chacun augmentés de 2 : ils deviennent 645 et 200.'),
('Calculer',r'$645-200=445$. Autre vérification : $643-200=443$, puis $443+2=445$.')],'Zoé a raison ; la différence est 445.')
],["264 ; 265 ; 274 ; 275.","615 ; 614 ; 605 ; 604.","Oui : les deux nombres augmentent de 2 ; résultat 445."],"Quand on a retiré trop, on rend : après − 30 pour retirer 28, la correction est + 2.",'easy')
ex(4307,'Entraînement','Regrouper et respecter les parenthèses',r'''
On cherche des calculs courts, sans poser les opérations. Le schéma de calcul propose deux ajouts pour conduire de 745 à 1 000.

[IMAGE_1]
''',[
r"Calculer $125+368+75$ en regroupant les termes utiles. Nommer les deux termes regroupés.",
r"Compléter $745+\ldots=1\,000$ en passant par 750. Vérifier le complément trouvé.",
r"Calculer $(900-280)-120$ et $900-(280-120)$. Expliquer pourquoi les résultats diffèrent."
],[
('Former un nombre rond','On peut changer l’ordre et regrouper les termes d’une somme.',[
('Regrouper',r'$125+75=200$, puis $200+368=568$. Les termes regroupés sont 125 et 75.')],'La somme est 568.'),
('Additionner les deux sauts','Le complément est tout ce qu’il faut ajouter pour atteindre 1 000.',[
('Aller à 750 puis à 1 000',r'$750-745=5$ ; $1\,000-750=250$ ; $5+250=255$.'+'\n\n[IMAGE_2]'),
('Vérifier',r'$745+255=1\,000$.')],'Le complément est 255.'),
('Calculer d’abord les parenthèses','Les parenthèses indiquent le calcul à effectuer en premier.',[
('Premier calcul',r'$900-280=620$, puis $620-120=500$.'),
('Second calcul',r'$280-120=160$, puis $900-160=740$. Ici on ne retire que 160, au lieu de retirer 280 puis 120.')],'Les résultats sont 500 et 740 ; les opérations regroupées ne sont pas les mêmes.')
],["568 ; regrouper 125 et 75.","255, car 5 + 250 = 255.","500 et 740 ; respecter les parenthèses."],"On ne regroupe pas librement les nombres d'une suite de soustractions comme ceux d'une somme.",'medium')
ex(4306,'Entraînement','Séparer estimation et valeur exacte',r'''
Deux calculs sont proposés. Il faut d'abord trouver leur ordre de grandeur.

[IMAGE_1]
''',[
r"Estimer $5\,982+2\,067$ en utilisant 6 000 et 2 000. Choisir le résultat plausible parmi 804, 8 049 et 80 490.",
r"Estimer $10\,004-1\,988$ en utilisant 10 000 et 2 000, puis calculer exactement.",
"Calculer exactement la somme de la question 1. Peut-on remplacer le symbole ≈ par = dans son estimation ? Expliquer."
],[
('Choisir la bonne taille','Une estimation permet ici d’écarter les propositions bien trop petites ou trop grandes.',[
('Estimation',r'$6\,000+2\,000=8\,000$, donc $5\,982+2\,067\approx8\,000$. Parmi les trois choix, 8 049 est le seul proche de 8 000.')],'La proposition plausible est 8 049.'),
('Estimer puis calculer','Distinguer le résultat approché du résultat exact.',[
('Ordre de grandeur',r'$10\,000-2\,000=8\,000$.'),
('Calcul exact',r'$10\,004-2\,000=8\,004$, puis $8\,004+12=8\,016$, car 1 988 vaut 2 000 moins 12.'+'\n\n[IMAGE_2]')],'Estimation : 8 000 ; différence exacte : 8 016.'),
('Garder le bon symbole','Le signe = affirme une valeur exacte ; ≈ annonce une approximation.',[
('Calculer la somme',r'$5\,982+2\,000=7\,982$, puis $7\,982+67=8\,049$.'),
('Comparer',r'$8\,049-8\,000=49$ : l’estimation n’est pas la somme exacte.')],'La somme vaut 8 049. On garde ≈ pour 8 000, qui est une estimation.')
],["Environ 8 000 ; choix 8 049.","Environ 8 000 ; exactement 8 016.","8 049 ; non, l'estimation diffère de 49."],"Un résultat proche de l'estimation n'est pas forcément exact : il faut encore calculer ou vérifier.",'medium')
ex(4311,'Entraînement','Examiner un calcul proposé',r'''
Sami écrit : **3 856 + 2 467 = 6 223**. Il affirme : « C'est proche de 6 300, donc c'est forcément juste. » Le calcul posé est à vérifier.

[IMAGE_1]
''',[
"Encadrer chaque terme entre deux centaines consécutives. En déduire deux bornes pour la somme. Ces bornes suffisent-elles à rejeter 6 223 ?",
"Vérifier la proposition avec une soustraction, puis refaire les colonnes pour trouver l'erreur et la bonne somme.",
"Un camarade dit qu'une estimation proche prouve toujours un résultat exact. Répondre en utilisant la proposition de Sami."
],[
('Construire des bornes','Ajouter les deux bornes inférieures, puis les deux bornes supérieures.',[
('Encadrer','3 800 < 3 856 < 3 900 et 2 400 < 2 467 < 2 500.'),
('Réunir',r'$3\,800+2\,400=6\,200$ ; $3\,900+2\,500=6\,400$. La somme est strictement entre 6 200 et 6 400. La proposition 6 223 est aussi dans cet intervalle.')],'Non : ces bornes n’excluent pas 6 223.'),
('Faire un contrôle exact','Si la somme était correcte, lui retirer 2 467 redonnerait 3 856.',[
('Détecter',r'$6\,223-2\,467=3\,756$, qui n’est pas 3 856.'),
('Reprendre les colonnes',r'$6+7=13$ : unité 3, retenue 1. $5+6+1=12$ : dizaine 2, retenue 1. $8+4+1=13$ : centaine 3, retenue 1. $3+2+1=6$. Sami a oublié la retenue entrant dans les centaines.'+'\n\n[IMAGE_2]'),
('Valider',r'$6\,323-2\,467=3\,856$.')],'La somme correcte est 6 323.'),
('Distinguer deux contrôles','Une approximation ne vérifie pas chaque chiffre.',[
('Un contre-exemple','6 223 semblait proche de 6 300 et respectait les bornes ; il était pourtant faux. Le calcul exact a trouvé 6 323.')],'Le camarade a tort : une estimation plausible ne suffit pas à prouver l’exactitude.')
],["6 200 < somme < 6 400 ; non.","6 323 ; retenue oubliée aux centaines.","Faux : 6 223 est plausible mais inexact."],"L'estimation sert de premier contrôle. L'opération inverse ou le calcul détaillé restent nécessaires pour valider les chiffres.",'medium')
ex(4310,'Problème','Prévoir les places disponibles',r'''
Une salle propose **1 200 places** pour une représentation. On vend 478 billets le matin et 356 l'après-midi. Aucun billet n'est annulé. Un groupe de 350 personnes souhaite ensuite venir ; chaque personne utilise une place.

[IMAGE_1]
''',[
"Identifier le tout et les trois parties du schéma, puis calculer le nombre de places déjà vendues.",
"Combien reste-t-il de places libres avant la demande du groupe ? Écrire aussi un calcul avec des parenthèses.",
"Peut-on accueillir le groupe entier ? Si oui, combien de places restera-t-il après son installation ? Vérifier le total."
],[
('Lire les parties du tout','Les billets vendus le matin et l’après-midi correspondent à deux parties de la salle.',[
('Réunir les ventes',r'Le tout vaut 1 200 places ; les parties sont 478, 356 et les places encore libres. $478+356=834$.')],'834 places sont déjà vendues.'),
('Trouver la partie manquante','Retirer toutes les places vendues au total disponible.',[
('Retirer',r'$1\,200-834=366$. Avec parenthèses : $1\,200-(478+356)=366$.'+'\n\n[IMAGE_2]')],'Il reste 366 places libres avant le groupe.'),
('Comparer puis compléter','Comparer la taille du groupe aux places libres, puis calculer le nouveau reste.',[
('Accueillir',r'$350<366$ ; le groupe tient entièrement. $366-350=16$.'),
('Vérifier',r'$834+350=1\,184$ ; $1\,184+16=1\,200$.')],'Oui ; il restera 16 places libres.')
],["834 places vendues.","366 places libres ; 1 200 − (478 + 356).","Oui ; 16 places libres après le groupe."],"Ne pas soustraire seulement la dernière vente : toutes les parties vendues occupent des places.",'hard')
ex(4313,'Problème','Comprendre une comparaison',r'''
Mila possède **486 cartes**. Elle a **79 cartes de plus que Noé**. Le schéma représente leurs deux collections et leur écart.

[IMAGE_1]
''',[
"Qui a la plus grande collection ? Quelle opération faut-il choisir pour trouver celle de Noé ? Justifier.",
"Combien Noé possède-t-il de cartes ? Vérifier avec la quantité de Mila et l'écart.",
"Combien de cartes possèdent-ils ensemble ? Vérifier séparément que l'écart est bien 79."
],[
('Repérer la collection la plus grande','« Mila a 79 de plus » signifie que Noé a moins que Mila.',[
('Choisir','La collection de Mila est formée de celle de Noé et de 79 cartes supplémentaires. Pour trouver celle de Noé, on retire 79 à 486.')],'Mila a le plus de cartes ; on utilise une soustraction.'),
('Retirer l’écart','Ne pas ajouter 79 à la collection déjà la plus grande.',[
('Calculer',r'$486-80=406$, puis $406+1=407$.'+'\n\n[IMAGE_2]'),
('Vérifier',r'$407+79=486$.')],'Noé possède 407 cartes.'),
('Réunir puis comparer','La réunion se calcule par addition, l’écart par soustraction.',[
('Total',r'$486+407=893$.'),
('Écart',r'$486-407=79$.')],'Ensemble : 893 cartes. L’écart est bien de 79 cartes.')
],["Mila ; soustraire 79 à 486.","407 cartes ; 407 + 79 = 486.","893 cartes ; différence 79."],"Le mot « plus » décrit ici la comparaison. Il ne dit pas à lui seul quelle opération effectuer.",'hard')
ex(4312,'Problème','Suivre puis inverser les changements',r'''
Un dépôt contient **12 480 cahiers**. Une école en emporte 2 675. Plus tard, une livraison apporte 1 380 cahiers. Il n'y a pas d'autre mouvement de stock.

[IMAGE_1]
''',[
"Quelle opération correspond au départ ? Calculer le stock juste après ce départ.",
"Quelle opération correspond à la livraison ? Calculer le stock final.",
"En partant du stock final, retrouver le stock initial en annulant les deux mouvements dans l'ordre inverse."
],[
('Traduire un retrait','Le départ diminue le stock : utiliser une soustraction.',[
('Calculer',r'$12\,480-2\,000=10\,480$ ; $10\,480-600=9\,880$ ; $9\,880-75=9\,805$.')],'Après le départ, il reste 9 805 cahiers.'),
('Traduire un ajout','La livraison augmente le stock : utiliser une addition.',[
('Calculer',r'$9\,805+1\,000=10\,805$, puis $10\,805+380=11\,185$.'+'\n\n[IMAGE_2]')],'Le stock final est de 11 185 cahiers.'),
('Remonter l’histoire','Annuler d’abord la dernière action, puis la précédente.',[
('Annuler la livraison',r'$11\,185-1\,380=9\,805$.'),
('Annuler le départ',r'$9\,805+2\,675=12\,480$.')],'On retrouve exactement les 12 480 cahiers du début.')
],["Retrait ; 9 805 cahiers.","Ajout ; 11 185 cahiers.","11 185 − 1 380 = 9 805, puis + 2 675 = 12 480."],"Pour remonter l'histoire, inverser les opérations ET leur ordre : la dernière livraison doit être annulée en premier.",'hard')
ex(4315,'Synthèse','Retrouver les trois étapes',r'''
Dans un jeu de simulation, un parcours de **1 800 km** est partagé en trois étapes. La première mesure 625 km. La deuxième mesure **85 km de moins que la première**. La troisième complète le parcours total.

[IMAGE_1]
''',[
"Calculer la longueur de la deuxième étape et justifier l'opération.",
"Calculer le total des deux premières étapes, puis la longueur de la troisième.",
"Vérifier le total du parcours. La troisième étape est-elle plus longue ou plus courte que la première, et de combien ?"
],[
('Déduire une longueur manquante','La deuxième étape est plus courte de 85 km : retirer 85 à la première.',[
('Deuxième étape',r'$625-80=545$, puis $545-5=540$.')],'La deuxième étape mesure 540 km.'),
('Calculer une étape après l’autre','Réunir les deux étapes connues, puis compléter le parcours.',[
('Deux premières',r'$625+540=1\,165$.'),
('Troisième',r'$1\,800-1\,165=635$.'+'\n\n[IMAGE_2]')],'Les deux premières mesurent 1 165 km ; la troisième mesure 635 km.'),
('Contrôler et comparer','Le total vérifie le partage ; la différence compare deux étapes.',[
('Tout retrouver',r'$625+540=1\,165$ ; $1\,165+635=1\,800$.'),
('Comparer',r'$635-625=10$.')],'Le total est bien de 1 800 km. La troisième étape dépasse la première de 10 km.')
],["540 km.","1 165 km puis 635 km.","Total 1 800 km ; troisième plus longue de 10 km."],"Pour la troisième étape, retirer les DEUX premières au total, pas seulement la deuxième.",'hard')
save('exercices.txt','\n===\n\n'.join(EX))
save('exercices_retires.txt','''
4304 # Compléments utiles — capacité intégrée à 4307 avec deux sauts et contrôle.
4308 # Une soustraction à trous — recherche de partie manquante intégrée à 4310 ; inconnues approfondies dans 316.
4309 # Le bon panneau — retiré au profit de problèmes additifs plus complets et variés.
4314 # La cagnotte de la classe — même structure parties-tout que 4310, intégré et enrichi.
4316 # Le vrai du faux — conservation de la différence expliquée dans 4305 et dans le cours.
''')
print('313 : cours, fiche, dix exercices et trente questions rédigés.')
