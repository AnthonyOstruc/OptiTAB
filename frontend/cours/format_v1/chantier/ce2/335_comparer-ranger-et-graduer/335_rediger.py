from pathlib import Path
import json
D=Path(__file__).resolve().parent
def doc(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf8')
doc('etat.json',json.dumps({'statut':'en_cours','agent':'Codex directement — sans sous-agent','maj':'2026-11-14'},ensure_ascii=False))
doc('cours_336.txt',r'''
Titre: Comparer, ranger et graduer

<!-- optitab:1 -->
::: objectifs
- Comparer les entiers jusqu'à 10 000 avec les signes =, < et >.
- Ranger jusqu'à cinq nombres dans les deux sens.
- Encadrer et intercaler des nombres.
- Lire et placer sur des graduations de 1, 10, 100 ou 1 000.
- Relier un nombre à la distance depuis l'origine.
:::

## I. Comparer deux nombres

Deux classes ont récolté **4 250** et **4 280** bouchons. Quelle collection contient le plus de bouchons ? Les deux nombres ont 4 milliers et 2 centaines. On compare ensuite les dizaines : 5 dizaines sont moins que 8 dizaines.

[IMAGE_1]

::: methode Commencer à gauche
Dans l'écriture habituelle, sans zéro au début, un nombre avec plus de chiffres est plus grand. Ainsi, 1 002 est supérieur à 998.

Si les nombres ont autant de chiffres, comparer les chiffres de gauche à droite. Le premier rang différent décide. Ici, **4 250 est inférieur à 4 280**.
:::

::: notation Les trois signes
- $4\,250<4\,280$ : 4 250 est **inférieur à** 4 280.
- $4\,280>4\,250$ : 4 280 est **supérieur à** 4 250.
- $4\,250=4\,000+250$ : les deux écritures sont **égales**.
L'ouverture des signes < et > est du côté du plus grand nombre.
:::

## II. Ranger des nombres

::: definition Les deux ordres
L'ordre **croissant** va du plus petit au plus grand. L'ordre **décroissant** va du plus grand au plus petit.
:::

On veut ranger 5 218 ; 5 182 ; 4 999 ; 5 210 ; 5 201. Le nombre avec 4 milliers vient d'abord. Pour les quatre autres, 5 182 a moins de centaines ; puis on compare les dizaines et les unités.

[IMAGE_2]

::: exemple Un rangement contrôlé
Dans l'ordre croissant : 4 999 ; 5 182 ; 5 201 ; 5 210 ; 5 218.

Dans l'ordre décroissant : 5 218 ; 5 210 ; 5 201 ; 5 182 ; 4 999.

Chaque nombre apparaît une seule fois. On vérifie chaque voisin du rangement.
:::

## III. Encadrer et intercaler

::: definition Autour ou entre
**Encadrer** un nombre, c'est donner une borne plus petite et une borne plus grande. **Intercaler**, c'est choisir un nombre entre deux bornes. Quand on demande « strictement entre », les bornes ne sont pas autorisées.
:::

::: exemple Autour de 6 473
Entre les deux dizaines consécutives qui l'entourent :
$$6\,470<6\,473<6\,480$$
Entre deux centaines consécutives :
$$6\,400<6\,473<6\,500$$
Entre deux milliers consécutifs :
$$6\,000<6\,473<7\,000$$
Les bornes se suivent dans les dizaines, les centaines ou les milliers : on ne choisit pas deux bornes quelconques.
:::

[IMAGE_3]

::: methode Chercher un entier intérieur
Entre 6 470 et 6 474, strictement, on peut choisir 6 471, 6 472 ou 6 473. Les bornes 6 470 et 6 474 sont exclues. Entre deux entiers qui se suivent, comme 6 472 et 6 473, il n'y a aucun autre entier.
:::

## IV. Lire le pas d'une graduation

Une graduation représente toujours le même écart d'un trait au suivant. Cet écart est le **pas**. Sur une bande graduée ou une portion de demi-droite, il faut le trouver avant de lire les nombres.

[IMAGE_4]

::: methode Compter les intervalles
Sur la première ligne, de 2 430 à 2 480, on compte 5 intervalles. L'écart total vaut 50 ; chaque intervalle vaut donc 10. Deux pas après 2 430, on trouve **2 450**.

Sur la seconde ligne, les mêmes positions représentent des nombres de 1 en 1 : deux pas après 2 430 donnent **2 432**. Le dessin seul ne donne pas le pas : il faut lire les nombres indiqués.
:::

Pour placer un nombre, partir d'une graduation connue et avancer ou reculer du bon nombre de pas. On peut rencontrer des pas de **1, 10, 100 ou 1 000**. Sur un agrandissement, l'origine n'est pas forcément visible : on n'invente pas un zéro au début de la portion dessinée.

::: attention Des traits ou des intervalles
Entre six traits, il y a cinq intervalles. Compter les espaces entre les traits, pas les traits eux-mêmes. Des intervalles de même longueur doivent représenter des écarts égaux.
:::

## V. Le nombre et la distance depuis zéro

Sur une demi-droite graduée, l'origine est le point repéré par **0**. La distance entre 0 et 1 sert d'unité. Le point repéré par un entier se trouve à autant d'unités de l'origine que l'indique ce nombre.

[IMAGE_5]

::: exemple Des grands pas depuis l'origine
Ici, un intervalle représente 1 000 unités. Le point C est à 6 intervalles de zéro, soit **6 000 unités**. Le point D est à 2 intervalles de zéro, soit **2 000 unités**.

$$6\times1\,000=6\,000$$
C est plus loin de l'origine que D et son nombre est plus grand. Entre C et D, il y a 4 intervalles, soit 4 000 unités.
:::

::: retenir Lire, comparer, vérifier
Comparer depuis la gauche ; ranger sans oublier de nombre ; respecter les bornes demandées. Sur une graduation, trouver le pas, compter les intervalles, puis contrôler les nombres voisins. Avec l'origine visible, relier la position à la distance depuis zéro.
:::
''')
doc('fiche_274.txt',r'''
Titre: Comparer, ranger et graduer

<!-- optitab:1 -->
::: methode Comparer et ranger
Comparer le nombre de chiffres, puis les chiffres de gauche à droite. Le premier rang différent décide : 4 250 < 4 280. Croissant : du plus petit au plus grand ; décroissant : l'inverse. Le signe est ouvert vers le plus grand.
:::

::: retenir Encadrer, intercaler
6 470 < 6 473 < 6 480 : encadrement entre deux dizaines consécutives. Intercaler un entier strictement entre les bornes : ne prendre aucune borne. Entre deux entiers consécutifs, aucun entier ne peut être intercalé.
:::

[IMAGE_1]

::: methode Lire une graduation
Trouver l'écart entre deux repères et compter les intervalles. Ici, 50 unités réparties sur 5 intervalles donnent un pas de 10. Deux pas après 2 430 : 2 450. Les graduations peuvent avancer de 1, 10, 100 ou 1 000.
:::

::: attention Origine et distance
Six traits donnent cinq intervalles. Une portion de demi-droite ne commence pas forcément à zéro. Depuis l'origine 0, un point repéré par 6 000 est à 6 000 unités de distance, même si un grand intervalle dessiné représente 1 000 unités.
:::
''')
EX=[]
def ex(i,t,d,con,qs,steps,sol,error):
 assert len(qs)==len(steps)==len(sol)==3
 e=f'=== {t}\nId: {i}\nDifficulté: {d}\n\nÉnoncé:\n<!-- optitab:1 -->\n{con}\n\n[IMAGE_1]\n\n'
 e+='\n'.join(f'{j}. {q}' for j,q in enumerate(qs,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(title,method,reason,result) in enumerate(steps,1):
  e+=f'\n## Question {j} : {title}\n\n::: methode\n{method}\n:::\n\n::: etape Raisonnement\n{reason}\n:::\n\n::: resultat\n{result}\n:::\n'
 e+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {s}' for j,s in enumerate(sol,1))+'\n\n===\n'
 EX.append(e)
ex(4626,'Découverte - Compléter une graduation de cent en cent','easy',
 'La portion de demi-droite a des intervalles égaux. Trois étiquettes sont effacées.',
 ['Trouver le pas en utilisant les deux premiers nombres, puis compléter les trois étiquettes manquantes.','Combien d’intervalles séparent 3 000 de 3 500 ? Quel nombre se trouve juste après 3 700 ?','Encadrer 3 450 entre les deux graduations voisines. Est-il sur un trait ou entre deux traits ?'],
 [('Trouver un pas, puis continuer','Lire l’écart entre deux traits voisins connus.',
 'De 3 000 à 3 100, on ajoute 100. On continue donc de 100 en 100 : les étiquettes effacées sont 3 200, 3 500 et 3 700.\n\n[IMAGE_2]',
 'Pas : 100 ; nombres manquants : 3 200, 3 500, 3 700.'),
 ('Compter les espaces','Un pas fait avancer de 100.',
 'De 3 000 à 3 500, l’écart est 500 : cinq pas de 100. Juste après 3 700, on ajoute 100, soit 3 800.','5 intervalles ; 3 800.'),
 ('Situer entre deux traits','Chercher la centaine juste avant et celle juste après.',
 r'$3\,400<3\,450<3\,500$. Le nombre 3 450 est à 50 de chaque borne : au milieu de l’intervalle, pas sur une graduation de cent en cent.',
 '3 400 < 3 450 < 3 500 ; entre les traits.')],
 ['Pas 100 ; 3 200, 3 500, 3 700.','5 intervalles ; 3 800.','3 400 < 3 450 < 3 500 ; entre deux traits.'],
 'La portion dessinée commence à 3 000 : son premier trait ne représente pas zéro.')
ex(4627,'Découverte - Choisir et lire le bon signe','easy',
 'Comparer les paires suivantes : 4 098 et 4 108 ; 7 060 et 7 006 ; 10 000 et 9 999 ; 4 000 + 98 et 4 098.',
 ['Compléter chaque paire avec <, > ou = et lire les quatre phrases obtenues.','Pour les deux premières paires, nommer le premier rang différent et expliquer la comparaison.','Placer 4 100 entre 4 098 et 4 108 en écrivant les deux signes.'],
 [('Comparer toutes les écritures','Le nombre de chiffres décide d’abord ; à égalité, comparer depuis la gauche.',
 '4 098 est inférieur à 4 108. 7 060 est supérieur à 7 006. 10 000 a cinq chiffres et dépasse 9 999, qui en a quatre. Enfin, 4 000 + 98 = 4 098 : deux écritures égales.\n\n[IMAGE_2]',
 'Signes : < ; > ; > ; =.'),
 ('Trouver le rang décisif','S’arrêter au premier chiffre différent.',
 'Pour 4 098 et 4 108, les milliers sont égaux ; aux centaines, 0 est inférieur à 1. Pour 7 060 et 7 006, les milliers et centaines sont égaux ; aux dizaines, 6 est supérieur à 0.',
 'Premier couple : centaines ; deuxième : dizaines.'),
 ('Intercaler une centaine','Comparer séparément avec chacune des deux bornes.',
 '4 098 a zéro centaine après les milliers, donc est inférieur à 4 100. Entre 4 100 et 4 108, seuls les derniers chiffres diffèrent : 0 est inférieur à 8.',
 '4 098 < 4 100 < 4 108.')],
 ['4 098 < 4 108 ; 7 060 > 7 006 ; 10 000 > 9 999 ; 4 000 + 98 = 4 098.','Centaines : 0 < 1 ; dizaines : 6 > 0.','4 098 < 4 100 < 4 108.'],
 'Le signe = est nécessaire quand les deux écritures donnent exactement la même quantité.')
ex(4628,'Entraînement - Ordonner cinq cartes','medium',
 'Voici cinq cartes : 6 243 ; 6 234 ; 6 300 ; 5 999 ; 6 239. Utiliser chaque carte une seule fois.',
 ['Ranger les cinq nombres dans l’ordre croissant et expliquer les comparaisons qui départagent les nombres proches.','Ranger les mêmes cartes dans l’ordre décroissant.','Sans refaire toute la liste, entre quelles deux cartes consécutives du rangement croissant peut-on intercaler 6 240 ? Justifier.'],
 [('Choisir le plus petit, puis les suivants','Comparer les milliers, les centaines, puis les dizaines et les unités.',
 '5 999 est le seul avec 5 milliers. Parmi les nombres à 6 milliers, ceux avec 2 centaines viennent avant 6 300. Ensuite, 6 234 et 6 239 ont 3 dizaines, avant les 4 dizaines de 6 243. Enfin 4 unités sont moins que 9.\n\n[IMAGE_2]',
 '5 999 ; 6 234 ; 6 239 ; 6 243 ; 6 300.'),
 ('Renverser l’ordre','Partir du plus grand et aller au plus petit.',
 'On relit la liste croissante en sens inverse, sans changer les nombres et sans en oublier.','6 300 ; 6 243 ; 6 239 ; 6 234 ; 5 999.'),
 ('Comparer à deux voisins','6 240 doit dépasser le voisin de gauche et rester sous celui de droite.',
 '6 240 a 4 dizaines : il dépasse 6 239. Il a les mêmes milliers, centaines et dizaines que 6 243, mais 0 unité au lieu de 3.',
 '6 239 < 6 240 < 6 243.')],
 ['5 999 ; 6 234 ; 6 239 ; 6 243 ; 6 300.','6 300 ; 6 243 ; 6 239 ; 6 234 ; 5 999.','Entre 6 239 et 6 243.'],
 'Croissant commence par le plus petit. Les cinq cartes doivent toutes apparaître, une fois chacune.')
ex(4629,'Entraînement - Encadrer à trois tailles de pas','medium',
 'On étudie le nombre 3 786. Sur le dessin, les traits représentent les unités entre 3 780 et 3 790.',
 ['Encadrer 3 786 entre deux dizaines consécutives. Combien d’unités le séparent de chacune des bornes ?','Encadrer le même nombre entre deux centaines consécutives, puis entre deux milliers consécutifs.','Le nombre 3 790 reste-t-il entre les mêmes centaines que 3 786 ? Écrire l’encadrement.'],
 [('Chercher les dizaines voisines','La dizaine juste avant finit par 80, celle juste après par 90.',
 r'$3\,780<3\,786<3\,790$. Depuis 3 780, on avance de 6 unités ; pour atteindre 3 790, il manque 4 unités.'+'\n\n[IMAGE_2]',
 '3 780 < 3 786 < 3 790 ; écarts : 6 et 4.'),
 ('Changer la taille des bornes','Chercher les centaines, puis les milliers qui se suivent.',
 '3 786 dépasse 3 700 et reste inférieur à 3 800. Il dépasse aussi 3 000 et reste inférieur à 4 000.',
 '3 700 < 3 786 < 3 800 ; 3 000 < 3 786 < 4 000.'),
 ('Vérifier le nouveau nombre','3 790 n’atteint pas encore la centaine suivante.',
 '3 790 est plus grand que 3 700 et plus petit que 3 800. Les bornes des centaines ne changent donc pas.',
 'Oui : 3 700 < 3 790 < 3 800.')],
 ['3 780 < 3 786 < 3 790 ; écarts 6 et 4.','3 700 < 3 786 < 3 800 ; 3 000 < 3 786 < 4 000.','Oui : 3 700 < 3 790 < 3 800.'],
 'Des centaines consécutives sont séparées de 100. Une dizaine et une centaine ne sont pas des bornes de même sorte.')
ex(4630,'Entraînement - Reconnaître des pas différents','medium',
 'Deux bandes ont des cases espacées régulièrement. La bande A commence par 4 970 puis 4 980. La bande B commence par 4 998 puis 4 999.',
 ['Donner le pas de chaque bande, puis compléter les trois cases manquantes de chacune.','Quel nombre précède 4 970 dans la bande A ? Quel nombre précède 4 998 dans la bande B ?','Dans la bande A, expliquer le passage de 4 990 à 5 000. Dans la bande B, donner le nombre juste après 5 002.'],
 [('Lire avant de continuer','Des dessins semblables peuvent avoir des pas différents.',
 'A avance de 10 : après 4 980 viennent 4 990, 5 000 et 5 010. B avance de 1 : après 4 999 viennent 5 000, 5 001 et 5 002.\n\n[IMAGE_2]',
 'A : pas 10, cases 4 990, 5 000, 5 010. B : pas 1, cases 5 000, 5 001, 5 002.'),
 ('Reculer d’un pas de la bonne taille','Enlever 10 pour A et 1 pour B.',
 'Avant 4 970 dans A, on a 4 960. Avant 4 998 dans B, on a 4 997.','A : 4 960 ; B : 4 997.'),
 ('Vérifier le passage au millier','Une dizaine de plus peut provoquer plusieurs échanges.',
 'À 4 990, ajouter 10 donne 10 dizaines, réunies en une centaine ; les 10 centaines deviennent un millier. On obtient 5 000. Dans B, un pas après 5 002 donne 5 003.',
 'A : 4 990 + 10 = 5 000 ; B : 5 003.')],
 ['A : 10 ; 4 990, 5 000, 5 010. B : 1 ; 5 000, 5 001, 5 002.','A : 4 960 ; B : 4 997.','Dix dizaines deviennent une centaine, puis dix centaines un millier ; B : 5 003.'],
 'Ne pas copier le pas de la première bande sur la seconde : lire les repères de chaque bande.')
ex(4631,'Entraînement - Lire et placer sur une portion graduée','medium',
 'Les deux repères connus sont 6 000 et 7 000. Les intervalles sont égaux. Le point A est indiqué ; le point B sera à placer à 6 700.',
 ['Compter les intervalles entre 6 000 et 7 000, puis trouver le pas.','Lire le nombre du point A et donner le nombre du trait juste à sa gauche.','Placer B, repéré par 6 700. Combien d’intervalles le séparent de A ? A est-il au milieu de 6 000 et 7 000 ?'],
 [('Partager un écart en pas égaux','Compter les espaces, pas les onze traits.',
 'Il y a 10 intervalles pour un écart de 1 000. Dix pas de 100 donnent 1 000 : le pas vaut donc 100.','10 intervalles ; pas 100.'),
 ('Compter depuis un repère connu','A se trouve cinq intervalles après 6 000.',
 'Cinq pas de 100 valent 500. A est donc repéré par 6 500. Juste à gauche, on enlève un pas de 100 : 6 400.',
 'A : 6 500 ; à gauche : 6 400.'),
 ('Placer puis comparer les distances','B est sept intervalles après 6 000.',
 'B se place au septième trait après 6 000, deux intervalles à droite de A. A est à 500 de 6 000 et à 500 de 7 000 : c’est le milieu.\n\n[IMAGE_2]',
 'B : 6 700 ; 2 intervalles après A. A est au milieu.')],
 ['10 intervalles ; pas 100.','A : 6 500 ; trait à gauche : 6 400.','B au septième trait après 6 000 ; 2 intervalles après A ; A est au milieu.'],
 'Le premier trait visible représente 6 000. Il ne faut pas compter cinq pas depuis un zéro inventé.')
ex(4632,'Problème - Choisir des numéros autorisés','medium',
 'Un jeu accepte seulement les numéros entiers strictement compris entre 2 405 et 2 410. Les bornes sont exclues.',
 ['Donner trois numéros autorisés différents, puis la liste complète des numéros possibles.','Combien y a-t-il de numéros possibles ? Expliquer pourquoi 2 405 et 2 410 sont refusés.','Un second jeu accepte seulement les entiers strictement entre 2 407 et 2 409. Quel numéro peut-on choisir ? Et entre 2 408 et 2 409 ?'],
 [('Intercaler en avançant d’une unité','Commencer juste après la première borne et s’arrêter avant la seconde.',
 'Après 2 405 viennent 2 406, 2 407, 2 408 et 2 409. Le suivant, 2 410, est exclu. Trois exemples possibles sont 2 406, 2 407 et 2 408.\n\n[IMAGE_2]',
 'Liste complète : 2 406, 2 407, 2 408, 2 409.'),
 ('Compter les entiers intérieurs','Les traits des bornes ne sont pas des choix autorisés.',
 'La liste contient quatre numéros. 2 405 n’est pas supérieur à 2 405 et 2 410 n’est pas inférieur à 2 410 : ces deux nombres sont des bornes.',
 '4 numéros ; bornes refusées.'),
 ('Tester un intervalle plus petit','Chercher s’il reste un entier entre les deux nombres.',
 'Entre 2 407 et 2 409, seul 2 408 convient. Entre 2 408 et 2 409, les entiers se suivent : aucun entier ne se trouve strictement entre eux.',
 '2 408 pour le second jeu ; aucun entier entre 2 408 et 2 409.')],
 ['Par exemple 2 406, 2 407, 2 408 ; liste complète : 2 406, 2 407, 2 408, 2 409.','4 ; les bornes sont exclues.','2 408 ; aucun entier entre 2 408 et 2 409.'],
 '« Strictement entre » exclut les deux bornes. Quatre numéros intérieurs ne signifient pas quatre intervalles entre les bornes : il y en a cinq.')
ex(4633,'Problème - Relier le repère à la distance depuis zéro','medium',
 'Sur la demi-droite du dessin, l’origine est 0 et chaque intervalle représente 1 000 unités. A est indiqué ; on veut placer B à 3 000 unités de l’origine.',
 ['Lire le nombre du point A. Quelle distance, en unités, le sépare de l’origine ?','Placer B et donner son nombre. Comparer les nombres de A et B, puis leurs distances à l’origine.','Combien d’intervalles séparent A et B ? Quelle distance cela représente-t-il en unités ?'],
 [('Compter les grands pas depuis zéro','Un intervalle représente mille unités, pas une seule.',
 'A est à sept intervalles de l’origine : 7 × 1 000 = 7 000. Son nombre et sa distance à l’origine sont donc 7 000.',
 'A : 7 000 ; distance à l’origine : 7 000 unités.'),
 ('Placer le nombre à sa distance','Trois intervalles de mille font trois mille unités.',
 'B se place au troisième trait après 0 : son nombre est 3 000. Comme 7 000 > 3 000, A est plus loin de l’origine que B.\n\n[IMAGE_2]',
 'B : 3 000 ; A est plus loin de 0 que B.'),
 ('Mesurer entre les deux points','Compter les intervalles entre les positions 3 et 7.',
 'De B à A, on fait quatre pas de 1 000, soit 4 000 unités. Vérification : 3 000 + 4 000 = 7 000.',
 '4 intervalles ; distance AB : 4 000 unités.')],
 ['A : 7 000 ; 7 000 unités depuis l’origine.','B : 3 000 ; 7 000 > 3 000 ; A plus loin que B.','4 intervalles ; 4 000 unités.'],
 'Ne pas confondre sept grands intervalles et sept unités : chaque intervalle dessiné vaut 1 000 unités.')
ex(4634,'Synthèse - Repérer deux erreurs de comparaison','medium',
 'Lina dit : « 4 087 est plus grand que 4 700, car 87 est plus grand que 7. » Elle a aussi écrit 4 300 au troisième trait du dessin, en comptant le trait de 4 000 comme premier.',
 ['Corriger la comparaison de Lina en expliquant le premier rang différent. Donner la valeur du 7 dans 4 700 et du 8 dans 4 087.','Le dessin a des intervalles égaux entre 4 000 et 4 500. Trouver son pas et corriger l’étiquette 4 300 placée au troisième trait.','Proposer un entier strictement entre 4 087 et 4 700, puis vérifier les deux signes. Donner aussi l’écart entre ces deux bornes.'],
 [('Comparer les mêmes rangs','Les milliers sont égaux : regarder les centaines avant les dizaines.',
 '4 087 a zéro centaine après les milliers, alors que 4 700 en a sept. Donc 4 087 < 4 700. Le 7 de 4 700 vaut 700 ; le 8 de 4 087 vaut 80.',
 '4 087 < 4 700 ; valeurs : 700 et 80.'),
 ('Vérifier la régularité','Cinq intervalles séparent 4 000 de 4 500.',
 'L’écart est 500 pour cinq intervalles, donc le pas vaut 100. Le troisième trait est seulement deux intervalles après 4 000 : il représente 4 200. L’étiquette 4 300 doit aller au trait suivant.\n\n[IMAGE_2]',
 'Pas 100 ; troisième trait : 4 200.'),
 ('Donner un exemple et contrôler l’écart','Choisir un nombre plus grand que la première borne et plus petit que la seconde.',
 'Par exemple 4 100 : 4 087 < 4 100 < 4 700. Pour l’écart, on passe de 4 087 à 4 100 en ajoutant 13, puis de 4 100 à 4 700 en ajoutant 600 : 13 + 600 = 613.',
 'Par exemple 4 100 ; écart 613.')],
 ['4 087 < 4 700 ; 7 vaut 700, 8 vaut 80.','Pas 100 ; corriger 4 300 en 4 200 au troisième trait.','Par exemple 4 100 ; 4 087 < 4 100 < 4 700 ; écart 613.'],
 'Comparer 87 avec 7 mélange des rangs différents. Sur le dessin, le premier trait ne correspond à aucun intervalle parcouru.')
doc('exercices.txt','\n'.join(EX))
doc('exercices_retires.txt','')
