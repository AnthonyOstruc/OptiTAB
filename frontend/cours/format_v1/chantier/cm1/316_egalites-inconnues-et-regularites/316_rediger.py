# -*- coding: utf-8 -*-
from pathlib import Path
import re
D=Path(__file__).resolve().parent
def save(name,t):
 t=re.sub(r'(?<=\d) (?=\d{3}(?:\D|$))','\u00a0',t.strip()+'\n');(D/name).write_text(t,encoding='utf8')
save('cours_317.txt',r'''
Titre: Égalités, inconnues et régularités

<!-- optitab:1 -->
::: objectifs
- Comprendre une égalité et trouver une valeur manquante.
- Représenter une quantité par un symbole ou une lettre.
- Exécuter un programme de deux étapes au plus, puis vérifier.
- Décrire et poursuivre des suites de nombres et des motifs évolutifs.
:::

## I. Le signe égal relie deux valeurs identiques

Sur une ardoise, on lit $12+8=17+3$. Chaque côté vaut 20 : l'égalité est vraie. Le signe $=$ ne signifie pas seulement « écrire la réponse » ; il relie **deux expressions de même valeur**.

[IMAGE_1]

::: methode Comparer les deux côtés
Calculer séparément ce qui se trouve à gauche et à droite. Si les valeurs sont identiques, on peut mettre le signe égal. Sinon, l'égalité est fausse. On peut écrire $20=12+8$ aussi bien que $12+8=20$.
:::

::: attention Les chaînes doivent rester vraies
On ne relie pas par $=$ des résultats qui changent à chaque étape. Pour ajouter 3 puis doubler en partant de 4, écrire $4+3=7$, puis $7\times2=14$. On peut aussi écrire $(4+3)\times2=14$.
:::

## II. Un nombre caché, plusieurs façons de le représenter

::: definition Une inconnue
Une case, un symbole ou une lettre peut désigner un nombre à trouver. Dans un même problème, un même symbole garde la même valeur. Dans $5+N=22$, la lettre $N$ cache 17, car $22-5=17$. Vérifier : $5+17=22$.
:::

[IMAGE_2]

::: methode Partir de la partie connue
Pour $148-N=6\times7$, calculer d'abord $6\times7=42$. On cherche ce qu'il faut retirer à 148 pour obtenir 42 : $148-42=106$. La valeur cherchée est 106 ; le contrôle $148-106=42$ retrouve le côté connu.
:::

[IMAGE_3]

::: exemple Des objets identiques
Trois boules identiques pèsent ensemble 21 g. Elles ont la même masse, donc $21\div3=7$ g chacune. Un dessin peut représenter trois quantités égales. Le symbole choisi ne représente pas sa forme : il sert à désigner la quantité.
:::

::: remarque Une lettre peut aussi représenter un choix
Si $N$ désigne le nombre de lots de deux jetons, avec quatre jetons ajoutés à la fin, le total s'écrit $2\times N+4$. Pour $N=3$, on obtient $2\times3+4=10$. Dans cette formule, on peut choisir plusieurs valeurs de $N$ ; à chaque calcul, utiliser la valeur choisie partout où apparaît la lettre.
:::

## III. Exécuter ou remonter un programme

::: methode Deux étapes de calcul au plus
Lire les instructions dans l'ordre et écrire l'intermédiaire. Pour « ajouter 3, puis multiplier le résultat par 5 », avec 4 au départ : $4+3=7$, puis $7\times5=35$. C'est le résultat de la première étape qui est utilisé à la deuxième.
:::

[IMAGE_4]

::: exemple Retrouver le départ
Le même programme donne 45. Juste avant la multiplication par 5, le nombre était $45\div5=9$. Avant l'ajout de 3, il était $9-3=6$. Vérification : $6+3=9$, puis $9\times5=45$.
:::

::: attention L'ordre des instructions compte
Multiplier par 5 puis ajouter 3 donnerait $4\times5=20$, puis $20+3=23$. Cela ne donne pas 35. Un dessin à flèches, des blocs ou des cases de calcul aident à suivre les étapes.
:::

## IV. Poursuivre une suite de nombres

::: methode Repérer puis tester une règle
Dans 6 ; 11 ; 16 ; 21, on peut retenir la règle « ajouter 5 ». Les trois termes suivants sont 26, 31, 36. Dans 3 ; 6 ; 12 ; 24, la règle « doubler » donne ensuite 48, 96, 192. Vérifier que la règle convient à **tous les passages donnés**.
:::

[IMAGE_5]

::: exemple Deux actions qui alternent
Dans 40 ; 46 ; 44 ; 50 ; 48, on ajoute 6, puis on retire 2, et l'on recommence. Après 48 viennent 54, 52, 58. Noter les deux actions dans leur ordre évite de se tromper de tour.
:::

::: attention Une règle doit être précisée
Avec seulement deux nombres, plusieurs règles sont possibles. Décrire celle qu'on utilise, puis la vérifier. Quand la règle de construction est donnée, la suite doit la respecter.
:::

## V. Voir comment un motif grandit

[IMAGE_6]

::: exemple Une augmentation constante
Un motif possède deux rangées de carreaux. À chaque étape, on ajoute une colonne de deux carreaux. Les trois premiers motifs ont 2, 4, 6 carreaux ; les suivants en ont 8, 10, 12. L'ajout est toujours de deux carreaux.
:::

[IMAGE_7]

::: exemple Une augmentation qui change
On commence avec une ligne de 2 points. À chaque étape, on ajoute une ligne ayant un point de plus que la précédente. Les totaux sont 2, puis $2+3=5$, puis $5+4=9$. Ensuite on ajoute 5, puis 6, puis 7 : les totaux suivants sont **14, 20 et 27**. Ce n'est pas toujours le même nombre de points qu'on ajoute.
:::

::: retenir Décrire, calculer, vérifier
Une égalité compare des valeurs. Une inconnue peut être dessinée ou nommée. Suivre les programmes dans l'ordre ; pour les remonter, inverser les opérations et leur ordre. Pour une suite ou un motif, dire ce qui change, utiliser la règle et vérifier chaque nouvelle étape.
:::
''')
save('fiche_255.txt',r'''
Titre: Égalités, inconnues et régularités

<!-- optitab:1 -->
::: retenir Égalité
$=$ relie deux expressions de même valeur. Calculer chaque côté pour vérifier. On peut placer une opération à droite ou à gauche du signe égal.
:::

::: methode Nombre caché
Un même symbole garde la même valeur dans un problème. Calculer la partie connue, trouver ce qui manque, puis remplacer le symbole pour vérifier. Une lettre peut aussi désigner un choix dans une formule.
:::

::: methode Programme
Deux étapes de calcul au plus : suivre l'ordre, garder l'intermédiaire. Pour retrouver le départ, annuler la dernière action puis la précédente. Vérifier en exécutant le programme initial.
:::

::: methode Suites et motifs
Chercher un ajout, une multiplication ou deux actions alternées. Tester tous les passages. Un motif peut grandir par un ajout constant ou par des ajouts qui changent. Compter ce qui apparaît à chaque étape et poursuivre selon la règle donnée.
:::

::: attention Expliquer sa règle
Quelques nombres ne donnent pas toujours une règle unique. Ne pas deviner seulement le prochain terme : expliquer la règle, calculer les suivants et vérifier.
:::
''')
EX=[]
def ex(i,typ,title,intro,qs,ans,sol,error,diff):
 t=f'=== {typ} - {title}\nId: {i}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{intro.strip()}\n\n'+'\n'.join(f'{k}. {q}' for k,q in enumerate(qs,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for k,(h,m,steps,res) in enumerate(ans,1):
  t+=f'\n## Question {k} : {h}\n\n::: methode\n{m}\n:::\n'
  for sh,b in steps:t+=f'\n::: etape {sh}\n{b}\n:::\n'
  t+=f'\n::: resultat\n{res}\n:::\n'
 t+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{k}. {v}' for k,v in enumerate(sol,1))+'\n';EX.append(t)
ex(4347,'Découverte','Lire les deux côtés du signe égal',r'''
On compare des calculs placés à gauche et à droite du signe égal.

[IMAGE_1]''',[
r"L'égalité $13+9=17+5$ est-elle vraie ? Calculer chaque côté.",
r"Comparer les valeurs de $8\times4$ et de $40-7$. Peut-on placer le signe égal entre ces deux expressions ?",
"Lou écrit « 7 + 5 = 12 + 4 = 16 » pour expliquer qu'elle ajoute 4 au résultat de 7 + 5. Pourquoi cette chaîne est-elle incorrecte ? Proposer une écriture juste."
],[
('Calculer séparément','Une égalité doit relier deux valeurs identiques.',[('Deux côtés',r'$13+9=22$ et $17+5=22$.'+'\n\n[IMAGE_2]')],'Oui, les deux côtés valent 22.'),
('Comparer les résultats','Ne pas confondre des expressions proches avec des expressions égales.',[('Deux valeurs',r'$8\times4=32$, mais $40-7=33$. Les deux nombres sont différents.')],'Non : 32 n’est pas égal à 33.'),
('Garder des égalités vraies','Une chaîne avec = affirme que toutes les expressions ont la même valeur.',[('L’erreur','7 + 5 vaut 12, mais 12 + 4 vaut 16. Ces deux valeurs ne sont pas égales.'),('Corriger',r'Écrire $7+5=12$, puis $12+4=16$. On peut aussi écrire $7+5+4=16$.')],'Séparer les deux étapes, ou écrire directement la somme des trois termes.')
],["Oui ; 22 de chaque côté.","Non ; 32 et 33.","7 + 5 = 12, puis 12 + 4 = 16 ; ou 7 + 5 + 4 = 16."],"Le signe égal ne signifie pas « ensuite ». Utiliser deux calculs séparés quand la valeur change.",'easy')
ex(4348,'Découverte','Trouver la valeur manquante',r'''
Chaque case représente le nombre qui rend l'égalité vraie. Les cases de deux égalités différentes peuvent avoir des valeurs différentes.

[IMAGE_1]''',[
r"Compléter $128+\square=350$ et $\square-36=87$.",
r"Compléter $6\times\square=102$ puis $204-\square=7\times8$.",
r"Compléter $30-18=\square\div4$ et vérifier les deux côtés."
],[
('Utiliser l’opération qui retrouve la quantité','Une partie manquante se trouve par différence ; un premier nombre manquant se retrouve en réunissant ce qui reste et ce qui a été retiré.',[('Deux valeurs',r'$350-128=222$ ; $87+36=123$.'+'\n\n[IMAGE_2]'),('Vérifier',r'$128+222=350$ et $123-36=87$.')],'Les valeurs sont 222 puis 123.'),
('Calculer le côté connu','Choisir la division pour un facteur manquant ; calculer d’abord le produit entièrement connu dans la seconde égalité.',[('Facteur',r'$102\div6=17$, et $6\times17=102$.'),('Quantité retirée',r'$7\times8=56$, puis $204-56=148$. Vérification : $204-148=56$.')],'Les valeurs sont 17 puis 148.'),
('Retrouver un nombre avant partage','Le côté gauche donne la valeur du résultat après division par quatre.',[('Calculer',r'$30-18=12$. Le nombre avant division vaut $12\times4=48$.'),('Vérifier',r'$48\div4=12$ : les deux côtés valent 12.')],'La valeur manquante est 48.')
],["222 ; 123.","17 ; 148.","48 ; les deux côtés valent 12."],"Dans une égalité à trou, ne pas additionner automatiquement les nombres visibles : chercher le rôle de la quantité manquante.",'easy')
ex(4350,'Découverte','Suivre puis remonter deux instructions',r'''
Le programme est : choisir un nombre ; **multiplier par 3** ; **retirer 5** au résultat.

[IMAGE_1]''',[
"Exécuter le programme avec 7, puis avec 12. Écrire chaque intermédiaire.",
"Le résultat final est 40. Retrouver le nombre de départ et vérifier.",
"Avec 7 au départ, comparer ce programme avec « retirer 5, puis multiplier par 3 ». L'ordre des instructions change-t-il le résultat ?"
],[
('Utiliser l’intermédiaire','La seconde instruction s’applique au résultat de la première.',[('Deux départs',r'$7\times3=21$, puis $21-5=16$. $12\times3=36$, puis $36-5=31$.'+'\n\n[IMAGE_2]')],'Résultats : 16 et 31.'),
('Annuler dans l’ordre inverse','Annuler d’abord le retrait de 5, puis la multiplication par 3.',[('Remonter',r'$40+5=45$, puis $45\div3=15$.'),('Vérifier',r'$15\times3=45$, puis $45-5=40$.')],'Le nombre de départ est 15.'),
('Tester les deux ordres','Il faut exécuter les deux programmes sur le même départ.',[('Autre ordre',r'$7-5=2$, puis $2\times3=6$. Le programme initial donnait 16.')],'Oui : 6 et 16 sont différents.')
],["16 et 31, intermédiaires 21 et 36.","15.","Oui ; autre ordre : 6, au lieu de 16."],"Pour remonter un programme, inverser les opérations ET leur ordre. Chaque programme ne comporte ici que deux calculs.",'easy')
ex(4351,'Entraînement','Comparer deux règles de suite',r'''
Suite A : **8 ; 13 ; 18 ; 23**. Suite B : **2 ; 6 ; 18 ; 54**. On cherche pour chacune une règle simple valable à tous les passages donnés.

[IMAGE_1]''',[
"Proposer une règle pour A, la vérifier, puis écrire les trois termes suivants.",
"Proposer une règle pour B, la vérifier, puis écrire les trois termes suivants.",
"Avec seulement les nombres 4 puis 8, peut-on imposer une règle unique ? Montrer deux règles simples possibles et donner leurs trois termes suivants."
],[
('Chercher un ajout constant','Comparer les valeurs de deux termes voisins.',[('Tester et poursuivre',r'$8+5=13$, $13+5=18$, $18+5=23$. Ensuite $23+5=28$, $28+5=33$, $33+5=38$.')],'Règle possible : ajouter 5 ; suivants 28, 33, 38.'),
('Chercher une multiplication','Le passage de 2 à 6 suggère trois fois le nombre précédent ; tester les autres passages.',[('Tester et poursuivre',r'$2\times3=6$, $6\times3=18$, $18\times3=54$. Ensuite $54\times3=162$, $162\times3=486$, $486\times3=1\,458$.'+'\n\n[IMAGE_2]')],'Règle possible : multiplier par 3 ; suivants 162, 486, 1 458.'),
('Reconnaître plusieurs possibilités','Deux premiers termes ne suffisent pas toujours à choisir une règle.',[('Deux prolongements','Ajouter 4 donne 4 ; 8 ; 12 ; 16 ; 20. Doubler donne 4 ; 8 ; 16 ; 32 ; 64. Les deux règles conviennent au premier passage, puis leurs suites diffèrent.')],'Non : ajouter 4 ou doubler sont deux possibilités différentes.')
],["Ajouter 5 ; 28, 33, 38.","Multiplier par 3 ; 162, 486, 1 458.","Non ; + 4 donne 12, 16, 20 ; doubler donne 16, 32, 64."],"Vérifier une règle sur tous les passages donnés et préciser celle qui a été retenue.",'medium')
ex(4354,'Entraînement','Repérer deux actions alternées',r'''
La suite commence par **60 ; 67 ; 64 ; 71 ; 68 ; 75 ; 72**. Elle est construite en répétant toujours les deux mêmes actions en alternance.

[IMAGE_1]''',[
"Décrire les deux actions et vérifier tous les passages donnés.",
"Écrire les trois termes suivants, sans changer le tour de chaque action.",
"Quand on avance de deux places dans cette suite, quel ajout obtient-on ? Vérifier avec deux exemples pris dans les termes donnés."
],[
('Observer un passage sur deux','Un seul ajout constant ne convient pas ; suivre l’alternance.',[('Tester',r'$60+7=67$, $67-3=64$, $64+7=71$, $71-3=68$, $68+7=75$, $75-3=72$.')],'Ajouter 7 puis retirer 3, et recommencer.'),
('Poursuivre au bon tour','Après le retrait qui donne 72, il faut de nouveau ajouter 7.',[('Trois termes',r'$72+7=79$, $79-3=76$, $76+7=83$.'+'\n\n[IMAGE_2]')],'Les trois termes suivants sont 79, 76, 83.'),
('Regrouper deux actions','Ajouter 7 puis retirer 3 revient à ajouter 4 ; retirer 3 puis ajouter 7 aussi.',[('Vérifier',r'$60+4=64$ et $67+4=71$. Ces termes sont séparés de deux places dans la suite.')],'Avancer de deux places ajoute toujours 4.')
],["+ 7 puis − 3.","79, 76, 83.","+ 4 en deux places : 60 vers 64 et 67 vers 71."],"La règle + 4 concerne deux places, pas le terme immédiatement suivant.",'medium')
ex(4355,'Entraînement','Garder la valeur des symboles',r'''
Dans cet exercice, un même symbole représente toujours le même nombre.

$\triangle+\triangle+4=22$ et $\triangle+\circ=15$.

[IMAGE_1]''',[
"Trouver la valeur d'un triangle en retirant la partie connue puis en partageant.",
"Trouver la valeur du cercle avec la seconde égalité.",
"Remplacer les symboles dans les deux égalités pour vérifier. Pourquoi les deux triangles ne valent-ils pas 18 chacun ?"
],[
('Réunir les deux quantités identiques','Les deux triangles se partagent ce qui reste après le retrait de quatre.',[('Retirer puis partager',r'$22-4=18$, puis $18\div2=9$.')],'Chaque triangle vaut 9.'),
('Remplacer la valeur déjà trouvée','Dans la seconde égalité, le triangle vaut encore neuf.',[('Compléter',r'$15-9=6$.'+'\n\n[IMAGE_2]')],'Le cercle vaut 6.'),
('Recalculer les deux côtés','18 était la valeur des deux triangles réunis, pas celle d’un seul.',[('Vérifier',r'$9+9+4=22$ et $9+6=15$. Si chacun valait 18, $18+18+4=40$, pas 22.')],'Les deux égalités sont vérifiées avec triangle 9 et cercle 6.')
],["Triangle : 9.","Cercle : 6.","9 + 9 + 4 = 22 et 9 + 6 = 15 ; 18 est le total des deux triangles."],"Un même symbole garde sa valeur dans tout le problème. Deux symboles identiques ne représentent pas deux inconnues indépendantes.",'medium')
ex(4357,'Problème','Écrire un prix avec une lettre',r'''
Dans cette situation fictive, une boîte de crayons coûte **9 euros**. La livraison coûte **5 euros pour toute la commande**, quel que soit le nombre de boîtes achetées. On commande au moins une boîte. On note N le nombre de boîtes.

[IMAGE_1]''',[
"Calculer le prix livré pour 4 boîtes, puis pour 7 boîtes.",
"Écrire avec N le prix total en euros. Expliquer ce qui varie et ce qui reste fixe.",
"Une commande livrée coûte 86 euros. Combien contient-elle de boîtes ? Retrouver le nombre puis vérifier."
],[
('Séparer objets et livraison','La livraison est payée une seule fois, après le calcul du prix des boîtes.',[('Deux commandes',r'$4\times9=36$, puis $36+5=41$. $7\times9=63$, puis $63+5=68$.')],'41 euros pour quatre boîtes ; 68 euros pour sept.'),
('Décrire toutes les commandes','N désigne le nombre choisi de boîtes ; le prix de chaque boîte et le forfait restent fixes.',[('Écrire',r'Le prix des boîtes est $N\times9$. Le prix livré est $(N\times9)+5$ euros. N peut changer ; le forfait de 5 euros reste le même.'+'\n\n[IMAGE_2]')],'Le prix livré s’écrit (N × 9) + 5 euros.'),
('Retrouver la quantité commandée','Retirer d’abord la livraison, puis compter les groupes de neuf euros.',[('Calculer',r'$86-5=81$, puis $81\div9=9$.'),('Vérifier',r'$9\times9+5=86$.')],'La commande contient 9 boîtes.')
],["41 euros ; 68 euros.","(N × 9) + 5 euros, livraison fixe.","9 boîtes."],"Ne pas multiplier les frais fixes par le nombre de boîtes : les cinq euros concernent toute la commande.",'hard')
ex(4358,'Problème','Comparer deux pesées',r'''
Des boîtes identiques et un petit sac sont pesés. **Deux boîtes et le sac pèsent 38 g. Une boîte et le même sac pèsent 24 g.** Le dessin utilise B pour une boîte et S pour le sac.

[IMAGE_1]''',[
"Comparer les deux pesées. Quelle masse représente la boîte supplémentaire ?",
"Quelle est la masse du sac ? Utiliser la seconde pesée.",
"Quelle serait la masse de trois boîtes et du sac ? Vérifier aussi que les valeurs trouvées redonnent les deux pesées de départ."
],[
('Retirer ce qui est commun','Les deux pesées contiennent une boîte et le même sac. La première contient une boîte de plus.',[('Comparer',r'$38-24=14$.')],'Une boîte pèse 14 g.'),
('Trouver la partie manquante','La seconde pesée contient une boîte de quatorze grammes et le sac.',[('Compléter',r'$24-14=10$.'+'\n\n[IMAGE_2]')],'Le sac pèse 10 g.'),
('Prévoir puis contrôler','Réutiliser la même masse pour chaque boîte identique et le même sac.',[('Nouvelle pesée',r'$3\times14+10=52$.'),('Contrôles',r'$2\times14+10=38$ et $14+10=24$.')],'La nouvelle pesée serait de 52 g ; les deux pesées initiales sont retrouvées.')
],["14 g pour une boîte.","10 g pour le sac.","52 g ; contrôles 38 g et 24 g."],"Comparer les deux pesées exige de retirer les objets communs, pas de diviser chaque total par son nombre d'objets différents.",'hard')
ex(4359,'Problème','Faire grandir une rangée de carrés',r'''
On construit des carrés avec des allumettes de même longueur. Le premier carré est complet. Chaque nouveau carré est accolé au précédent et partage un côté avec lui. Les trois premières étapes sont dessinées.

[IMAGE_1]''',[
"Compter les allumettes aux étapes 1, 2 et 3. Combien en ajoute-t-on à chaque nouveau carré ? Expliquer le côté partagé.",
"Déterminer le nombre d'allumettes aux trois étapes suivantes et compléter les dessins.",
"Combien faut-il d'allumettes pour dix carrés accolés ? Justifier le nombre d'ajouts après le premier carré."
],[
('Compter sans doubler le côté commun','Le premier carré demande quatre côtés ; chaque carré suivant réutilise un côté déjà présent.',[('Trois étapes','Les nombres sont 4, 7 et 10. Chaque nouveau carré demande seulement trois allumettes supplémentaires.')],'Étapes 1 à 3 : 4, 7, 10 ; ajout constant de 3.'),
('Poursuivre selon la construction','Ajouter trois à chaque nouvelle étape.',[('Trois suites',r'$10+3=13$, $13+3=16$, $16+3=19$.'+'\n\n[IMAGE_2]')],'Étapes 4, 5, 6 : 13, 16, 19 allumettes.'),
('Compter les ajouts après le départ','De un carré à dix carrés, il y a neuf nouveaux carrés.',[('Calculer',r'$9\times3=27$, puis $4+27=31$.')],'Il faut 31 allumettes pour dix carrés accolés.')
],["4, 7, 10 ; ajouter 3.","13, 16, 19.","31 : quatre au départ puis neuf ajouts de trois."],"Le côté partagé appartient à deux carrés mais correspond à une seule allumette. Il n'y a que neuf ajouts après le premier de dix carrés.",'hard')
ex(4360,'Synthèse','Poursuivre un motif à ajouts variables',r'''
Un motif de points grandit : à l'étape 1, une ligne d'un point ; à chaque nouvelle étape, on ajoute en bas une ligne contenant un point de plus que la ligne précédente. Les trois premières étapes sont données.

[IMAGE_1]''',[
"Compter les points des trois motifs. Décrire les deux premiers ajouts.",
"Dessiner ou décrire les trois étapes suivantes et calculer leur nombre de points, en précisant chaque ajout.",
"Camille affirme qu'après le troisième motif il faut toujours ajouter trois points. Expliquer son erreur et vérifier la règle avec les étapes 4, 5 et 6."
],[
('Distinguer le total et la nouvelle ligne','Chaque étape garde toutes les lignes précédentes et en ajoute une nouvelle.',[('Trois motifs',r'Le premier contient 1 point ; le deuxième $1+2=3$ ; le troisième $3+3=6$. Les ajouts ont été 2, puis 3.')],'Totaux : 1, 3, 6 ; ajouts 2 puis 3.'),
('Ajouter le nombre de points de la nouvelle ligne','Les nouvelles lignes comptent quatre, cinq puis six points.',[('Trois étapes',r'$6+4=10$, $10+5=15$, $15+6=21$.'+'\n\n[IMAGE_2]')],'Étapes 4, 5, 6 : 10, 15, 21 points.'),
('Vérifier la construction, pas un seul écart','L’ajout de trois points correspondait seulement à la troisième ligne.',[('Expliquer','La règle impose ensuite une ligne de 4, puis 5, puis 6 points. Les ajouts changent : ce ne sont pas toujours trois points.'),('Contrôler',r'$10-6=4$, $15-10=5$, $21-15=6$.')],'Camille a tort : les ajouts suivants sont 4, 5 et 6.')
],["1, 3, 6 ; ajouts 2 puis 3.","10, 15, 21 ; ajouter 4, 5, 6.","L'ajout suit la taille de la nouvelle ligne, il n'est pas constant."],"Ne pas confondre le nombre total de points avec le nombre de points ajoutés. La règle décrite doit expliquer chaque étape.",'hard')
save('exercices.txt','\n===\n\n'.join(EX))
save('exercices_retires.txt','''4349 # Trous multiplicatifs — intégrés à 4348 avec trois types d’opérations.
4352 # Deux règles — intégré et enrichi dans 4351 et 4354.
4353 # Remonter une machine — intégré à 4350 avec exécution et contrôle.
4356 # Nombre caché — intégré à 4348, 4355 et aux problèmes algébriques.
4361 # Programme de déplacement — réservé au repérage et aux déplacements de 329 ; programmes numériques traités ici par 4350.
''')
print('316 rédigé : cours, fiche, dix exercices, trente questions.')
