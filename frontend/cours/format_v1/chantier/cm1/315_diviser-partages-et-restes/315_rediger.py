# -*- coding: utf-8 -*-
from pathlib import Path
import re
D=Path(__file__).resolve().parent
def save(name,t):
 t=re.sub(r'(?<=\d) (?=\d{3}(?:\D|$))','\u00a0',t.strip()+'\n');(D/name).write_text(t,encoding='utf8')
save('cours_316.txt',r'''
Titre: Diviser : partages et restes

<!-- optitab:1 -->
::: objectifs
- Distinguer le nombre de groupes et la quantité dans chaque groupe.
- Comprendre quotient, reste, multiples et diviseurs.
- Poser une division par un entier de 1 à 9, même avec un zéro au quotient.
- Interpréter les résultats et choisir une solution respectant plusieurs contraintes.
:::

## I. Deux questions pour une division

On distribue 28 jetons entre 4 enfants, en donnant autant à chacun. On cherche la **valeur d'une part** : $28\div4=7$ jetons par enfant. Si l'on range plutôt 28 jetons en paquets de 4, on cherche le **nombre de paquets** : il y en a 7. Le même calcul donne des réponses avec des unités différentes.

[IMAGE_1]

::: definition Partager ou regrouper
Dans un partage équitable, on connaît le nombre de parts et l'on cherche leur taille. Dans un regroupement, on connaît la taille des paquets et l'on cherche combien on peut en former. Lire la question avant de calculer.
:::

## II. Quotient entier et reste

::: definition Une division euclidienne
Pour répartir 77 objets par groupes de 3, on peut former 25 groupes complets et il reste 2 objets. On écrit $77=3\times25+2$. 77 est le **dividende**, 3 le **diviseur**, 25 le **quotient entier** et 2 le **reste**.
:::

[IMAGE_2]

::: propriete Deux vérifications indispensables
Le dividende doit être égal au diviseur multiplié par le quotient, plus le reste. Le reste doit être **positif ou nul et strictement inférieur au diviseur**. Ici $3\times25+2=77$ et $0\leq2<3$. Il ne reste pas assez d'objets pour un nouveau groupe complet.
:::

::: attention Une égalité peut être vraie sans terminer la division
$77=3\times24+5$ est exact, mais le reste 5 permet encore un groupe de 3. On obtient alors 25 groupes et un reste de 2. Une égalité seule ne suffit pas : il faut aussi vérifier la taille du reste. On ne divise jamais par zéro.
:::

::: exemple Un quotient nul
Avec seulement 3 objets, on ne peut former aucun paquet complet de 5. Le quotient vaut 0 et le reste vaut 3 : $3=5\times0+3$, avec $3<5$. Dans un partage de ces 3 objets entre 5 personnes en parts entières égales, chacune reçoit 0 objet et les 3 objets restent non distribués.
:::

## III. Poser une division, rang après rang

::: methode Partager, retirer, abaisser
Commencer à gauche par une quantité assez grande pour le diviseur. Chercher combien de fois il y entre, écrire ce chiffre au quotient, multiplier puis soustraire. Abaisser le chiffre suivant et recommencer. **Après le début du quotient, chaque chiffre abaissé doit produire un chiffre au quotient, même zéro.**
:::

[IMAGE_3]

::: exemple Le zéro du quotient
Pour 1 847 divisé par 6, commencer par 18 centaines. $18=6\times3$ : écrire 3 centaines au quotient, reste 0. Abaisser 4 dizaines : 4 est inférieur à 6, donc écrire **0 dizaine** au quotient. Abaisser ensuite 7 unités : les 4 dizaines et 7 unités font 47 unités. $47=6\times7+5$. Le quotient est **307**, le reste **5**.

Contrôle : $6\times307+5=1\,847$ et $5<6$.
:::

[IMAGE_4]

::: exemple Un dividende à cinq chiffres
Pour 27 436 divisé par 4 : 27 donne 6, reste 3 ; abaisser 4 donne 34, donc 8, reste 2 ; abaisser 3 donne 23, donc 5, reste 3 ; abaisser 6 donne 36, donc 9, reste 0. On obtient **6 859** et aucun reste. Contrôle : $4\times6\,859=27\,436$.
:::

## IV. Relier la division aux multiples

::: definition Une division qui tombe juste
Si le reste est nul, le diviseur est un **diviseur du dividende**, et le dividende est un **multiple du diviseur**. Comme $84=7\times12$, 7 est un diviseur de 84 et 84 un multiple de 7. Pour tester un diviseur de 1 à 10, chercher un produit exact ou examiner le reste.
:::

::: methode Encadrer entre deux multiples consécutifs
Pour 59 divisé par 7, $7\times8=56$ et $7\times9=63$. Donc $56<59<63$ : on peut former 8 groupes complets et le reste est $59-56=3$. Les deux multiples choisis doivent se suivre dans la table de 7.
:::

::: retenir Pair, impair et critères
Un entier pair est multiple de 2 : ses unités sont 0, 2, 4, 6 ou 8. Un entier impair ne l'est pas. Un multiple de 5 se termine par 0 ou 5 ; un multiple de 10 par 0. Ces critères testent seulement les diviseurs concernés, pas tous les autres.
:::

## V. Moitiés, quarts et estimation

::: methode Diviser par deux
La moitié est une des deux parts égales. Le double de 75 est 150 : la moitié de 150 est donc 75. On mémorise les moitiés des petits nombres pairs et de nombres ronds comme 70, 600 ou 1 200. Pour trouver le quart d'une quantité, on peut prendre la moitié puis encore la moitié.
:::

[IMAGE_5]

::: exemple Deux moitiés successives
La moitié de 364 est 182 ; la moitié de 182 est 91. Donc $364\div4=91$. Contrôle : $91\times4=364$.
:::

::: conseil Estimer puis vérifier
Pour $1\,596\div4$, prendre le nombre proche 1 600 : $1\,600\div4=400$. Le quotient recherché est proche de 400. Le calcul exact donne 399, car $399\times4=1\,596$. L'estimation ne remplace pas le contrôle exact.
:::

## VI. La question décide de la réponse

[IMAGE_6]

::: exemple Paquets complets ou tout emporter ?
Avec 146 objets et des boîtes de 8, on a $146=8\times18+2$. On remplit **18 boîtes complètes**, avec 2 objets restants. Pour emporter tous les objets, il faut **19 boîtes**, dont la dernière contient 2 objets. Il faudrait encore $8-2=6$ objets pour compléter cette dernière boîte. Si le reste avait été nul, aucune boîte supplémentaire ne serait nécessaire.
:::

::: methode Chercher une quantité maximale sous contraintes
Pour une fabrication, calculer combien de réalisations permet chaque ressource. Retenir la plus petite limite : toutes les ressources doivent suffire en même temps. Vérifier aussi pourquoi on ne peut pas en fabriquer une de plus.
:::

[IMAGE_7]

::: exemple Une ressource limitante
Pour un kit, il faut 1 sachet, 4 jetons rouges et 5 bleus. Avec 7 sachets, 29 rouges et 31 bleus, les limites sont 7 kits, 7 kits et 6 kits. On ne peut faire que **6 kits** : un septième demanderait 35 bleus alors qu'on en a 31. Les ressources restantes n'autorisent pas toujours un kit supplémentaire.
:::

::: retenir
Choisir ce qu'on partage et ce que représente le quotient. Contrôler la recomposition ET le reste. Un zéro au quotient garde son rang. Dans une réponse, préciser s'il s'agit de groupes complets, de la taille d'une part, de contenants nécessaires ou d'une quantité maximale.
:::
''')
save('fiche_254.txt',r'''
Titre: Diviser : partages et restes

<!-- optitab:1 -->
::: retenir Les quatre mots
Dividende : quantité de départ ; diviseur : nombre de parts ou taille d'un groupe ; quotient entier : quantité dans chaque part ou nombre de groupes complets ; reste : quantité non répartie. Vérifier : dividende = diviseur × quotient + reste, avec un reste positif ou nul et plus petit que le diviseur.
:::

::: methode Poser
De gauche à droite : partager, multiplier, soustraire, abaisser. Après le début du quotient, écrire un chiffre à chaque étape, y compris zéro si le nouveau nombre est trop petit. Le diviseur n'est jamais zéro.
:::

::: retenir Diviseurs et multiples
Reste nul : partage exact ; le diviseur est un diviseur du nombre de départ. Critères : unités paires pour 2 ; 0 ou 5 pour 5 ; 0 pour 10. Pour les autres diviseurs, chercher un produit ou vérifier le reste.
:::

::: methode Calculer et contrôler
Une moitié : deux parts égales. Un quart : deux moitiés successives. Estimer avec un nombre proche, puis recomposer pour contrôler le résultat exact.
:::

::: attention Interpréter
Dans un problème de rangement, le quotient compte les contenants complets ; un reste non nul peut imposer un contenant supplémentaire pour tout emporter. Sous plusieurs contraintes, retenir la plus petite limite et prouver qu'une réalisation de plus est impossible. Répondre avec l'unité demandée.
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
ex(4337,'Découverte','Partager ou former des paquets','''On dispose de 30 jetons. On compare deux façons de les répartir sans changer leur nombre.

[IMAGE_1]''',[
"On distribue les 30 jetons à cinq enfants, autant à chacun. Combien chaque enfant reçoit-il ? Que représente le nombre 5 ?",
"On range les 30 jetons dans des pochettes de cinq. Combien de pochettes complètes obtient-on ? Que représente maintenant le nombre 5 ?",
"On a ensuite 32 jetons à partager entre les cinq enfants. Combien chacun reçoit-il si les parts doivent être égales et entières ? Que reste-t-il ? Et si l'on n'avait que 3 jetons pour ces cinq enfants ?"
],[
('Chercher la taille d’une part','On connaît cinq destinataires ; la quantité donnée à chacun est inconnue.',[('Partager',r'$30\div5=6$, car $5\times6=30$. Le 5 compte les enfants.')],'Chaque enfant reçoit 6 jetons.'),
('Chercher le nombre de groupes','Cette fois, la taille de chaque pochette est connue.',[('Regrouper',r'$30\div5=6$ pochettes. Le 5 compte les jetons par pochette, pas les pochettes.'+'\n\n[IMAGE_2]')],'On obtient 6 pochettes complètes.'),
('Conserver des parts égales','Donner le même nombre entier à chaque enfant, puis compter les jetons non distribués.',[('Distribuer',r'$5\times6=30$ et $32-30=2$. Sept jetons chacun demanderaient $5\times7=35$ jetons, trop nombreux.'),('Moins de jetons que d’enfants',r'Avec 3 jetons, chacun reçoit 0 jeton et il en reste 3. $5\times0+3=3$, avec $3<5$. Les parts restent égales et entières.')],'Avec 32 : 6 chacun et reste 2. Avec 3 : 0 chacun et reste 3.')
],["6 jetons chacun ; 5 enfants.","6 pochettes ; 5 jetons par pochette.","Avec 32 : 6 chacun, reste 2 ; avec 3 : 0 chacun, reste 3."],"Le même quotient peut représenter des jetons par enfant ou un nombre de pochettes : l'unité dépend de la question.",'easy')
ex(4332,'Découverte','Avancer de multiple en multiple','''On utilise la table de 9. Les cinq lignes demandent les cinq premiers multiples strictement positifs.

[IMAGE_1]''',[
"Écrire les cinq premiers multiples de 9 non nuls et expliquer comment passer de l'un au suivant.",
"Encadrer 65 entre deux multiples consécutifs de 9. En déduire le nombre de groupes complets de 9 et le reste.",
"36 peut-il être un multiple de 4, de 6 et de 9 en même temps ? Justifier chaque réponse avec un produit."
],[
('Compter de neuf en neuf','Un multiple de 9 s’obtient en multipliant 9 par un entier.',[('Cinq résultats',r'$9\times1=9$, $9\times2=18$, $9\times3=27$, $9\times4=36$, $9\times5=45$.'+'\n\n[IMAGE_2]')],'9 ; 18 ; 27 ; 36 ; 45. On ajoute 9 à chaque étape.'),
('Trouver les deux voisins dans la table','Les multiples doivent être consécutifs dans la table de 9.',[('Encadrer',r'$9\times7=63$ et $9\times8=72$ ; $63<65<72$.'),('Reste',r'$65-63=2$. Donc $65=9\times7+2$, avec $2<9$.')],'7 groupes complets et 2 objets restants.'),
('Vérifier plusieurs produits','Un même entier peut appartenir à plusieurs tables.',[('Trois produits',r'$4\times9=36$, $6\times6=36$, $9\times4=36$.')],'Oui, 36 est multiple de chacun des trois nombres.')
],["9 ; 18 ; 27 ; 36 ; 45.","63 < 65 < 72 ; quotient 7, reste 2.","Oui : 4 × 9, 6 × 6 et 9 × 4."],"Ne pas confondre les multiples de 9 avec les nombres dont l'écriture contient le chiffre 9.",'easy')
ex(4336,'Découverte','Tester des diviseurs','''On cherche des partages exacts de 96 objets. Le tableau propose tous les diviseurs à tester entre 1 et 10.

[IMAGE_1]''',[
"6 est-il un diviseur de 96 ? Et 7 ? Justifier par une multiplication ou une division avec reste.",
"Trouver tous les diviseurs de 96 compris entre 1 et 10. Vérifier chaque réponse et expliquer pourquoi les autres nombres sont écartés.",
"Classer 348, 725 et 910 en pairs et impairs, puis indiquer lesquels sont multiples de 5 et de 10."
],[
('Chercher un reste nul','Un diviseur permet un partage sans objet restant.',[('Deux tests',r'$6\times16=96$ : 6 est un diviseur. $7\times13=91$, et $96-91=5$ : 7 n’est pas un diviseur.')],'6 convient ; 7 ne convient pas.'),
('Parcourir toute la liste','Tester chaque entier de 1 à 10 une seule fois.',[('Partages exacts',r'$1\times96=96$, $2\times48=96$, $3\times32=96$, $4\times24=96$, $6\times16=96$, $8\times12=96$.'),('Écarter les autres','La division par 5 laisse 1 ; par 7 laisse 5 ; par 9 laisse 6 ; par 10 laisse 6. Aucun de ces restes n’est nul.'+'\n\n[IMAGE_2]')],'Les diviseurs demandés sont 1, 2, 3, 4, 6 et 8.'),
('Lire les unités','Appliquer les critères de 2, 5 et 10.',[('Classer','348 et 910 sont pairs ; 725 est impair. 725 et 910 sont multiples de 5 ; seul 910 est multiple de 10.')],'Pairs : 348 et 910. Impair : 725. De 5 : 725 et 910 ; de 10 : 910.')
],["Oui pour 6 ; non pour 7.","1, 2, 3, 4, 6, 8.","Pairs 348 et 910 ; impair 725 ; de 5 : 725 et 910 ; de 10 : 910."],"Le chiffre des unités ne suffit pas à tester tous les diviseurs. Pour 3, 4, 6, 7, 8 ou 9, vérifier ici avec un produit ou un reste.",'easy')
ex(4335,'Entraînement','Terminer une division jusqu’au bon reste','''On veut diviser 95 par 4. Les deux nombres sont donnés dans la division à compléter.

[IMAGE_1]''',[
"Entre quelles dizaines consécutives se trouve le quotient entier ? Utiliser les produits de 4 par 20 et par 30.",
"Poser la division de 95 par 4. Nommer le dividende, le diviseur, le quotient et le reste, puis vérifier.",
r"Alex écrit $95=4\times22+7$. L'égalité est-elle exacte ? Donne-t-elle le quotient et le reste de la division euclidienne ? Corriger si nécessaire."
],[
('Encadrer la quantité de groupes','Comparer 95 à vingt groupes et à trente groupes de 4.',[('Deux repères',r'$4\times20=80$ et $4\times30=120$. $80<95<120$.')],'Le quotient entier est au moins 20 et strictement inférieur à 30.'),
('Partager puis abaisser','Dans 9 dizaines, on peut distribuer deux dizaines par groupe, avec une dizaine restante.',[('Deux chiffres',r'$9-8=1$ ; abaisser 5 donne 15. $15-12=3$ : le second chiffre du quotient est 3.'+'\n\n[IMAGE_2]'),('Contrôler',r'$4\times23+3=95$ et $3<4$.')],'Dividende 95 ; diviseur 4 ; quotient 23 ; reste 3.'),
('Vérifier les deux conditions','Une recomposition exacte ne suffit pas si le reste est trop grand.',[('Égalité',r'$4\times22+7=88+7=95$ : l’égalité est vraie.'),('Poursuivre',r'7 est supérieur à 4. On forme un groupe de plus : $22+1=23$, puis $7-4=3$.')],'Ce n’est pas une division terminée : quotient 23, reste 3.')
],["Au moins 20 et strictement moins de 30.","Quotient 23 ; reste 3 ; 95 = 4 × 23 + 3.","Égalité vraie mais reste trop grand ; corriger en 4 × 23 + 3."],"Toujours contrôler le reste en plus de l'égalité : il doit être plus petit que le diviseur.",'medium')
ex(4338,'Entraînement','Garder le zéro et tous les rangs','''Poser les deux divisions. Attention aux chiffres qui donnent zéro au quotient.

[IMAGE_1]

[IMAGE_2]''',[
"Diviser 4 069 par 8. Expliquer le rôle du zéro dans le quotient.",
"Diviser 43 875 par 6 en détaillant chaque nombre formé après avoir abaissé un chiffre.",
"Vérifier les deux résultats avec une multiplication, une addition du reste et une comparaison du reste au diviseur."
],[
('Ne pas sauter les dizaines','On commence par 40 centaines, car les 4 milliers seuls ne suffisent pas à former un millier dans chacune des huit parts.',[('Centaines',r'$40\div8=5$, reste 0.'),('Dizaines et unités',r'Abaisser 6 donne 6 dizaines : écrire 0 au quotient, car 6 est inférieur à 8. Abaisser 9 donne 69 unités. $69=8\times8+5$.'+'\n\n[IMAGE_3]')],'Le quotient est 508 et le reste 5. Sans le zéro, 58 n’aurait pas la bonne valeur.'),
('Avancer de gauche à droite','À chaque abaissement, garder le reste précédent et la valeur du nouveau rang.',[('Milliers et centaines',r'43 donne 7, car $6\times7=42$, reste 1. Abaisser 8 donne 18 ; $6\times3=18$, reste 0.'),('Dizaines et unités',r'Abaisser 7 donne 7 ; $6\times1=6$, reste 1. Abaisser 5 donne 15 ; $6\times2=12$, reste 3.'+'\n\n[IMAGE_4]')],'Le quotient est 7 312 et le reste 3.'),
('Recomposer exactement','Le produit compte les objets répartis ; ajouter ceux qui restent.',[('Première division',r'$8\times508=4\,064$ ; $4\,064+5=4\,069$ ; $5<8$.'),('Seconde division',r'$6\times7\,312=43\,872$ ; $43\,872+3=43\,875$ ; $3<6$.')],'Les deux dividendes sont retrouvés et les deux restes sont autorisés.')
],["508 ; reste 5, avec 0 dizaine au quotient.","7 312 ; reste 3.","8 × 508 + 5 = 4 069 ; 6 × 7 312 + 3 = 43 875."],"Après le début du quotient, ne pas passer directement au chiffre suivant quand une quantité est trop petite : écrire le zéro de position.",'medium')
ex(4341,'Entraînement','Calculer avec les moitiés','''Utiliser les doubles connus et les moitiés successives. Le schéma représente le calcul du quart de 248.

[IMAGE_1]''',[
"Donner les moitiés de 18, 70, 150, 600 et 1 200. Vérifier par les doubles.",
"Calculer la moitié de 860, puis le quart de 248 en prenant deux moitiés successives.",
"Estimer 1 596 divisé par 4 avec le nombre proche 1 600, puis calculer exactement avec deux moitiés. Comparer à l'estimation."
],[
('Retrouver le double correspondant','Chercher le nombre qui, doublé, redonne la quantité.',[('Cinq moitiés',r'$9\times2=18$ ; $35\times2=70$ ; $75\times2=150$ ; $300\times2=600$ ; $600\times2=1\,200$.')],'9 ; 35 ; 75 ; 300 ; 600.'),
('Prendre une ou deux moitiés','Le quart est obtenu en partageant en deux puis encore en deux.',[('Moitié',r'$860\div2=430$ ; $430\times2=860$.'),('Quart',r'$248\div2=124$, puis $124\div2=62$.'+'\n\n[IMAGE_2]')],'La moitié est 430 ; le quart est 62.'),
('Distinguer estimation et valeur exacte','Un nombre proche aide à prévoir la taille de la réponse.',[('Estimer',r'$1\,600\div4=400$.'),('Calculer',r'$1\,596\div2=798$, puis $798\div2=399$. $399\times4=1\,596$.')],'Estimation : 400 ; valeur exacte : 399, une unité de moins.')
],["9 ; 35 ; 75 ; 300 ; 600.","430 ; 62.","Environ 400, exactement 399."],"La moitié de la moitié donne un quart. Ne pas prendre seulement une moitié quand quatre parts sont demandées.",'medium')
ex(4342,'Problème','Distinguer boîtes pleines et boîtes nécessaires','''Une ferme doit ranger **254 œufs**. Chaque boîte possède **6 places**, pour un œuf chacune. Aucun œuf ne doit être cassé ni partagé.

[IMAGE_1]''',[
"Combien de boîtes complètes peut-on remplir ? Combien d'œufs reste-t-il ?",
"Combien faut-il de boîtes au minimum pour emporter tous les œufs ? Expliquer ce que contient la dernière.",
"Combien d'œufs faudrait-il ajouter pour que toutes ces boîtes soient complètes ? Vérifier le nouveau total."
],[
('Compter les groupes complets','Diviser le nombre d’œufs par la capacité d’une boîte.',[('Calculer',r'$6\times42=252$ ; $254-252=2$. Donc $254=6\times42+2$.')],'42 boîtes complètes et 2 œufs restants.'),
('Emporter aussi le reste','Les deux œufs restants ont besoin d’une boîte supplémentaire.',[('Ajouter un contenant',r'$42+1=43$ boîtes. La dernière contient seulement 2 œufs.'+'\n\n[IMAGE_2]')],'Il faut au minimum 43 boîtes.'),
('Compléter la dernière boîte','Il y a six places, dont deux déjà occupées.',[('Compléter',r'$6-2=4$ œufs à ajouter.'),('Vérifier',r'$254+4=258$, et $43\times6=258$.')],'Il faut ajouter 4 œufs.')
],["42 boîtes pleines ; reste 2.","43 boîtes pour tout emporter.","4 œufs ; total 258."],"Le quotient ne répond pas toujours à la question du nombre de contenants nécessaires : un reste non nul impose ici une boîte en plus.",'hard')
ex(4344,'Problème','Fabriquer le maximum de bracelets','''Pour fabriquer un bracelet, il faut **1 fil, 6 perles rouges, 4 bleues et 3 vertes**. On dispose de **11 fils, 58 rouges, 47 bleues et 35 vertes**. Les pièces restantes ne peuvent pas remplacer une autre couleur.

[IMAGE_1]''',[
"Calculer le nombre de bracelets complets permis séparément par chaque ressource.",
"Combien de bracelets complets peut-on fabriquer au maximum ? Expliquer quelle ressource limite la fabrication et pourquoi un bracelet de plus est impossible.",
"Après cette fabrication maximale, combien reste-t-il de fils et de perles de chaque couleur ? Vérifier les consommations."
],[
('Calculer quatre limites','Chaque ressource doit fournir sa quantité pour chaque bracelet.',[('Fils et rouges',r'11 fils permettent 11 bracelets. $58=6\times9+4$ : les rouges en permettent 9.'),('Bleues et vertes',r'$47=4\times11+3$ : les bleues en permettent 11. $35=3\times11+2$ : les vertes en permettent 11.')],'Limites : 11 ; 9 ; 11 ; 11 bracelets.'),
('Respecter toutes les contraintes','La plus petite limite s’impose aux autres.',[('Maximum','Les rouges limitent la fabrication à 9 bracelets.'+'\n\n[IMAGE_2]'),('Impossible au-delà',r'10 bracelets demanderaient $10\times6=60$ perles rouges, mais il n’y en a que 58.')],'Le maximum est 9 bracelets complets.'),
('Déduire les consommations','Multiplier le nombre de bracelets par chaque besoin, puis retirer du stock.',[('Fils et rouges',r'$11-9=2$ fils. $9\times6=54$ ; $58-54=4$ rouges.'),('Bleues et vertes',r'$9\times4=36$ ; $47-36=11$ bleues. $9\times3=27$ ; $35-27=8$ vertes.')],'Il reste 2 fils, 4 rouges, 11 bleues et 8 vertes.')
],["11 ; 9 ; 11 ; 11 bracelets.","9 au maximum ; manque de rouges pour un dixième.","2 fils ; 4 rouges ; 11 bleues ; 8 vertes."],"Ne pas retenir la plus grande limite : toutes les ressources doivent suffire en même temps.",'hard')
ex(4343,'Problème','Revenir à la quantité la plus petite','''Une grande boîte contient **384 images**. Une petite boîte en contient **quatre fois moins**. On réunit le contenu d'une grande et d'une petite boîte, puis on le partage équitablement entre six enfants.

[IMAGE_1]''',[
"Combien d'images contient la petite boîte ? Justifier l'opération et vérifier la comparaison.",
"Combien d'images a-t-on réunies avec les deux boîtes ?",
"Combien d'images chaque enfant reçoit-il ? Vérifier qu'il n'y a pas de reste."
],[
('Trouver une des quatre parts','La grande boîte contient quatre quantités égales à celle de la petite.',[('Partager',r'$384\div4=96$. Contrôle : $96\times4=384$.'+'\n\n[IMAGE_2]')],'La petite boîte contient 96 images.'),
('Réunir les quantités','Ajouter le contenu de la grande et de la petite boîte.',[('Total',r'$384+96=480$.')],'On a réuni 480 images.'),
('Faire un partage exact','Diviser le total entre les six enfants.',[('Partager',r'$480\div6=80$. Vérification : $6\times80=480$, donc reste nul.')],'Chaque enfant reçoit 80 images ; il n’en reste aucune.')
],["96 images.","480 images.","80 chacun ; reste nul."],"« Quatre fois moins » demande ici de diviser par quatre, pas de soustraire quatre images.",'hard')
ex(4345,'Synthèse','Trouver un entier sous plusieurs conditions','''Un entier est **strictement entre 160 et 190**, multiple de 5, pair, et laisse un reste de 5 lorsqu'on le divise par 7.

[IMAGE_1]''',[
"Lister les multiples de 5 de l'intervalle, puis ne garder que les nombres pairs.",
"Tester la division par 7 des candidats restants. Trouver l'entier qui respecte toutes les conditions et prouver qu'il est unique.",
"Si l'on ajoute 7 à cet entier, que deviennent le quotient et le reste de sa division par 7 ? Expliquer et vérifier."
],[
('Appliquer les conditions dans l’ordre','Les bornes ne sont pas incluses.',[('Première liste','Les multiples de 5 sont 165, 170, 175, 180 et 185.'),('Pairs','Les nombres pairs restants sont 170 et 180.')],'Les candidats sont 170 et 180.'),
('Examiner les restes','Un seul candidat doit laisser exactement cinq unités.',[('Tester',r'$170=7\times24+2$ et $180=7\times25+5$.'+'\n\n[IMAGE_2]'),('Conclure','170 ne convient pas ; 180 convient. La liste de départ était complète, donc il n’y a pas d’autre solution.')],'L’unique entier est 180.'),
('Ajouter un groupe complet','Ajouter sept objets permet un groupe de plus sans modifier les objets restants.',[('Vérifier',r'$180+7=187$ ; $187=7\times26+5$ et $5<7$.')],'Le quotient passe de 25 à 26 ; le reste demeure 5.')
],["170 et 180 après le tri.","180 uniquement ; quotient 25 et reste 5.","187 : quotient 26, reste 5."],"Un exemple qui convient ne prouve pas qu'il est seul : établir la liste de tous les candidats puis les tester.",'hard')
save('exercices.txt','\n===\n\n'.join(EX))
save('exercices_retires.txt','''4333 # Pair ou impair — intégré au test complet 4336 et à la synthèse 4345.
4334 # Multiples de 5 et de 10 — intégré à 4336 et 4345.
4339 # Encadrer par des multiples — intégré à 4332 avec interprétation quotient/reste.
4340 # Reste trop grand — intégré à 4335, avec égalité vraie mais division non terminée.
4346 # Toujours vrai — remplacé par une synthèse complète sur plusieurs contraintes et preuve d’unicité.
''')
print('315 rédigé : cours, fiche, dix exercices, trente questions.')
