from pathlib import Path
D=Path(__file__).resolve().parent
def doc(n,s):(D/n).write_text(s.strip()+'\n',encoding='utf8')
doc('cours_331.txt',r'''
Titre: La proportionnalité

<!-- optitab:1 -->
::: objectifs
- Reconnaître une situation de proportionnalité et ses conditions.
- Expliquer « autant de fois plus » ou « autant de fois moins ».
- Utiliser directement le même lien multiplicatif entre deux quantités.
- Justifier une réponse et repérer un contre-exemple.
:::

## I. Deux grandeurs qui suivent la même multiplication

Quatre livres identiques pèsent ensemble 6 kg. Si l'on prend trois groupes de ces quatre livres, on a trois fois autant de livres et trois fois la masse : douze livres pèsent 18 kg.

::: definition La proportionnalité
Deux grandeurs sont **proportionnelles** lorsque multiplier une quantité de l'une par un nombre multiplie la quantité correspondante de l'autre par le même nombre. Deux fois autant d'objets identiques, c'est deux fois leur masse ; trois fois autant, c'est trois fois leur masse.
:::

[IMAGE_1]

::: attention Les conditions comptent
Les objets doivent être identiques ; pour un prix, le tarif doit rester le même, sans réduction particulière ni frais fixes. La taille d'un enfant n'est pas proportionnelle à son âge : deux fois plus âgé ne signifie pas deux fois plus grand. Deux grandeurs qui augmentent ensemble ne sont pas forcément proportionnelles.
:::

## II. Dire le lien avant de calculer

::: methode Un lien direct
1. Nommer les deux grandeurs et leurs unités.
2. Comparer la quantité demandée à la quantité connue, dans la même unité.
3. Dire « il y en a trois fois autant », ou « c'est la moitié », par exemple.
4. Appliquer le même changement à la quantité correspondante.
5. Répondre avec l'unité et vérifier le sens du résultat.
:::

::: exemple Trois fois autant de livres
Douze livres représentent trois groupes de quatre. La masse est donc trois fois celle des quatre livres : $6\times3=18$ kg. On utilise directement le groupe connu, sans calculer la masse d'un seul livre.
:::

::: methode Une quantité plus petite
Prendre la moitié d'une quantité demande aussi la moitié de la quantité correspondante. Dix étiquettes coûtent 8 euros au même tarif ; cinq étiquettes, c'est la moitié de dix, donc elles coûtent $8\div2=4$ euros.
:::

[IMAGE_2]

::: attention Ajouter le même nombre n'est pas la règle
Si le nombre d'objets passe de quatre à douze, on ne rajoute pas simplement huit kilogrammes ou huit euros. On cherche combien de fois la quantité change, puis on applique ce même nombre de fois à l'autre grandeur.
:::

## III. Reconnaître une situation qui ne convient pas

::: methode Chercher un contre-exemple
Dans une situation proportionnelle, si une quantité double, l'autre doit doubler. Un seul cas où cela ne fonctionne pas suffit à réfuter la proportionnalité. À l'inverse, un seul double réussi ne prouve pas la règle pour toutes les quantités : il faut connaître les conditions de la situation.
:::

::: exemple Une part fixe
Un club demande 5 euros d'inscription, payés une seule fois, puis 3 euros par séance. Deux séances coûtent $5+2\times3=11$ euros ; quatre séances coûtent $5+4\times3=17$ euros. Le nombre de séances double, mais le total ne devient pas $11\times2=22$ euros : le prix total n'est pas proportionnel au nombre de séances.
:::

[IMAGE_3]

## IV. Garder des unités cohérentes

::: methode Convertir avant de comparer
Pour chercher combien de fois une longueur change, exprimer les deux longueurs dans la même unité. On ne peut pas comparer directement les nombres 2 et 50 si l'un désigne des mètres et l'autre des centimètres.
:::

::: exemple Des baguettes identiques
Cinq baguettes mises bout à bout mesurent 50 cm. Deux mètres font 200 cm ; $50\times4=200$. Il faut quatre fois autant de baguettes : $5\times4=20$ baguettes. Une conversion d'unité prépare le raisonnement ; un seul lien multiplicatif relie les deux quantités.
:::

[IMAGE_4]

::: retenir
Lire les conditions, nommer les grandeurs et mettre les unités en accord. Expliquer « autant de fois plus » ou « autant de fois moins », puis appliquer ce même lien à l'autre grandeur. Si le résultat augmente alors que la quantité diminue au même tarif, reprendre le raisonnement.
:::
''')
doc('fiche_269.txt',r'''
Titre: La proportionnalité

<!-- optitab:1 -->
::: definition Même nombre de fois
Dans une situation de proportionnalité, trois fois autant d'une grandeur donne trois fois autant de l'autre. La moitié de l'une donne la moitié de l'autre. Les conditions restent identiques.
:::

[IMAGE_1]

::: methode Expliquer puis calculer
Nommer les deux grandeurs. Comparer les quantités dans la même unité. Chercher le lien direct : double, triple, moitié… Appliquer le même lien à l'autre grandeur et répondre avec l'unité.
:::

::: attention
Deux grandeurs qui augmentent ensemble ne sont pas forcément proportionnelles. Un abonnement ou une part fixe peut empêcher la règle. Un double qui ne fonctionne pas fournit un contre-exemple ; un seul double réussi ne garantit pas tous les cas.
:::

::: retenir
Justifier avec une phrase : « Il y a trois fois autant de livres identiques, donc la masse est trois fois plus grande. » Vérifier unités, conditions et sens du résultat.
:::
''')
EX=[]
def ex(oid,title,diff,s,qs,ans,err):
 st=[]
 for j,(h,m,ss,res) in enumerate(qs,1):
  st += [f'## Question {j} : {h}','','::: methode',m,':::','']
  for sh,body in ss:st+=['::: etape '+sh,body,':::','']
  st+=['::: resultat',res,':::','']
 EX.append(f'=== {title}\nId: {oid}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n'+s.strip()+'\n\nÉtapes:\n<!-- optitab:1 -->\n'+'\n'.join(st)+'\n::: attention Erreur fréquente\n'+err+'\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {a}' for j,a in enumerate(ans,1)))
