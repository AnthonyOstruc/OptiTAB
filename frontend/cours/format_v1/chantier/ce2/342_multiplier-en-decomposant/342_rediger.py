from pathlib import Path
import re,json
D=Path(__file__).resolve().parent
def write(name,t):
 t=re.sub(r'(?<=\d) (?=\d{3}(?!\d))','\u00a0',t)
 (D/name).write_text(t.strip()+'\n',encoding='utf8')
write('cours_343.txt',r'''Titre: Multiplier en décomposant

<!-- optitab:1 -->
::: objectifs
- Partager un nombre à deux chiffres en deux parties faciles à multiplier.
- Multiplier chaque partie, puis additionner les deux produits.
- Appliquer la méthode dans les deux ordres des facteurs.
- Choisir entre un fait de table, des dizaines et une décomposition.
:::

## I. Voir les deux parties d’une collection

Douze petits sachets contiennent chacun trois jetons. On les représente par douze colonnes de trois jetons. On sépare dix colonnes et deux colonnes, sans ajouter ni enlever de jeton.

[IMAGE_1]

::: exemple Compter chaque partie, puis réunir
Dix groupes de trois donnent 10 × 3 = 30 jetons. Deux groupes de trois donnent 2 × 3 = 6 jetons. En réunissant : 30 + 6 = 36. Donc 12 × 3 = 36.
:::

::: propriete Multiplier chaque partie
On peut décomposer un facteur en une somme de deux nombres. On multiplie **chacun des deux nombres** par l’autre facteur, puis on additionne les produits. Les deux parties réunies doivent représenter toute la quantité de départ, sans oubli ni double comptage.
:::

## II. Séparer les dizaines et les unités

::: methode Trois étapes pour 24 × 6
1. Décomposer 24 : 24 = 20 + 4.
2. Calculer les deux produits : 20 × 6 = 120 et 4 × 6 = 24.
3. Additionner : 120 + 24 = 144.
On peut garder les deux produits écrits sur l’ardoise pour soulager la mémoire.
:::

[IMAGE_2]

::: resultat
24 × 6 = 144. Le grand rectangle compte les 24 colonnes de 6. La coupure sépare 20 colonnes et 4 colonnes ; chaque colonne garde ses 6 objets.
:::

::: attention Les deux parties sont multipliées
Pour 21 × 4, faire seulement 20 × 4 + 1 ne suffit pas. L’unité de 21 doit elle aussi être prise quatre fois : 20 × 4 = 80 et 1 × 4 = 4. Donc 80 + 4 = 84 et 21 × 4 = 84.
:::

[IMAGE_3]

## III. Quand le petit facteur est écrit en premier

::: exemple Même nombre à décomposer
Pour 6 × 24, on décompose encore 24 en 20 + 4. On dit : « six fois vingt, plus six fois quatre ». Cela donne 6 × 20 = 120 et 6 × 4 = 24, puis 120 + 24 = 144. Ainsi, 6 × 24 = 144, comme 24 × 6. Le nombre à deux chiffres peut être écrit à gauche ou à droite du signe ×.
:::

::: retenir Une écriture de la méthode
24 × 6 = (20 × 6) + (4 × 6).
6 × 24 = (6 × 20) + (6 × 4).
Les parenthèses aident à repérer les deux produits à calculer avant de les additionner.
:::

## IV. Choisir des morceaux simples

::: exemple Une somme utile
Pour 28 × 5, la décomposition 28 = 20 + 8 donne deux produits faciles : 20 × 5 = 100 et 8 × 5 = 40. On réunit : 100 + 40 = 140, donc 28 × 5 = 140.
:::

[IMAGE_4]

::: conseil Choisir une méthode adaptée
Un produit connu dans les tables peut être rappelé directement. Un produit par des dizaines entières peut utiliser la méthode du chapitre précédent. Pour un nombre à deux chiffres qui contient aussi des unités, la décomposition en dizaines et unités est souvent pratique. Une autre somme est possible si ses deux produits sont faciles pour soi.
:::

::: retenir Les cas de zéro et de un
Les règles connues restent vraies : 24 × 0 = 0 et 24 × 1 = 24. Il n’est pas nécessaire de faire une longue décomposition dans ces deux cas.
:::

## V. Vérifier le produit

::: methode Contrôler les parties et la somme
La décomposition doit redonner le nombre de départ. Chaque partie doit être multipliée par le même facteur. Additionner ensuite les deux produits, car on réunit deux collections. Une estimation peut aider : 24 est entre 20 et 30, donc 24 × 6 est entre 120 et 180 ; 144 est cohérent.
:::

::: retenir Comprendre avant d’aller vite
Dessiner les deux parties si nécessaire. Écrire les deux produits, puis leur somme. Quand la méthode devient facile, alléger les traces en gardant les étapes utiles. Ne pas remplacer la somme finale par une soustraction et ne pas oublier de multiplier les unités.
:::
''')
write('fiche_281.txt',r'''Titre: Multiplier en décomposant

<!-- optitab:1 -->
::: methode Décomposer, multiplier, réunir
Pour 24 × 6 : 24 = 20 + 4 ; 20 × 6 = 120 ; 4 × 6 = 24 ; 120 + 24 = 144.
:::

[IMAGE_1]

::: retenir Les deux ordres
24 × 6 = (20 × 6) + (4 × 6).
6 × 24 = (6 × 20) + (6 × 4).
Dans les deux cas, on décompose le nombre à deux chiffres.
:::

::: attention Multiplier toute la quantité
Dans 21 × 4, les 20 et le 1 doivent tous les deux être multipliés par 4. Cela donne 80 + 4 = 84, pas 80 + 1. Additionner les produits pour réunir les deux parties.
:::

::: retenir Choisir et vérifier
Utiliser une table connue ou les dizaines quand c’est plus court. Sinon, décomposer en deux morceaux faciles. Vérifier la décomposition, les deux produits et leur somme. Pour ×0 ou ×1, utiliser directement la règle connue.
:::
''')
E=[]
def ex(oid,title,enonce,qs,short,err):
 t=f'=== {title}\nId: {oid}\nDifficulté: '+('easy' if oid==4689 else 'medium')+'\n\nÉnoncé:\n<!-- optitab:1 -->\n'+enonce+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(head,method,steps,result) in enumerate(qs,1):t+=f'\n## Question {j} : {head}\n\n::: methode\n{method}\n:::\n\n::: etape Raisonnement\n{steps}\n:::\n\n::: resultat\n{result}\n:::\n'
 t+='\n::: attention Erreur fréquente\n'+err+'\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+short+'\n\n===\n';E.append(t)
