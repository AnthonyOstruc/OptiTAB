from pathlib import Path
import re,json
D=Path(__file__).resolve().parent
def write(name,t):
 t=re.sub(r'(?<=\d) (?=\d{3}(?!\d))','\u00a0',t)
 (D/name).write_text(t.strip()+'\n',encoding='utf8')
write('cours_342.txt',r'''Titre: Multiplier par 10, par 100 et par des dizaines

<!-- optitab:1 -->
::: objectifs
- Expliquer comment la valeur des chiffres change lorsqu’on multiplie par 10 ou par 100.
- Utiliser un tableau de numération, y compris avec des zéros.
- Multiplier un nombre inférieur à 10 par des dizaines entières.
- Vérifier les rangs et garder des résultats au plus égaux à 10 000.
:::

## I. Multiplier par dix avec des objets

Trois unités multipliées par dix deviennent trois dizaines : chaque unité donne un groupe de dix unités.

[IMAGE_1]

::: propriete Chaque chiffre prend une nouvelle valeur
Lorsqu’on multiplie un entier par 10, les unités deviennent des dizaines, les dizaines des centaines et les centaines des milliers. Les chiffres gardent leur ordre, mais prennent un rang de plus vers la gauche dans le tableau.
:::

::: exemple Lire les rangs de 724
724 contient 7 centaines, 2 dizaines et 4 unités. Après multiplication par 10, on obtient 7 milliers, 2 centaines et 4 dizaines. Le rang des unités est vide : on y écrit 0. Donc 724 × 10 = 7 240.
:::

[IMAGE_2]

::: retenir Le zéro écrit un rang devenu vide
Dans un tableau, laisser vides les rangs situés avant le premier chiffre du nombre. À droite, le zéro des unités est nécessaire pour écrire la nouvelle valeur des chiffres. Pour un entier positif, l’écriture de son produit par 10 a ainsi un zéro de plus à droite. On comprend d’abord les rangs, puis on utilise cette écriture rapide.
:::

## II. Multiplier par cent

Une unité multipliée par 100 devient une centaine. La plaque ci-dessous contient cent petites cases, de la taille de l’unité de départ.

[IMAGE_3]

::: propriete Deux rangs vers la gauche
Multiplier par 100 revient à multiplier par 10, puis encore par 10. Chaque chiffre prend une valeur cent fois plus grande : les unités deviennent des centaines, les dizaines des milliers et les centaines des dizaines de milliers.
:::

::: exemple Transformer 34
34 contient 3 dizaines et 4 unités. Après multiplication par 100, ces chiffres représentent 3 milliers et 4 centaines. On écrit 0 dans les dizaines et les unités devenues vides : 34 × 100 = 3 400.
:::

[IMAGE_4]

::: exemple Atteindre dix-mille
1 000 × 10 = 10 000. De même, 100 × 100 = 10 000 : une centaine multipliée par cent devient une dizaine de milliers. Dans les calculs de ce chapitre, on reste au plus à 10 000.
:::

::: attention Zéro reste zéro
0 × 10 = 0 et 0 × 100 = 0. On écrit simplement 0. Les zéros qui existaient à l’intérieur d’un autre nombre doivent garder leur place entre les autres chiffres quand les rangs changent.
:::

## III. Multiplier par des dizaines entières

Quatre groupes contiennent chacun trois dizaines. Pour compter le total, on compte d’abord les dizaines, puis on retrouve le nombre d’unités.

[IMAGE_5]

::: methode Compter les dizaines
Pour calculer 4 × 30, lire 30 comme 3 dizaines. Quatre fois trois dizaines donnent douze dizaines : 4 × 3 = 12, puis 12 × 10 = 120. Donc 4 × 30 = 120.
:::

::: retenir S’appuyer sur la table
Dans un produit comme 4 × 30, la table donne le **nombre de dizaines**, pas encore le nombre d’unités. Douze dizaines valent cent-vingt unités. On peut vérifier par quatre groupes de 30 : 30 + 30 + 30 + 30 = 120.
:::

## IV. Vérifier le sens du calcul

::: attention Multiplier n’est pas ajouter
14 × 10 = 140, tandis que 14 + 10 = 24. Multiplier par 10 prend dix fois la quantité ; ajouter 10 ajoute seulement une dizaine.
:::

::: methode Relire les unités de numération
Dire la valeur de chaque chiffre avant et après. Vérifier que le nombre est devenu dix ou cent fois plus grand, que les anciens zéros sont bien placés et que les nouveaux rangs vides sont remplis. Pour les dizaines entières, dire « dizaines », puis les convertir en unités.
:::

::: retenir Du matériel au calcul mental
Avec les unités, les barres et les plaques, comprendre le changement de valeur. Utiliser ensuite le tableau des rangs et alléger les traces quand le calcul devient facile. Les zéros servent à écrire les rangs ; ils ne remplacent pas l’explication.
:::
''')
write('fiche_280.txt',r'''Titre: Multiplier par 10, par 100 et par des dizaines

<!-- optitab:1 -->
::: retenir Changer la valeur des chiffres
- ×10 : chaque chiffre prend un rang de plus vers la gauche ; unités → dizaines → centaines → milliers.
- ×100 : chaque chiffre prend deux rangs de plus vers la gauche ; unités → centaines et dizaines → milliers.
- Remplir par 0 les rangs devenus vides à droite. Laisser vides les rangs avant le premier chiffre.
:::

[IMAGE_1]

::: exemple Deux repères
724 × 10 = 7 240. 34 × 100 = 3 400. Les chiffres gardent leur ordre ; leur valeur change.
:::

::: methode Des dizaines aux unités
4 × 30 : 4 fois 3 dizaines font 12 dizaines ; 12 × 10 = 120. Donc 4 × 30 = 120.
:::

::: attention Bien lire l’opération
Multiplier par 10 n’est pas ajouter 10. Garder les zéros déjà présents entre les chiffres. Pour zéro : 0 × 10 = 0 et 0 × 100 = 0. Tous les résultats de ce chapitre restent au plus à 10 000.
:::
''')
E=[]
def ex(oid,title,enonce,qs,short,err):
 t=f'=== {title}\nId: {oid}\nDifficulté: '+('easy' if oid==4680 else 'medium')+'\n\nÉnoncé:\n<!-- optitab:1 -->\n'+enonce+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(head,method,steps,result) in enumerate(qs,1):t+=f'\n## Question {j} : {head}\n\n::: methode\n{method}\n:::\n\n::: etape Raisonnement\n{steps}\n:::\n\n::: resultat\n{result}\n:::\n'
 t+='\n::: attention Erreur fréquente\n'+err+'\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+short+'\n\n===\n';E.append(t)