ex(4557,'Découverte - Reconnaître les conditions utiles','easy',r'''
On étudie trois situations : des boîtes identiques dont on additionne les masses, sans emballage supplémentaire ; l'âge et la taille d'un enfant ; le prix de billets identiques vendus au même tarif, sans réduction ni frais fixes.

[IMAGE_1]

1. Pour les boîtes, la masse totale est-elle proportionnelle au nombre de boîtes ? Justifier avec un double.
2. L'âge et la taille sont-ils proportionnels ? Suffit-il de dire que les deux augmentent ?
3. Le prix des billets est-il proportionnel à leur nombre dans les conditions annoncées ? Pourquoi faudrait-il réexaminer la situation avec des frais fixes ?
''',[
('Répéter un objet identique','Deux groupes identiques ont deux fois la masse d’un groupe.',[('Boîtes','Oui. En prenant deux fois autant de boîtes identiques, on prend deux fois chaque masse ; le total double. La condition « sans emballage supplémentaire » évite d’ajouter une masse fixe.')],'Oui pour les boîtes identiques.'),
('Tester le sens de la relation','Augmenter ensemble ne signifie pas être multiplié par le même nombre.',[('Croissance','Non. Un enfant deux fois plus âgé n’est pas forcément deux fois plus grand. Le simple fait que la taille et l’âge augmentent ne prouve pas la proportionnalité.')],'Non pour l’âge et la taille.'),
('Lire tout le tarif','Les conditions garantissent ou empêchent la règle.',[('Billets','Oui au tarif annoncé : doubler les billets double leur prix. Des frais fixes payés une seule fois ne seraient pas doublés avec les billets ; il faudrait alors tester le prix total.\n\n[IMAGE_2]')],'Oui pour les billets au tarif donné ; vérifier en présence de frais fixes.')],['Boîtes : oui, masse double si le nombre double.','Âge et taille : non.','Billets : oui dans ces conditions ; frais fixes à examiner.'],'Une réponse « oui » doit expliquer les conditions ; le mot « prix » à lui seul ne garantit pas la proportionnalité.')
ex(4558,'Découverte - Multiplier le prix du groupe connu','easy',r'''
Au marché, 2 kg de pommes coûtent 3,60 euros. Les pommes sont vendues au même tarif quelle que soit la masse, sans frais supplémentaires. On cherche le prix de 6 kg.

[IMAGE_1]

1. Quelles sont les deux grandeurs ? Combien de groupes de 2 kg représentent 6 kg ?
2. Calculer le prix de 6 kg en utilisant directement le prix connu. Expliquer le lien avec une phrase.
3. Sami propose 7,60 euros parce qu'il ajoute 4 euros quand la masse augmente de 4 kg. Expliquer son erreur et vérifier le sens du prix obtenu.
''',[
('Comparer les masses entre elles','Le changement de masse indique le changement de prix.',[('Groupes',r'Les grandeurs sont la masse en kilogrammes et le prix en euros. $2\times3=6$ : 6 kg représentent trois groupes de 2 kg.')],'Trois fois autant de pommes.'),
('Appliquer le même nombre de fois','Le tarif identique rend les prix proportionnels aux masses.',[('Prix',r'Il y a trois fois autant de pommes, donc le prix est trois fois plus grand : $3{,}60\times3=10{,}80$ euros.'+'\n\n[IMAGE_2]')],'6 kg coûtent 10,80 euros.'),
('Distinguer ajout et multiplication','Quatre kilogrammes et quatre euros ne représentent pas le même changement.',[('Diagnostic','Sami ajoute le même nombre dans deux unités différentes. Il fallait tripler le prix du groupe connu. Le prix de 6 kg est bien supérieur à celui de 2 kg ; il correspond à trois groupes identiques.')],'Sami se trompe ; le prix doit être triplé.')],['Masse et prix ; 3 groupes de 2 kg.','10,80 euros.','Ajouter 4 euros ne traduit pas le triplement de la masse.'],'Ne pas mélanger les nombres de kilogrammes avec les nombres d’euros : chercher le nombre de fois.')
ex(4559,'Découverte - Adapter tous les ingrédients','easy',r'''
Pour 4 personnes, une recette utilise 150 g de farine, 2 œufs et 25 cL de lait. On veut la préparer pour 12 personnes en gardant les mêmes portions.

[IMAGE_1]

1. Quel lien relie 12 personnes à 4 personnes ? Pourquoi doit-on appliquer ce même lien à chaque ingrédient ?
2. Donner les trois quantités nécessaires pour 12 personnes, avec leurs unités.
3. Léa propose 450 g de farine, 6 œufs et 50 cL de lait. Quelle quantité faut-il corriger ? Expliquer sans modifier les autres.
''',[
('Garder les portions identiques','Chaque personne doit recevoir la même part de recette.',[('Lien',r'$4\times3=12$ : il y a trois fois autant de personnes. Chaque quantité d’ingrédient doit donc être triplée pour garder les proportions.')],'Tripler les trois ingrédients.'),
('Multiplier chaque quantité une fois','Utiliser directement les quantités pour quatre personnes.',[('Farine',r'$150\times3=450$ g.'),('Œufs et lait',r'$2\times3=6$ œufs ; $25\times3=75$ cL de lait.'+'\n\n[IMAGE_2]')],'450 g de farine, 6 œufs et 75 cL de lait.'),
('Contrôler le même changement partout','Un ingrédient seulement doublé ne suit pas la recette triplée.',[('Correction','La farine et les œufs conviennent. Le lait a seulement été doublé : 50 cL ne correspond pas à trois fois 25 cL. Il faut 75 cL, sans changer 450 g et 6 œufs.')],'Corriger le lait : 75 cL.')],['12 personnes, c’est 3 fois 4 ; tout tripler.','450 g ; 6 œufs ; 75 cL.','Remplacer 50 cL par 75 cL.'],'Ne pas multiplier un ingrédient par un autre nombre de fois que les autres.')
ex(4562,'Entraînement - Prendre la moitié du prix','medium',r'''
600 g de cerises coûtent 9 euros. Le prix est proportionnel à la masse. On veut en acheter 300 g.

[IMAGE_1]

1. Comment 300 g se comparent-ils à 600 g ? Le prix demandé doit-il être plus grand ou plus petit que 9 euros ?
2. Trouver le prix de 300 g. On peut convertir les euros en centimes pour effectuer le partage.
3. Vérifier en réunissant deux achats de 300 g. Le prix de 18 euros proposé par Tom pour 300 g est-il possible à ce tarif ?
''',[
('Lire le sens du changement','Acheter la moitié au même tarif coûte la moitié.',[('Quantité',r'$600\div2=300$ g. La masse est partagée en deux ; le prix doit être partagé en deux aussi, donc diminuer.')],'300 g représentent la moitié de 600 g.'),
('Partager en centimes','Un euro contient cent centimes.',[('Prix',r'9 euros font 900 centimes. $900\div2=450$ centimes, soit 4 euros et 50 centimes.'+'\n\n[IMAGE_2]')],'300 g coûtent 4,50 euros.'),
('Refaire le double comme contrôle','Deux moitiés reconstituent le groupe connu.',[('Vérification',r'Deux achats de 300 g font 600 g ; $4{,}50\times2=9$ euros. Tom a doublé au lieu de prendre la moitié : 18 euros est supérieur à 9 euros alors qu’il achète moins.')],'Contrôle réussi ; 18 euros est incorrect.')],['La moitié ; prix plus petit.','4,50 euros.','Deux achats font 9 euros ; 18 euros ne convient pas.'],'« Deux fois moins » signifie ici prendre la moitié, pas retirer deux euros.')
ex(4564,'Entraînement - Tenir compte d’un arrêt','medium',r'''
Un train miniature parcourt 18 m en 3 minutes. Quand il roule, il garde exactement la même allure. On étudie d'abord 9 minutes de marche sans arrêt.

[IMAGE_1]

1. Quelles grandeurs sont proportionnelles lorsque le train roule sans arrêt ? Quel lien relie 9 minutes à 3 minutes ?
2. Quelle distance parcourt-il en ces 9 minutes sans arrêt ? Justifier.
3. Sur une autre période de 9 minutes, il reste arrêté 3 minutes. Combien de minutes roule-t-il réellement et quelle distance parcourt-il ? Peut-on encore tripler 18 m ?
''',[
('Identifier la condition de régularité','L’allure doit rester la même pendant toute la durée utilisée.',[('Lien',r'La durée de marche et la distance sont proportionnelles à allure constante. $3\times3=9$ minutes : la durée sans arrêt est triplée.')],'Durée de marche et distance ; durée triplée.'),
('Appliquer le même changement à la distance','Trois fois plus de temps de marche donne trois fois la distance.',[('Distance',r'$18\times3=54$ m.'+'\n\n[IMAGE_2]')],'54 m en 9 minutes sans arrêt.'),
('Séparer arrêt et marche','La durée totale n’est pas toujours la durée de déplacement.',[('Temps réel',r'$9-3=6$ minutes de marche. Six minutes représentent deux fois trois minutes ; $18\times2=36$ m. On ne peut pas tripler 18 m en utilisant les minutes d’arrêt.')],'6 minutes de marche ; 36 m.')],['Durée de marche et distance ; 9 min est le triple de 3 min.','54 m sans arrêt.','6 min de marche ; 36 m avec cet arrêt.'],'Vérifier que le temps donné correspond bien à du déplacement, sans inclure une pause.')
ex(4566,'Entraînement - Séparer une part fixe','medium',r'''
Une piscine demande 6 euros d'inscription, payés une seule fois, puis 2 euros par entrée. On compare les dépenses totales pour 3 entrées et 6 entrées.

[IMAGE_1]

1. Calculer les deux dépenses totales, en séparant inscription et entrées.
2. Le nombre d'entrées double. La dépense totale double-t-elle ? Conclure sur la proportionnalité et justifier.
3. Si l'on étudiait seulement le prix des entrées, sans l'inscription, retrouverait-on la proportionnalité ? Donner les deux montants pour vérifier.
''',[
('Calculer les deux composantes','L’inscription n’est payée qu’une fois dans chaque situation.',[('Trois entrées',r'Les entrées seules coûtent $3\times2=6$ euros ; avec inscription, $6+6=12$ euros.'),('Six entrées',r'Les entrées seules coûtent $6\times2=12$ euros ; avec inscription, $6+12=18$ euros.'+'\n\n[IMAGE_2]')],'3 entrées : 12 euros ; 6 entrées : 18 euros.'),
('Tester le double','Si le total était proportionnel, il doublerait avec les entrées.',[('Contre-exemple',r'Le double de 12 euros est $12\times2=24$ euros. On obtient pourtant 18 euros pour six entrées : le total n’est pas proportionnel au nombre d’entrées.')],'Non : 18 euros n’est pas le double de 12 euros.'),
('Retirer la part fixe du raisonnement','Le tarif de chaque entrée reste le même.',[('Entrées seules','Sans inscription, les montants sont 6 euros et 12 euros. Le nombre d’entrées double et leur prix double ; avec le tarif de 2 euros par entrée, la proportionnalité s’applique au prix des entrées seules.')],'Oui pour les entrées seules : 6 et 12 euros.')],['12 euros ; 18 euros.','Non proportionnel : le double aurait été 24 euros.','Entrées seules : oui, 6 et 12 euros.'],'Doubler tout le prix de trois entrées doublerait aussi l’inscription, qui n’est pourtant payée qu’une fois.')
ex(4567,'Problème - Chercher le temps à partir du volume','hard',r'''
Une pompe à débit constant fournit 24 L d'eau en 6 minutes, sans interruption. On veut obtenir 72 L dans un réservoir de 80 L initialement vide.

[IMAGE_1]

1. Combien de groupes de 24 L représentent 72 L ? Quelle grandeur faut-il maintenant trouver ?
2. Combien de temps faut-il pour obtenir 72 L ? Expliquer comment la proportionnalité fonctionne dans ce sens.
3. Le réservoir suffit-il ? Quelle capacité restera disponible ? Pourquoi faut-il arrêter la pompe au volume demandé ?
''',[
('Comparer les volumes','Le nombre de fois s’applique aussi quand on cherche une durée.',[('Lien',r'$24\times3=72$ L. Le volume demandé est trois fois le volume connu. On cherche la durée correspondante, en minutes.')],'Trois groupes ; chercher la durée.'),
('Multiplier la durée connue','À débit constant, trois fois le volume demande trois fois le temps.',[('Temps',r'$6\times3=18$ minutes.'+'\n\n[IMAGE_2]')],'18 minutes pour 72 L.'),
('Vérifier la capacité','Le volume demandé doit rester inférieur à la capacité.',[('Réservoir',r'72 L est inférieur à 80 L ; il reste $80-72=8$ L de capacité disponible. Le réservoir suffit. Si la pompe continue, elle ajoute encore de l’eau et dépasse le volume demandé, puis pourrait faire déborder le réservoir.')],'Oui ; 8 L de capacité disponible.')],['72 L est le triple de 24 L ; chercher le temps.','18 minutes.','Oui ; marge de 8 L.'],'Ne pas diviser le temps parce que le volume augmente : ici, un plus grand volume exige plus de temps.')
ex(4569,'Problème - Comparer deux offres pour la même quantité','hard',r'''
Chez Amandine, 6 petits pains identiques coûtent 9 euros. Chez Basile, 12 de ces petits pains coûtent 17,40 euros. Dans chaque magasin, le tarif est proportionnel au nombre de pains, sans frais supplémentaires.

[IMAGE_1]

1. Combien coûtent 12 pains chez Amandine ? Expliquer pourquoi il n'est pas nécessaire de chercher le prix d'un seul pain.
2. Où 12 pains coûtent-ils le moins cher ? Quelle économie réalise-t-on ?
3. Zoé dit : « 9 euros est inférieur à 17,40 euros, donc Amandine est moins chère. » Pourquoi son argument ne compare-t-il pas les offres correctement ?
''',[
('Prendre deux groupes connus','Douze pains représentent directement deux groupes de six.',[('Même quantité',r'$6\times2=12$ pains ; le prix double : $9\times2=18$ euros. Le groupe de six suffit pour calculer.')],'12 pains coûtent 18 euros chez Amandine.'),
('Comparer des quantités identiques','Les deux prix portent maintenant sur douze pains.',[('Choix',r'Basile demande 17,40 euros, moins que 18 euros. L’économie vaut $18-17{,}40=0{,}60$ euro.'+'\n\n[IMAGE_2]')],'Basile ; économie de 0,60 euro.'),
('Lire ce que représente chaque prix','Un prix de lot n’a de sens qu’avec le nombre d’objets du lot.',[('Argument','Zoé compare le prix de six pains au prix de douze pains. Il faut comparer le même nombre de pains. Pour douze, les montants sont 18 euros et 17,40 euros, donc Basile est moins cher.')],'Comparer 12 pains dans chaque magasin.')],['18 euros, en doublant le groupe de six.','Basile ; 0,60 euro d’économie.','Zoé compare deux quantités différentes.'],'Le lot au prix affiché le plus petit ne contient pas forcément la même quantité : remettre les offres en accord avant de choisir.')
ex(4571,'Problème - Distinguer le contour et la surface','hard',r'''
Un carré a 2 carreaux de côté. Un autre a 4 carreaux de côté. Les carreaux ont la même taille. Compter les contours en côtés de carreaux et les surfaces en carreaux, sans utiliser de formule d'aire à apprendre.

[IMAGE_1]

1. Quel changement a subi le côté ? Compter les deux périmètres ; le contour suit-il le même changement ?
2. Compter les carreaux des deux surfaces. La surface a-t-elle seulement doublé ?
3. À partir de ces résultats, expliquer pourquoi doubler le côté ne permet pas de dire que toutes les grandeurs de la figure doublent. Pour le périmètre, justifier avec les quatre côtés.
''',[
('Suivre les quatre côtés du contour','Chaque côté du second carré est deux fois plus long.',[('Périmètres',r'Le côté double de 2 à 4 carreaux. Premier contour : $2+2+2+2=8$ unités de longueur. Second : $4+4+4+4=16$. Le contour double aussi.')],'Périmètres : 8 et 16 unités ; double.'),
('Compter les carreaux entiers','Le dessin permet de compter par rangées.',[('Surfaces',r'Le petit carré contient deux rangées de deux carreaux : $2\times2=4$. Le grand contient quatre rangées de quatre : $4\times4=16$. Comme $4\times4=16$, la surface est multipliée par quatre, pas par deux.'+'\n\n[IMAGE_2]')],'Surfaces : 4 et 16 carreaux ; multipliée par 4.'),
('Nommer la grandeur qui varie','Un même changement de côté peut agir différemment sur d’autres grandeurs.',[('Conclusion','Le périmètre suit le doublement : chacun des quatre côtés est doublé, donc leur somme aussi. La surface ne suit pas la même règle, puisque 4 carreaux deviennent 16. Ce contre-exemple suffit à montrer qu’elle n’est pas proportionnelle au côté.')],'Périmètre proportionnel au côté ; surface non proportionnelle au côté.')],['Côté doublé ; contours 8 puis 16.','4 puis 16 carreaux : surface multipliée par 4.','Les deux grandeurs ne suivent pas la même règle.'],'Une figure deux fois plus large et deux fois plus haute ne contient pas seulement deux fois plus de carreaux.')
ex(4570,'Synthèse - Convertir avant de chercher le nombre de fois','hard',r'''
Vingt éléments de ruban identiques, mis bout à bout sans espace ni chevauchement, mesurent 80 cm. On veut une guirlande de 8 m faite de ces mêmes éléments.

[IMAGE_1]

1. Exprimer la longueur demandée dans la même unité que la longueur connue. Pourquoi comparer directement 8 et 80 serait-il trompeur ?
2. Combien de fois la longueur demandée contient-elle 80 cm ? Justifier par une multiplication.
3. Combien d'éléments faut-il ? Expliquer le lien entre longueur totale et nombre d'éléments, puis contrôler que le résultat est plus grand que vingt.
''',[
('Mettre les unités en accord','Les nombres ne représentent pas la même longueur si leurs unités diffèrent.',[('Conversion',r'Un mètre fait 100 cm ; $8\times100=800$ cm. Comparer 8 et 80 sans unités ferait croire que la longueur diminue, alors que 8 m est plus long que 80 cm.')],'8 m = 800 cm.'),
('Chercher le lien direct','Utiliser le groupe de longueur déjà connu.',[('Nombre de fois',r'$80\times10=800$ : la guirlande demandée est dix fois plus longue.')],'Dix fois la longueur connue.'),
('Appliquer le même lien au nombre d’éléments','Des éléments identiques mis bout à bout rendent la longueur proportionnelle à leur nombre.',[('Quantité',r'Une longueur dix fois plus grande demande dix fois autant d’éléments : $20\times10=200$. Deux cents est bien supérieur à vingt ; il correspond à dix groupes identiques.'+'\n\n[IMAGE_2]')],'200 éléments.')],['8 m = 800 cm.','10 fois, car 80 × 10 = 800.','200 éléments.'],'Ne pas diviser 20 par 10 parce que le nombre 8 semble plus petit que 80 : commencer par les unités.')
doc('exercices.txt','\n\n===\n\n'.join(EX)+'\n\n===')
doc('exercices_retires.txt','''4560 — Multiplication directe d’un prix de lot intégrée dans 4558 et dans la comparaison 4569.
4561 — Autre variante de prix d’un groupe ; capacités couvertes par 4558 et 4569.
4563 — Proportionnalité avec partage et changement de quantité couverte dans 4562, 4564 et 4567 ; surface en mètres carrés non nécessaire ici.
4565 — Adaptation d’une recette intégrée dans 4559 avec trois ingrédients à contrôler ensemble.
4568 — Variante de marché couverte dans 4558 et 4562 ; aucune nouvelle capacité.
''')
s=(D.parent/'329_solides-patrons-et-espace/329_capturer.mjs').read_text(encoding='utf8').replace("['4542', '4555']","['4557', '4570']")
(D/'330_capturer.mjs').write_text(s,encoding='utf8')