ex(4689,'Découverte - Partager un rectangle sans perdre d’objets',r'''Le rectangle représente 34 colonnes de 7 jetons. La coupure sépare 30 colonnes et 4 colonnes. Les traits horizontaux aident à lire les sept rangées.

[IMAGE_1]

1. Écrire la décomposition de 34 et les deux produits correspondant aux parties.
2. Calculer ces deux produits, puis le produit total 34 × 7.
3. Pourquoi faut-il additionner les deux produits ? Expliquer pourquoi la coupure ne change pas le total.''',[
('Relier chaque partie à un calcul','Les deux rectangles gardent chacun sept objets dans chaque colonne.','34 = 30 + 4. La première partie correspond à 30 × 7 ; la seconde à 4 × 7. Ensemble, elles forment tout le rectangle de départ.','Deux produits : 30 × 7 et 4 × 7.'),
('Compter puis réunir','Multiplier chaque partie, puis additionner les quantités obtenues.','30 × 7 = 210 ; 4 × 7 = 28. Puis 210 + 28 = 238.\n\n[IMAGE_2]','34 × 7 = 238 jetons.'),
('Conserver la collection','Une coupure de dessin ne retire aucun objet.','Les deux parties sont côte à côte, sans se recouvrir et sans laisser de partie oubliée. Les 210 jetons et les 28 jetons appartiennent tous à la collection ; on les réunit par une addition.','Additionner : aucun jeton ajouté, retiré ou compté deux fois.')],
'1. 34 = 30 + 4 ; produits 30 × 7 et 4 × 7.\n2. 210 ; 28 ; total 238.\n3. Les deux parties réunies redonnent tout le rectangle.',
'Les deux morceaux n’ont pas forcément le même nombre de colonnes. Chacun garde pourtant sept jetons par colonne.')
ex(4690,'Entraînement - Séparer dizaines et unités',r'''Calculer 23 × 5 ; 42 × 3 ; 61 × 4 ; 99 × 9. Le dessin aide pour le premier calcul.

[IMAGE_1]

1. Décomposer chacun des quatre nombres à deux chiffres en dizaines et unités.
2. Calculer les quatre produits en gardant les deux produits intermédiaires.
3. À partir du résultat trouvé pour 61 × 4, déduire 60 × 4 sans tout recommencer. Quelle quantité retire-t-on ?''',[
('Préparer les quatre sommes','Séparer les dizaines entières et les unités isolées.','23 = 20 + 3 ; 42 = 40 + 2 ; 61 = 60 + 1 ; 99 = 90 + 9.','20 + 3 ; 40 + 2 ; 60 + 1 ; 90 + 9.'),
('Appliquer le même facteur aux deux parties','Les dizaines et les unités doivent toutes être multipliées.','23 × 5 : 20 × 5 = 100 ; 3 × 5 = 15 ; 100 + 15 = 115.\n42 × 3 : 40 × 3 = 120 ; 2 × 3 = 6 ; 120 + 6 = 126.\n61 × 4 : 60 × 4 = 240 ; 1 × 4 = 4 ; 240 + 4 = 244.\n99 × 9 : 90 × 9 = 810 ; 9 × 9 = 81 ; 810 + 81 = 891.\n\n[IMAGE_2]','115 ; 126 ; 244 ; 891.'),
('Enlever un groupe de quatre','Passer de 61 groupes à 60 groupes enlève un groupe entier.','61 × 4 = 244. On retire quatre objets : 244 − 4 = 240. On retrouve 60 × 4 = 240.','60 × 4 = 240 ; on retire 4.')],
'1. 20 + 3 ; 40 + 2 ; 60 + 1 ; 90 + 9.\n2. 115 ; 126 ; 244 ; 891.\n3. 240 ; retrait d’un groupe de 4.',
'Le nombre 99 est proche de cent, mais la méthode en deux parties fonctionne toujours : 90 et 9 sont tous les deux multipliés par 9.')
ex(4691,'Entraînement - Réunir deux produits intermédiaires',r'''Les deux produits intermédiaires sont déjà calculés :

- A, pour 36 × 7 : 210 et 42.
- B, pour 48 × 6 : 240 et 48.
- C, pour 75 × 8 : 560 et 40.

[IMAGE_1]

1. Pour A, expliquer quelle partie de 36 a donné 210 et quelle partie a donné 42.
2. Donner les trois produits entiers en réunissant les deux quantités. Expliquer pourquoi le résultat de C se termine par deux zéros.
3. Pour B, faut-il faire 240 + 48 ou 240 − 48 ? Expliquer ce que représentent les deux quantités.''',[
('Retrouver les morceaux du facteur','Chercher les dizaines et les unités de 36.','36 = 30 + 6. Les 30 colonnes de sept donnent 30 × 7 = 210 ; les six autres donnent 6 × 7 = 42.','210 vient de 30 × 7 ; 42 vient de 6 × 7.'),
('Additionner les quantités','Les deux parties sont réunies pour former le produit entier.','A : 210 + 42 = 252. B : 240 + 48 = 288. C : 560 + 40 = 600. Pour C, 56 dizaines plus 4 dizaines donnent 60 dizaines, soit six centaines : les dizaines et les unités sont à zéro.\n\n[IMAGE_2]\n\n[IMAGE_3]','36 × 7 = 252 ; 48 × 6 = 288 ; 75 × 8 = 600.'),
('Réunir au lieu de retirer','Les deux nombres comptent deux parties différentes de la même collection.','240 compte quarante groupes de six ; 48 compte huit groupes de six. Aucun de ces groupes ne doit être retiré : on les réunit. Donc 240 + 48 = 288.','Il faut additionner ; le produit entier est 288.')],
'1. 30 × 7 ; 6 × 7.\n2. 252 ; 288 ; 600.\n3. Additionner les deux parties : 240 + 48 = 288.',
'Les produits intermédiaires ne sont pas deux réponses possibles : ils comptent deux morceaux à réunir.')
ex(4692,'Entraînement - Compléter les deux produits',r'''Compléter 53 × 6 = (50 × …) + (… × 6). Dans le schéma, la petite partie de 53 est à retrouver.

[IMAGE_1]

1. Compléter les deux nombres manquants et justifier la décomposition.
2. Calculer les deux produits, puis leur somme.
3. Réécrire le même calcul avec le facteur 6 en premier, puis décomposer 53 de la même façon. Le résultat change-t-il ?''',[
('Garder le même facteur six','53 doit être séparé en cinquante et ses unités restantes.','53 = 50 + 3. Les deux morceaux doivent être multipliés par 6, donc 53 × 6 = (50 × 6) + (3 × 6).','Nombres manquants : 6 et 3.'),
('Calculer le total','La table et les dizaines donnent les deux quantités.','50 × 6 = 300 ; 3 × 6 = 18 ; 300 + 18 = 318.\n\n[IMAGE_2]','53 × 6 = 318.'),
('Décomposer le nombre à deux chiffres placé à droite','On peut multiplier les deux morceaux par le facteur écrit à gauche.','6 × 53 = (6 × 50) + (6 × 3). Les produits valent encore 300 et 18, donc 300 + 18 = 318. L’ordre des facteurs ne change pas la quantité.','6 × 53 = 318, même résultat.')],
'1. 6 ; 3.\n2. 300 + 18 = 318.\n3. 6 × 53 = (6 × 50) + (6 × 3) = 318.',
'Le facteur 6 doit apparaître dans les deux produits. Le morceau 3 doit compléter 50 pour refaire 53.')
ex(4693,'Entraînement - Choisir une décomposition utile',r'''Calculer 89 × 4 et 97 × 3 en utilisant une somme de deux nombres faciles. Le schéma propose une coupure pour le premier produit.

[IMAGE_1]

1. Calculer 89 × 4 en séparant ses dizaines et ses unités.
2. Calculer 97 × 3 de la même manière.
3. La somme 40 + 49 redonne-t-elle aussi 89 ? Pourquoi la coupure 80 + 9 est-elle souvent plus pratique pour multiplier par 4 ?''',[
('Utiliser des produits simples','80 est un nombre entier de dizaines et 9 est dans les tables.','89 = 80 + 9. Puis 80 × 4 = 320 et 9 × 4 = 36 ; 320 + 36 = 356.\n\n[IMAGE_2]','89 × 4 = 356.'),
('Décomposer quatre-vingt-dix-sept','Conserver les dizaines entières et les sept unités.','97 = 90 + 7. Puis 90 × 3 = 270 ; 7 × 3 = 21 ; 270 + 21 = 291.','97 × 3 = 291.'),
('Distinguer une somme correcte et une somme pratique','Une autre somme est possible, mais les deux produits doivent rester faciles.','40 + 49 = 89 : c’est une décomposition correcte. Mais calculer 49 × 4 peut demander encore une décomposition. Avec 80 + 9, les dizaines et la table de neuf donnent directement les deux produits.','Les deux sommes sont correctes ; 80 + 9 utilise directement dizaines et table.')],
'1. 356.\n2. 291.\n3. Oui, 40 + 49 = 89 ; 80 + 9 donne deux produits généralement plus faciles.',
'Une coupure n’est utile que si elle facilite les calculs. Dans tous les cas, multiplier les deux morceaux puis les réunir.')
ex(4694,'Entraînement - Choisir entre table, dizaines et décomposition',r'''Trois calculs sont proposés : 50 × 6 ; 9 × 8 ; 27 × 5.

[IMAGE_1]

1. Pour chaque calcul, choisir une méthode courte : dizaines, table connue ou décomposition.
2. Calculer les trois produits et expliquer les étapes du produit qui nécessite une décomposition.
3. Faut-il aussi une longue décomposition pour 27 × 0 et 27 × 1 ? Calculer et justifier.''',[
('Choisir l’outil adapté','Un calcul très simple n’a pas besoin d’être compliqué.','50 × 6 utilise les dizaines. 9 × 8 est un fait de table. Pour 27 × 5, la somme 20 + 7 est pratique.','Dizaines ; table ; décomposition.'),
('Calculer avec les étapes utiles','Garder seulement les traces qui aident.','50 × 6 = 300 ; 9 × 8 = 72. Pour 27 × 5 : 20 × 5 = 100 ; 7 × 5 = 35 ; 100 + 35 = 135.\n\n[IMAGE_2]','300 ; 72 ; 135.'),
('Utiliser les règles de zéro et de un','Aucun groupe donne zéro ; un seul groupe garde la quantité.','27 × 0 = 0 ; 27 × 1 = 27. Une longue décomposition n’apporte rien ici.','Non : résultats 0 et 27, directement.')],
'1. Dizaines ; table ; décomposition.\n2. 300 ; 72 ; 135.\n3. Non : 0 et 27.',
'Le but est de comprendre et choisir une méthode efficace, pas de décomposer tous les calculs sans raison.')
ex(4695,'Problème - Compter les crayons de plusieurs boîtes',r'''Sept boîtes identiques contiennent chacune 38 crayons. Le dessin sépare les trente premiers crayons et les huit autres de chaque boîte.

[IMAGE_1]

1. Écrire l’opération qui donne le nombre total de crayons et expliquer le rôle de chaque facteur.
2. Calculer ce total en utilisant les deux parties de chaque boîte.
3. On ajoute une huitième boîte contenant aussi 38 crayons. Combien y a-t-il de crayons maintenant ? Utiliser le premier total puis vérifier avec une décomposition.''',[
('Repérer les sept groupes égaux','Chaque boîte a exactement le même contenu.','Le produit est 7 × 38. Le facteur 7 compte les boîtes ; le facteur 38 compte les crayons par boîte.','Opération : 7 × 38.'),
('Compter trente puis huit crayons dans chacune','Multiplier les deux quantités par le nombre de boîtes.','7 × 30 = 210 ; 7 × 8 = 56 ; 210 + 56 = 266.\n\n[IMAGE_2]','Les sept boîtes contiennent 266 crayons.'),
('Ajouter toute la huitième boîte','Une boîte de plus apporte trente-huit crayons.','266 + 38 = 304. Vérification : 8 × 30 = 240 ; 8 × 8 = 64 ; 240 + 64 = 304.','Les huit boîtes contiennent 304 crayons.')],
'1. 7 × 38 : boîtes puis crayons par boîte.\n2. 266 crayons.\n3. 304 crayons ; 240 + 64 = 304.',
'Multiplier seulement 30 par le nombre de boîtes oublie les huit crayons restants dans chacune.')
ex(4696,'Problème - Vérifier les places d’un spectacle',r'''Un spectacle dispose de huit rangées de 47 places. Il doit accueillir 400 spectateurs. Le dessin représente le découpage des places d’une rangée.

[IMAGE_1]

1. Écrire le produit donnant le nombre total de places. Dire ce que comptent les deux facteurs.
2. Calculer le total en séparant 47 en deux parties faciles.
3. Ces places suffisent-elles pour les 400 spectateurs ? Sinon, combien manque-t-il de places ?''',[
('Compter les rangées égales','Chaque rangée possède quarante-sept places.','L’opération est 8 × 47 : huit rangées, quarante-sept places dans chacune.','Produit : 8 × 47.'),
('Multiplier les dizaines et les unités','47 = 40 + 7 ; les deux parties sont répétées huit fois.','8 × 40 = 320 ; 8 × 7 = 56 ; 320 + 56 = 376.\n\n[IMAGE_2]','Le spectacle dispose de 376 places.'),
('Comparer la capacité au besoin','Chercher le complément de 376 pour atteindre 400.','376 est plus petit que 400. Il manque 400 − 376 = 24 places ; vérification : 376 + 24 = 400.','Non : il manque 24 places.')],
'1. 8 × 47.\n2. 376 places.\n3. Non ; 24 places manquantes.',
'Les 400 spectateurs indiquent le besoin, pas le nombre de places déjà disponibles.')
ex(4697,'Synthèse - Ne pas oublier de multiplier les unités',r'''Pour calculer 32 × 4, Noé propose 30 × 4 + 2. Le schéma aide à vérifier sa proposition.

[IMAGE_1]

1. Calculer ce qu’obtient Noé et expliquer quelle partie de 32 n’a pas été multipliée.
2. Corriger le calcul en multipliant les deux morceaux de 32.
3. Une autre élève propose 20 × 4 + 12 × 4. Cette méthode est-elle correcte ? Vérifier en détaillant le produit 12 × 4.''',[
('Analyser le calcul incomplet','Regarder si chaque partie de 32 est prise quatre fois.','30 × 4 = 120 ; Noé ajoute seulement 2 : 120 + 2 = 122. Les deux unités n’ont pas été multipliées par 4.','Noé obtient 122 ; il a oublié de multiplier les 2 unités.'),
('Compter les unités quatre fois','32 = 30 + 2 et chaque morceau est multiplié par 4.','30 × 4 = 120 ; 2 × 4 = 8 ; 120 + 8 = 128.\n\n[IMAGE_2]','32 × 4 = 128.'),
('Vérifier une autre somme','20 + 12 = 32 ; cette décomposition est également correcte si les deux parties sont multipliées.','20 × 4 = 80. Pour 12 × 4 : 10 × 4 = 40 ; 2 × 4 = 8 ; 40 + 8 = 48. Puis 80 + 48 = 128. On retrouve le même total.','Oui : 80 + 48 = 128, même résultat.')],
'1. 122 ; les 2 unités ne sont pas multipliées.\n2. 128.\n3. Oui : 20 + 12 = 32 et 80 + 48 = 128.',
'Une décomposition peut varier. Ce qui ne change jamais : multiplier tous les morceaux puis additionner les produits.')
write('exercices.txt','\n'.join(E));write('exercices_retires.txt','')
write('etat.json',json.dumps({'statut':'en_cours','agent':'Codex directement — sans sous-agent','maj':'2026-11-14'},ensure_ascii=False))