ex(4680,'Découverte - Comprendre le changement de rang',r'''Le tableau contient le nombre 427. On veut le multiplier par 10. Dans la ligne à compléter, laisser vides les rangs avant le premier chiffre du résultat.

[IMAGE_1]

1. Dire ce que représentent le 4, le 2 et le 7 avant la multiplication.
2. Compléter la deuxième ligne et écrire le produit, en expliquant le nouveau rang de chaque chiffre.
3. Pourquoi écrit-on un zéro dans les unités du résultat ? Dire ce que devient précisément le 7.''',[
('Lire le nombre de départ','Utiliser les colonnes centaines, dizaines et unités.','Dans 427, le 4 compte quatre centaines, soit 400 ; le 2 compte deux dizaines, soit 20 ; le 7 compte sept unités.','4 centaines, 2 dizaines et 7 unités.'),
('Donner dix fois la valeur à chaque chiffre','Chaque chiffre prend un rang de plus vers la gauche.','Les 4 centaines deviennent 4 milliers ; les 2 dizaines deviennent 2 centaines ; les 7 unités deviennent 7 dizaines. Les unités sont vides, donc on écrit 0.\n\n[IMAGE_2]','427 × 10 = 4 270.'),
('Expliquer le rôle du zéro','Le zéro permet de garder au 7 sa nouvelle valeur de dizaines.','Le 7 représentait 7 unités. Il représente maintenant 7 dizaines, soit 70. Sans le zéro à droite, le 7 serait de nouveau au rang des unités et le nombre n’aurait pas été multiplié par 10.','Le zéro des unités est nécessaire ; le 7 vaut maintenant 70.')],
'1. 4 centaines, 2 dizaines, 7 unités.\n2. 4 270.\n3. Le 7 devient sept dizaines ; le zéro écrit les unités vides.',
'Ce n’est pas un chiffre isolé qui augmente de 1 : c’est la valeur de chaque chiffre qui est multipliée par 10.')
ex(4681,'Entraînement - Multiplier par dix sans perdre les zéros',r'''Calculer mentalement 37 × 10 ; 406 × 10 ; 900 × 10 ; 0 × 10. Le tableau peut aider pour le nombre contenant un zéro entre deux chiffres.

[IMAGE_1]

1. Calculer les quatre produits et expliquer les rangs pour 406.
2. Dans le produit de 406 par 10, pourquoi faut-il conserver le zéro qui se trouvait entre 4 et 6 ?
3. Comparer 18 × 10 et 18 + 10 : calculer les deux résultats et expliquer pourquoi ils sont différents.''',[
('Calculer puis relire les rangs','Chaque unité devient une dizaine, chaque dizaine une centaine.','37 × 10 = 370 ; 406 × 10 = 4 060 ; 900 × 10 = 9 000 ; 0 × 10 = 0. Pour 406, les 4 centaines deviennent des milliers, les 0 dizaines deviennent 0 centaine, les 6 unités deviennent des dizaines.\n\n[IMAGE_2]','370 ; 4 060 ; 9 000 ; 0.'),
('Garder le rang intermédiaire vide','Le zéro entre 4 et 6 indiquait qu’il n’y avait aucune dizaine.','Après multiplication, ce rang devient celui des centaines. Il n’y a toujours aucun groupe à y écrire : il faut 0 centaine entre les 4 milliers et les 6 dizaines. Un autre zéro termine le nombre pour les unités vides.','4 060 garde le zéro des centaines et celui des unités.'),
('Distinguer les actions','Multiplier prend dix fois une quantité ; ajouter 10 ajoute une seule dizaine.','18 × 10 = 180. Mais 18 + 10 = 28. Les signes × et + ne donnent pas la même action.','180 et 28, respectivement.')],
'1. 370 ; 4 060 ; 9 000 ; 0.\n2. Il faut écrire 0 centaine et 0 unité.\n3. 180 ; 28 : multiplier et ajouter sont différents.',
'Ne pas effacer un ancien zéro sous prétexte qu’un nouveau zéro est écrit à droite.')
ex(4682,'Entraînement - Multiplier par cent jusqu’à dix-mille',r'''Calculer 23 × 100 ; 70 × 100 ; 100 × 100 ; 0 × 100.

[IMAGE_1]

1. Calculer les quatre produits en expliquant les rangs pour 23.
2. Pour le calcul qui part de 100, expliquer comment le chiffre 1 arrive dans les dizaines de milliers. Vérifier en multipliant deux fois par 10.
3. 70 × 10 et 70 × 100 donnent-ils le même résultat ? Calculer et comparer.''',[
('Changer deux fois de rang','Les unités deviennent des centaines et les dizaines deviennent des milliers.','23 × 100 = 2 300 : deux dizaines deviennent deux milliers et trois unités deviennent trois centaines. On écrit 0 dizaine et 0 unité. Les autres produits sont 70 × 100 = 7 000 ; 100 × 100 = 10 000 ; 0 × 100 = 0.\n\n[IMAGE_2]','2 300 ; 7 000 ; 10 000 ; 0.'),
('Atteindre la colonne des dizaines de milliers','Le chiffre des centaines prend deux rangs vers la gauche.','Dans 100, le 1 est aux centaines. Il devient une dizaine de milliers après ×100. Vérification : 100 × 10 = 1 000, puis 1 000 × 10 = 10 000.\n\n[IMAGE_3]','100 × 100 = 10 000.'),
('Comparer dix fois et cent fois','Multiplier par 100 va un rang plus loin que multiplier par 10.','70 × 10 = 700 et 70 × 100 = 7 000. Le second résultat est dix fois le premier : 700 × 10 = 7 000.','Non : 700 et 7 000.')],
'1. 2 300 ; 7 000 ; 10 000 ; 0.\n2. Une centaine devient une dizaine de milliers ; deux multiplications par 10.\n3. Non : 700 ; 7 000.',
'Le zéro déjà présent dans 70 ou dans 100 est conservé quand les chiffres changent de rang.')
ex(4683,'Entraînement - Compter les dizaines des groupes',r'''Calculer 6 × 30 ; 8 × 70 ; 9 × 40. Le dessin montre le premier calcul : six groupes contenant chacun trois barres de dix unités.

[IMAGE_1]

1. Écrire combien de dizaines contiennent 30, 70 et 40.
2. Calculer les trois produits en comptant d’abord les dizaines, puis les unités.
3. Pour 6 × 30, un élève calcule 6 + 3 et annonce 90. Expliquer pourquoi il n’a pas compté les dizaines demandées.''',[
('Lire les dizaines entières','Une dizaine contient dix unités.','30 contient 3 dizaines ; 70 en contient 7 ; 40 en contient 4.','3 ; 7 ; 4 dizaines.'),
('Multiplier le nombre de dizaines','La table donne d’abord un nombre de dizaines.','6 × 3 = 18 dizaines, soit 180 unités : 6 × 30 = 180.\n8 × 7 = 56 dizaines, soit 560 unités : 8 × 70 = 560.\n9 × 4 = 36 dizaines, soit 360 unités : 9 × 40 = 360.\n\n[IMAGE_2]','180 ; 560 ; 360.'),
('Respecter les six groupes','Six groupes de trois dizaines ne se comptent pas par une addition de 6 et 3.','6 + 3 = 9 ne compte pas six fois trois. Il faut 6 × 3 = 18 dizaines, soit 180 unités. Le résultat 90 serait deux fois trop petit.','Il faut multiplier 6 par 3 dizaines ; le bon total est 180.')],
'1. 3 ; 7 ; 4 dizaines.\n2. 180 ; 560 ; 360.\n3. Il faut 6 × 3, pas 6 + 3 ; résultat 180.',
'Après la table, ne pas oublier l’unité de numération : 18 dizaines, ce n’est pas 18 unités.')
ex(4684,'Entraînement - Retrouver le facteur manquant',r'''On cherche les nombres manquants dans … × 10 = 6 080 et 47 × … = 4 700.

[IMAGE_1]

1. Retrouver le premier nombre, puis vérifier en le multipliant par 10.
2. Dans la deuxième égalité, faut-il multiplier 47 par 10 ou par 100 ? Expliquer avec les rangs et vérifier.
3. Pour compléter … × 100 = 9 000, Noé propose 9. Vérifier sa proposition et donner le bon nombre.''',[
('Revenir aux rangs de départ','Avant ×10, chaque chiffre se trouvait un rang plus à droite dans le tableau.','Les 6 milliers de 6 080 venaient de 6 centaines ; les 8 dizaines venaient de 8 unités. Le nombre de départ est 608. Vérification : 608 × 10 = 6 080.\n\n[IMAGE_2]','Le premier nombre est 608.'),
('Choisir le bon changement de rang','Pour aller de 47 à 4 700, les dizaines doivent devenir des milliers.','Cela demande deux rangs vers la gauche : ×100. En effet, 47 × 10 = 470 mais 47 × 100 = 4 700.','Le facteur manquant est 100.'),
('Tester puis corriger','La vérification doit retrouver exactement 9 000.','9 × 100 = 900, pas 9 000. Le nombre de départ doit être 90 : 90 × 100 = 9 000. Le chiffre 9 des dizaines devient 9 milliers.','Le bon nombre est 90, pas 9.')],
'1. 608.\n2. 100 ; 47 × 100 = 4 700.\n3. 90 ; 90 × 100 = 9 000.',
'Un nombre manquant se vérifie dans l’égalité complète ; compter les zéros sans regarder les rangs peut faire perdre un facteur 10.')
ex(4685,'Entraînement - Passer des unités aux dizaines puis aux centaines',r'''On connaît 7 × 8 = 56. Utiliser ce fait pour calculer avec 8, 80 et 800. Les cases des trois totaux sont à compléter.

[IMAGE_1]

1. Calculer 7 × 80 en disant combien de dizaines on obtient.
2. Sans tout recompter, calculer 70 × 8 et expliquer pourquoi il donne le même total.
3. Calculer 7 × 800 en comptant les centaines. Comparer les trois résultats 7 × 8, 7 × 80 et 7 × 800.''',[
('Utiliser le produit connu','80 est huit dizaines.','7 × 8 = 56, donc sept fois huit dizaines donnent 56 dizaines. 56 × 10 = 560.','7 × 80 = 560.'),
('Échanger les facteurs','L’ordre des facteurs ne change pas le produit.','70 × 8 = 8 × 70. Le nombre de dizaines est 8 × 7 = 56 ; on retrouve 56 dizaines, soit 560. C’est aussi 7 × 80 car les deux produits utilisent le même fait 7 × 8 = 56, puis ×10.','70 × 8 = 560, comme 7 × 80.'),
('Garder la bonne unité de numération','800 contient huit centaines.','Sept fois huit centaines donnent 56 centaines. 56 × 100 = 5 600. Les trois produits sont 56 unités, 56 dizaines et 56 centaines.\n\n[IMAGE_2]','7 × 8 = 56 ; 7 × 80 = 560 ; 7 × 800 = 5 600.')],
'1. 560, soit 56 dizaines.\n2. 560, mêmes faits de table et mêmes dizaines.\n3. 5 600, soit 56 centaines ; trois résultats 56, 560, 5 600.',
'Le nombre 56 ne suffit pas à répondre : il faut préciser unités, dizaines ou centaines, puis écrire la quantité en unités.')
ex(4686,'Problème - Compter des boîtes de trombones',r'''Une école commande 24 boîtes de 100 trombones. Chaque cadre représente une boîte.

[IMAGE_1]

1. Écrire l’opération donnant le nombre de trombones commandés. Dire ce que comptent les deux facteurs.
2. Calculer ce total avec le changement de rang utile.
3. Une boîte de moins est livrée. Combien de trombones manque-t-il et combien en reçoit-on réellement ?''',[
('Compter vingt-quatre groupes identiques','Chaque boîte apporte cent trombones.','L’opération est 24 × 100. Le facteur 24 compte les boîtes ; le facteur 100 compte les trombones dans une boîte.','Opération : 24 × 100.'),
('Transformer vingt-quatre centaines','Les 2 dizaines du nombre de boîtes deviennent 2 milliers de trombones ; les 4 unités deviennent 4 centaines.','24 × 100 = 2 400. Les dizaines et les unités du résultat sont vides : on y écrit 0.\n\n[IMAGE_2]','L’école a commandé 2 400 trombones.'),
('Retirer une boîte entière','Une boîte manquante contient cent trombones.','Il manque 100 trombones. Le nombre reçu est 2 400 − 100 = 2 300, soit 23 × 100 = 2 300.','100 trombones manquants ; 2 300 reçus.')],
'1. 24 × 100 : boîtes puis trombones par boîte.\n2. 2 400 trombones.\n3. 100 manquants ; 2 300 reçus.',
'Une boîte manquante ne signifie pas un trombone manquant : elle contient cent trombones.')
ex(4687,'Problème - Préparer les feuilles des groupes',r'''Neuf groupes doivent recevoir chacun 50 feuilles. L’école dispose d’un lot de 500 feuilles.

[IMAGE_1]

1. Écrire le produit qui donne le nombre de feuilles nécessaires et expliquer les groupes égaux.
2. Calculer le total en comptant les dizaines.
3. Le lot de 500 feuilles suffit-il ? Combien de feuilles resteront après la distribution ?''',[
('Former neuf paquets identiques','Le nombre de groupes et la quantité par groupe sont donnés.','On calcule 9 × 50, car les neuf groupes reçoivent chacun cinquante feuilles.','Opération : 9 × 50.'),
('Compter neuf fois cinq dizaines','50 contient cinq dizaines.','9 × 5 = 45 dizaines. Puis 45 × 10 = 450 unités.\n\n[IMAGE_2]','Il faut 450 feuilles.'),
('Comparer le stock et le besoin','Le reste est le stock moins les feuilles distribuées.','450 est plus petit que 500 : le lot suffit. Il reste 500 − 450 = 50 feuilles. Vérification : 450 + 50 = 500.','Oui ; il reste 50 feuilles.')],
'1. 9 × 50.\n2. 450 feuilles.\n3. Oui ; 50 feuilles restantes.',
'Le lot de 500 est la quantité disponible, pas la quantité automatiquement distribuée.')
ex(4688,'Synthèse - Garder les zéros au bon rang',r'''Pour 305 × 10, Noé écrit 3 005. Le tableau représente son brouillon, qui est à vérifier.

[IMAGE_1]

1. Que représente le chiffre 5 dans 305 ? Et dans la proposition 3 005 ? Pourquoi cela signale-t-il une erreur ?
2. Corriger le calcul dans le tableau et expliquer les deux zéros du bon résultat.
3. En déduire 306 × 10. Expliquer de combien le produit augmente lorsque le nombre de départ passe de 305 à 306.''',[
('Vérifier la valeur du chiffre cinq','Après ×10, cinq unités doivent devenir cinq dizaines.','Dans 305, le chiffre 5 vaut cinq unités. Dans 3 005, il vaut encore cinq unités : il n’a pas pris la nouvelle valeur attendue. La proposition est fausse.','Le 5 doit représenter cinq dizaines, pas cinq unités.'),
('Replacer les chiffres dans leurs nouveaux rangs','Les 3 centaines deviennent 3 milliers ; le rang vide des dizaines devient celui des centaines.','Le résultat contient 3 milliers, 0 centaine, 5 dizaines et 0 unité. Le zéro des centaines garde le rang déjà vide entre 3 et 5 ; celui des unités écrit le nouveau rang vide à droite.\n\n[IMAGE_2]','305 × 10 = 3 050.'),
('Multiplier aussi la petite augmentation','Le nombre de départ augmente d’une unité, qui donne une dizaine après ×10.','306 × 10 = 3 060. L’écart entre les produits vaut 3 060 − 3 050 = 10 : le produit augmente de dix unités.','3 060 ; augmentation de 10.')],
'1. Cinq unités dans les deux écritures : erreur, il faut cinq dizaines après ×10.\n2. 3 050.\n3. 3 060 ; dix de plus.',
'Ne pas insérer un zéro n’importe où : changer la valeur de tous les chiffres, puis écrire les rangs vides.')
write('exercices.txt','\n'.join(E));write('exercices_retires.txt','')
write('etat.json',json.dumps({'statut':'en_cours','agent':'Codex directement — sans sous-agent','maj':'2026-11-14'},ensure_ascii=False))
