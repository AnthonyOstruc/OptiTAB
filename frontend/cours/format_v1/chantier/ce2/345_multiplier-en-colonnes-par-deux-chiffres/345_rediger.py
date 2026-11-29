"""Rédaction initiale seulement : les fichiers finaux relus font ensuite foi."""
from pathlib import Path
import re
D=Path(__file__).resolve().parent
def write(n,t):
 t=re.sub(r'(?<=\d) (?=\d{3}(?!\d))','\u00a0',t)
 (D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_346.txt',r'''Titre: Multiplier en colonnes par deux chiffres

<!-- optitab:1 -->
::: objectifs
- Décomposer le facteur à deux chiffres en dizaines et unités.
- Comprendre les deux lignes de produits d’une multiplication posée.
- Recommencer les retenues pour chaque ligne, puis additionner.
- Expliquer le zéro de la ligne des dizaines et vérifier le produit.
:::

## I. Deux parties pour un même total

On cherche 234 × 16. Les seize groupes de 234 peuvent être séparés en dix groupes et six groupes. On calcule chaque partie, puis on réunit les deux quantités.

[IMAGE_1]

::: propriete Le sens des deux lignes
16 = 10 + 6. Pour calculer 234 × 16, on calcule 234 × 6 et 234 × 10, puis on additionne les produits. Les deux parties contiennent tous les groupes de départ, sans oubli et sans groupe compté deux fois.
:::

## II. Calculer la première ligne

::: methode Préparer puis multiplier par les unités
Écrire le facteur le plus court sur la deuxième ligne. Dans 16 × 234, on peut donc poser 234 au-dessus de 16, sans changer le produit. Aligner les unités : 6 sous 4 ; le 1 de 16 est dans les dizaines.

Pour la première ligne, multiplier 234 par 6, des unités vers les centaines.
:::

::: exemple Les étapes de 234 × 6
4 × 6 = 24 : écrire 4, retenir 2 dizaines.

3 × 6 = 18 ; 18 + 2 = 20 dizaines : écrire 0, retenir 2 centaines.

2 × 6 = 12 ; 12 + 2 = 14 centaines : écrire 14 à gauche. Le premier produit est 1 404.
:::

[IMAGE_2]

## III. Calculer la ligne des dizaines

::: methode Repartir avec de nouvelles retenues
Les retenues de la première multiplication ont été utilisées : ne pas les reprendre. Le chiffre 1 de 16 vaut **une dizaine**, donc 10. La deuxième ligne représente 234 × 10 = 2 340. Elle contient zéro unité ; les autres chiffres sont décalés d’un rang vers la gauche.
:::

[IMAGE_3]

::: attention Une valeur, pas une astuce
La deuxième ligne ne vaut pas 234 : elle représente dix fois 234. Le zéro dans les unités indique cette valeur. Quand le chiffre des dizaines vaut 2, la ligne représente vingt fois le nombre, pas seulement deux fois.
:::

## IV. Additionner les deux produits

::: methode Réunir les lignes dans les bons rangs
Aligner unités sous unités, dizaines sous dizaines, centaines sous centaines et milliers sous milliers. Calculer la somme 1 404 + 2 340 = 3 744. Les retenues éventuelles de cette addition sont de nouvelles retenues.
:::

[IMAGE_4]

::: resultat
234 × 16 = 3 744. Les deux lignes correspondent à six groupes, puis dix groupes de 234 : ensemble, seize groupes.
:::

::: exemple Avec deux dizaines : 125 × 24
24 = 20 + 4. Première ligne : 125 × 4 = 500, car 5 × 4 = 20 ; 2 × 4 + 2 = 10 ; 1 × 4 + 1 = 5.

Deuxième ligne : 125 × 20 = 2 500. On repart sans les anciennes retenues : pour 125 × 2, 5 × 2 = 10 ; 2 × 2 + 1 = 5 ; 1 × 2 = 2. On obtient 250 ; vingt fois donne 2 500.

Addition : 500 + 2 500 = 3 000. Dans les centaines, 5 + 5 = 10 : écrire 0 dans C et reporter un millier ; on obtient alors trois milliers.
:::

[IMAGE_5]

## V. Choisir et vérifier

::: conseil Une dizaine entière peut simplifier
Pour 140 × 30, le chiffre des unités de 30 vaut zéro : la première ligne serait nulle. On peut faire directement 140 × 3 = 420, puis multiplier par 10 : 4 200. Le calcul mental reste utile quand il est commode.
:::

::: methode Les contrôles
Vérifier la décomposition du deuxième facteur, les tables et les retenues de chaque ligne. Contrôler le zéro des unités dans la ligne des dizaines, puis l’addition. Une estimation aide : 234 × 10 = 2 340 et 234 × 20 = 4 680 ; le produit par 16 doit être entre les deux.
:::

::: retenir
Une ligne pour les unités, une pour les dizaines, puis une addition. Chaque ligne a ses propres retenues. Le décalage de la deuxième ligne s’explique par la valeur des dizaines.
:::
''')
write('fiche_284.txt',r'''Titre: Multiplier en colonnes par deux chiffres

<!-- optitab:1 -->
::: methode Deux produits, puis leur somme
Placer le facteur le plus court en dessous. Pour 234 × 16, décomposer 16 en 10 et 6. Calculer d’abord 234 × 6, puis 234 × 10. Additionner les deux résultats.
:::

[IMAGE_1]

::: exemple Lire les lignes
La première ligne vaut 1 404 : six fois 234. La deuxième vaut 2 340 : dix fois 234, avec zéro unité. Leur somme vaut 3 744.
:::

::: attention Recommencer les retenues
Les retenues de la ligne des unités ne servent pas à la multiplication suivante. Repartir à zéro, puis utiliser seulement les nouvelles retenues. L’addition finale peut encore avoir ses propres retenues.
:::

::: retenir Vérifier
La ligne des dizaines représente ×10, ×20, ×30… Elle se termine donc par zéro. Aligner les rangs avant d’additionner. Vérifier le résultat avec la décomposition ou une estimation.
:::
''')
EX=[]
def exercise(oid,title,statement,questions,answers,error,level='medium'):
 assert len(questions)==len(answers)==3
 t=f'=== {title}\nId: {oid}\nDifficulté: {level}\n\nÉnoncé:\n<!-- optitab:1 -->\n{statement}\n\n'
 t+='\n'.join(f'{i}. {q}' for i,q in enumerate(questions,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for i,(h,m,r,v,short) in enumerate(answers,1):t+=f'\n## Question {i} : {h}\n\n::: methode\n{m}\n:::\n\n::: etape Raisonnement\n{r}\n:::\n\n::: resultat\n{v}\n:::\n'
 t+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{i}. {a[4]}' for i,a in enumerate(answers,1))+'\n\n===\n';EX.append(t)
exercise(4716,'Découverte - Donner du sens aux deux lignes',
'''On cherche 23 × 12. Le cadre est prêt pour les deux produits intermédiaires et leur somme, mais les réponses ne sont pas écrites.

[IMAGE_1]''',
['Dans 12, quelle est la valeur du 1 et celle du 2 ? Écrire une décomposition utile.', 'Calculer les deux lignes et expliquer ce que chacune représente.', 'Additionner les deux lignes et donner le produit total.'],[
('Lire les dizaines et les unités','La place du chiffre donne sa valeur.', 'Dans 12, le 1 représente une dizaine, donc 10 ; le 2 représente deux unités. Ainsi, 12 = 10 + 2.', '12 = 10 + 2.', 'Une dizaine et deux unités : 10 + 2.'),
('Compter deux groupes puis dix groupes','Chaque partie du facteur donne une ligne.', 'Unités : 23 × 2 = 46, car 3 × 2 = 6 et 2 × 2 = 4 dizaines.\n\nDizaines : 23 × 10 = 230. La deuxième ligne a zéro unité.', 'Première ligne : 46 ; deuxième : 230.', '46 pour deux groupes ; 230 pour dix groupes.'),
('Réunir les douze groupes','Additionner les produits dans les mêmes rangs.', '46 + 230 = 276 : six unités, sept dizaines et deux centaines.\n\n[IMAGE_2]', '23 × 12 = 276.', '46 + 230 = 276.')
], 'Le 1 de 12 ne signifie pas une unité : il est dans les dizaines.', 'easy')
exercise(4717,'Entraînement - Multiplier par plusieurs dizaines',
'''Calculer 46 × 23. Le chiffre 2 du deuxième facteur est dans les dizaines.

[IMAGE_1]''',
['Calculer la ligne correspondant aux unités de 23, avec les retenues.', 'Calculer la ligne des dizaines et expliquer le zéro des unités.', 'Additionner les deux lignes en contrôlant le passage aux milliers.'],[
('Multiplier par trois','Le chiffre des unités de 23 vaut 3.', '6 × 3 = 18 : écrire 8, retenir 1 dizaine. Puis 4 × 3 = 12 ; 12 + 1 = 13 dizaines. Donc 46 × 3 = 138.\n\n[IMAGE_3]', 'Ligne des unités : 138.', '46 × 3 = 138.'),
('Multiplier par vingt','Repartir sans la retenue de la première ligne.', '46 × 2 = 92 : 6 × 2 = 12 ; 4 × 2 + 1 = 9 dizaines. Le 2 de 23 vaut vingt ; 46 × 20 = 920. La deuxième ligne compte des dizaines et garde zéro unité.', 'Ligne des dizaines : 920.', '46 × 20 = 920, pas 92.'),
('Additionner jusqu’aux milliers','Aligner chaque rang avant l’addition.', '138 + 920 : unités 8 + 0 = 8 ; dizaines 3 + 2 = 5 ; centaines 1 + 9 = 10. Dix centaines donnent un millier.\n\n[IMAGE_2]', '46 × 23 = 1 058.', '138 + 920 = 1 058.')
], 'La retenue de la première multiplication ne doit pas être ajoutée au début de la seconde.')
exercise(4718,'Entraînement - Recommencer les retenues de chaque ligne',
'''Poser 125 × 14. Les retenues de la première ligne ne doivent pas être reprises dans la seconde.

[IMAGE_1]''',
['Calculer 125 fois les unités de 14, en détaillant les retenues.', 'Calculer la ligne des dizaines en repartant sans les anciennes retenues.', 'Terminer par l’addition et expliquer le rôle de chaque ligne.'],[
('Multiplier par quatre','Traiter les rangs de droite à gauche.', '5 × 4 = 20 : écrire 0, retenir 2 dizaines.\n\n2 × 4 = 8 ; 8 + 2 = 10 : écrire 0, retenir 1 centaine.\n\n1 × 4 = 4 ; 4 + 1 = 5 centaines. Donc 125 × 4 = 500.', 'Première ligne : 500.', '125 × 4 = 500 ; retenues 2 puis 1.'),
('Multiplier par une dizaine','Les anciennes retenues ont déjà servi.', 'Le 1 de 14 vaut 10. Sans reprendre les retenues 2 et 1, on calcule 125 × 10 = 1 250. Chaque chiffre prend une valeur dix fois plus grande.\n\n[IMAGE_3]', 'Deuxième ligne : 1 250.', '125 × 10 = 1 250.'),
('Réunir quatre groupes et dix groupes','Les deux lignes doivent couvrir les quatorze groupes.', '500 + 1 250 = 1 750 : zéro unité, cinq dizaines, sept centaines et un millier.\n\n[IMAGE_2]', '125 × 14 = 1 750.', '500 + 1 250 = 1 750.')
], 'Les retenues 2 et 1 de la ligne ×4 ne modifient pas le nombre 125 dans la ligne ×10.')
exercise(4719,'Entraînement - Garder les rangs vides dans les deux produits',
'''Calculer 308 × 25. Le zéro de 308 garde la place des dizaines.

[IMAGE_1]''',
['Calculer les deux produits intermédiaires, sans sauter le zéro de 308.', 'Effectuer l’addition finale, en expliquant sa retenue.', 'Pourquoi un zéro des dizaines dans 308 n’impose-t-il pas un zéro des dizaines dans chacun des produits intermédiaires ?'],[
('Traiter les deux multiplications','Dans la colonne du zéro, ajouter la retenue éventuelle.', 'Pour ×5 : 8 × 5 = 40 ; écrire 0, retenir 4. Puis 0 × 5 + 4 = 4 dizaines ; 3 × 5 = 15 centaines. Donc 308 × 5 = 1 540.\n\nPour ×20 : repartir sans l’ancienne retenue. 8 × 2 = 16 ; écrire 6, retenir 1. Puis 0 × 2 + 1 = 1 dizaine ; 3 × 2 = 6 centaines. Ainsi 308 × 2 = 616, puis 308 × 20 = 6 160.', 'Deux produits : 1 540 et 6 160.', '308 × 5 = 1 540 ; 308 × 20 = 6 160.'),
('Utiliser une nouvelle retenue d’addition','Les retenues de l’addition ne sont pas celles des multiplications.', '1 540 + 6 160 : unités 0 ; dizaines 4 + 6 = 10, écrire 0 et retenir 1 centaine ; centaines 5 + 1 + 1 = 7 ; milliers 1 + 6 = 7.\n\n[IMAGE_2]', '308 × 25 = 7 700.', '1 540 + 6 160 = 7 700.'),
('Expliquer ce qui arrive du rang précédent','Zéro fois le facteur donne zéro, puis on ajoute la retenue reçue.', 'Dans 308 × 5, les 40 unités apportent quatre dizaines : la colonne des dizaines contient alors 4. Dans 308 × 2, les 16 unités apportent une dizaine : cette colonne contient 1. Le décalage vers les dizaines se fait ensuite pour ×20.', 'Une retenue peut remplir la colonne du zéro.', 'Les retenues reçues donnent 4 dizaines ou 1 dizaine.')
], 'Le zéro de départ ne permet pas de sauter sa colonne : elle peut recevoir une retenue.')
exercise(4720,'Entraînement - Organiser un produit à quatre chiffres',
'''On veut calculer 16 × 548. Le cadre pose le nombre à trois chiffres au-dessus du nombre à deux chiffres.

[IMAGE_1]''',
['Expliquer pourquoi on peut poser 548 × 16, puis encadrer le produit en remplaçant 548 par 500 et par 600.', 'Calculer les deux lignes, en détaillant la première.', 'Additionner et vérifier que le résultat respecte l’encadrement.'],[
('Préparer une pose pratique','Échanger les facteurs ne change pas le produit.', '16 × 548 = 548 × 16. On place le facteur le plus court sur la deuxième ligne. Comme 548 est entre 500 et 600, on utilise 500 × 16 = 8 000 et 600 × 16 = 9 600. Le produit cherché se situe entre ces deux repères.', 'Pose : 548 × 16 ; résultat entre 8 000 et 9 600.', '548 au-dessus de 16 ; entre 8 000 et 9 600.'),
('Calculer six fois puis dix fois','Chaque ligne a sa valeur et ses propres retenues.', 'Pour ×6 : 8 × 6 = 48, écrire 8 et retenir 4 ; 4 × 6 + 4 = 28, écrire 8 et retenir 2 ; 5 × 6 + 2 = 32 centaines. Donc 548 × 6 = 3 288.\n\n[IMAGE_3]\n\nPour ×10 : repartir sans les anciennes retenues ; 548 × 10 = 5 480.', 'Lignes : 3 288 et 5 480.', '548 × 6 = 3 288 ; 548 × 10 = 5 480.'),
('Réunir et contrôler','Additionner en gardant les rangs.', '3 288 + 5 480 : unités 8 ; dizaines 8 + 8 = 16, écrire 6 et retenir 1 ; centaines 2 + 4 + 1 = 7 ; milliers 3 + 5 = 8.\n\n[IMAGE_2]\n\n8 768 se situe bien entre 8 000 et 9 600.', '16 × 548 = 8 768.', '3 288 + 5 480 = 8 768, cohérent avec l’encadrement.')
], 'La retenue de l’addition des dizaines s’ajoute aux centaines, pas aux milliers.')
exercise(4721,'Entraînement - Utiliser une dizaine entière',
'''Chercher 217 × 30. Le facteur 30 contient zéro unité.

[IMAGE_1]''',
['Quelle serait la première ligne, celle des unités ? Expliquer.', 'Calculer la ligne des dizaines et le produit total.', 'Donner une méthode plus courte, sans écrire une ligne de zéros.'],[
('Lire le zéro des unités','La première ligne multiplie par le chiffre des unités du deuxième facteur.', 'Les unités de 30 valent zéro. Donc 217 × 0 = 0. La première ligne est nulle.', 'Ligne des unités : 0.', '217 × 0 = 0.'),
('Calculer trente fois','Trois dizaines correspondent à trente.', 'Pour 217 × 3 : 7 × 3 = 21, écrire 1 et retenir 2 ; 1 × 3 + 2 = 5 dizaines ; 2 × 3 = 6 centaines. Donc 217 × 3 = 651 et 217 × 30 = 6 510. La somme avec zéro garde ce résultat.\n\n[IMAGE_2]', '217 × 30 = 6 510.', '0 + 6 510 = 6 510.'),
('Éviter une étape inutile','Multiplier par 3, puis donner dix fois plus de valeur à chaque chiffre.', 'On peut écrire directement 217 × 3 = 651, puis 651 × 10 = 6 510. La multiplication par 10 explique le zéro final.', 'Méthode courte : ×3, puis ×10.', '651, puis 6 510.')
], 'Multiplier par 30 n’est pas seulement multiplier par 3 ; ce sont trois dizaines.')
exercise(4722,'Problème - Vérifier la capacité d’une salle',
'''Une salle comporte 24 rangées de 32 sièges. Le dessin partage les rangées en vingt et quatre. On doit accueillir 800 spectateurs.

[IMAGE_1]''',
['Écrire le produit donnant le nombre total de sièges.', 'Effectuer la multiplication posée.', 'Les places suffisent-elles ? Dire combien il en manque ou combien restent libres.'],[
('Modéliser les rangées égales','Chaque rangée contient le même nombre de sièges.', 'On prend 32 sièges vingt-quatre fois. On peut poser le produit 32 × 24.', 'Opération : 32 × 24.', '32 × 24.'),
('Calculer quatre rangées puis vingt rangées','Décomposer 24 en 20 et 4.', '32 × 4 : 2 × 4 = 8 ; 3 × 4 = 12 dizaines, donc 128.\n\n32 × 20 : 32 × 2 = 64, puis dix fois plus, donc 640.\n\n128 + 640 = 768.\n\n[IMAGE_2]', 'La salle contient 768 sièges.', '32 × 24 = 768 sièges.'),
('Comparer la capacité au besoin','Chercher le complément jusqu’à 800.', '768 est inférieur à 800. Il manque 800 − 768 = 32 sièges. Vérification : 768 + 32 = 800.', 'Non, il manque 32 sièges.', '800 − 768 = 32 sièges manquants.')
], 'Les 800 spectateurs sont le besoin à comparer au produit, pas un facteur du calcul des sièges.')
exercise(4723,'Problème - Compter une livraison de feuilles',
'''Une école reçoit 18 cartons contenant chacun 245 feuilles. Le dessin sépare dix cartons et huit cartons, sans donner l’opération.

[IMAGE_1]''',
['Écrire le produit donnant le nombre de feuilles reçues dans les cartons.', 'Calculer le total avec les deux lignes de la multiplication.', 'On ajoute ensuite 90 feuilles déjà présentes dans une réserve. Combien de feuilles y a-t-il en tout ?'],[
('Repérer les groupes identiques','Chaque carton contient 245 feuilles.', 'Il y a dix-huit cartons. On cherche dix-huit fois 245 ; pour poser, écrire 245 au-dessus de 18.', 'Opération : 245 × 18.', '245 × 18.'),
('Calculer les deux parties puis additionner','18 se partage en 10 et 8.', 'Pour ×8 : 5 × 8 = 40, écrire 0 et retenir 4 ; 4 × 8 + 4 = 36, écrire 6 et retenir 3 ; 2 × 8 + 3 = 19 centaines. Donc 245 × 8 = 1 960.\n\nPour ×10 : 245 × 10 = 2 450, sans reprendre les anciennes retenues.\n\nAddition : unités 0 ; dizaines 6 + 5 = 11, écrire 1 et retenir 1 ; centaines 9 + 4 + 1 = 14, écrire 4 et retenir 1 ; milliers 1 + 2 + 1 = 4.\n\n[IMAGE_2]', 'Les cartons contiennent 4 410 feuilles.', '1 960 + 2 450 = 4 410 feuilles.'),
('Ajouter les feuilles de la réserve','La réserve s’ajoute une seule fois au total livré.', '4 410 + 90 = 4 500. On ne multiplie pas les 90 feuilles par le nombre de cartons.', 'L’école dispose de 4 500 feuilles.', '4 410 + 90 = 4 500 feuilles.')
], 'La deuxième ligne représente dix cartons. Le total livré réunit dix et huit cartons, pas deux livraisons de dix-huit cartons.')
exercise(4724,'Synthèse - Rendre à la dizaine sa vraie valeur',
'''Pour 34 × 12, Lina calcule 68 + 34. Elle a utilisé le chiffre 1 de 12 comme s’il valait une unité.

[IMAGE_1]''',
['Expliquer pourquoi sa deuxième ligne est incorrecte, puis donner la valeur qu’elle doit représenter.', 'Corriger les deux lignes et l’addition finale.', 'Vérifier le résultat avec les repères 34 × 10 et 34 × 20.'],[
('Lire le rang du chiffre un','Le 1 de 12 est dans les dizaines.', 'La première ligne 34 × 2 = 68 convient. Le 1 de 12 vaut 10 : la deuxième doit représenter 34 × 10 = 340, pas une seule fois 34.', 'La deuxième ligne doit valoir 340.', 'Le 1 vaut une dizaine ; il faut 340.'),
('Additionner les bonnes quantités','Réunir deux groupes et dix groupes de 34.', '68 + 340 : unités 8 ; dizaines 6 + 4 = 10, écrire 0 et retenir 1 centaine ; centaines 0 + 3 + 1 = 4.\n\n[IMAGE_2]', '34 × 12 = 408.', '68 + 340 = 408.'),
('Contrôler l’ordre de grandeur','Douze est entre dix et vingt.', '34 × 10 = 340 et 34 × 20 = 680. Le résultat 408 se situe entre les deux. Le calcul incorrect 68 + 34 = 102 serait même plus petit que le produit par dix.', '408 est cohérent ; 102 est trop petit.', '340 < 408 < 680 ; 102 est trop petit.')
], 'Le zéro de la ligne des dizaines exprime une valeur dix fois plus grande. L’enlever change le produit.', 'hard')
write('exercices.txt','\n'.join(EX));write('exercices_retires.txt','')
print('345 : cours, fiche, neuf exercices et 27 questions rédigés.')
