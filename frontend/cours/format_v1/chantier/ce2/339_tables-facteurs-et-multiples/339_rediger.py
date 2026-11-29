from pathlib import Path
import re,json
D=Path(__file__).resolve().parent
def write(name,t):
 t=re.sub(r'(?<=\d) (?=\d{3}(?!\d))','\u00a0',t)
 (D/name).write_text(t.strip()+'\n',encoding='utf8')
tables=[]
for cols in [range(1,6),range(6,11)]:
 cols=list(cols);rows=['| × | '+' | '.join(map(str,cols))+' |','|---|'+'---|'*5]
 for a in range(1,11):rows.append('| '+str(a)+' | '+' | '.join(str(a*b) for b in cols)+' |')
 tables.append('\n'.join(rows))
write('cours_340.txt',r'''Titre: Tables, facteurs et multiples

<!-- optitab:1 -->
::: objectifs
- Comprendre les groupes égaux et les rectangles de jetons.
- Nommer les facteurs et le produit ; reconnaître un multiple.
- Retrouver un résultat ou un facteur dans les tables de 1 à 10.
- Utiliser un résultat connu et reconnaître les nombres pairs ou impairs.
:::

## I. Compter des groupes égaux

Une plaque porte 3 rangées de 8 jetons. Chaque rangée contient le même nombre de jetons.

[IMAGE_1]

::: definition Facteurs et produit
3 × 8 = 24. Les nombres multipliés, **3 et 8**, sont les **facteurs**. Le résultat, **24**, est le **produit**. Ici, on compte trois fois huit jetons : 8 + 8 + 8 = 24.
:::

::: propriete Changer l’ordre des facteurs
Le même rectangle a 8 colonnes de 3 jetons. Donc 3 × 8 = 8 × 3 = 24 : l’ordre des facteurs ne change pas le produit. Dans une histoire, préciser malgré tout le nombre de groupes et ce que contient chaque groupe.
:::

## II. Apprendre les tables et les lire dans les deux sens

Chaque case des tableaux donne le produit du nombre de sa ligne et de celui de sa colonne. Exemple : ligne 3, colonne 8, on lit 24.

TABLE_A

TABLE_B

::: methode Retrouver un facteur
Pour compléter 3 × … = 24, chercher dans la table de 3 le produit 24. Il correspond à 8 : 3 × 8 = 24. On peut aussi compléter 24 = … × 8 par 3. Le nombre manquant est un facteur, pas le produit déjà donné.
:::

::: exemple Retrouver un produit oublié
On connaît 5 × 5 = 25 et 5 × 2 = 10. Pour retrouver 5 × 7, partager les sept groupes de cinq en cinq groupes puis deux groupes : 25 + 10 = 35. Donc 5 × 7 = 35.
:::

[IMAGE_2]

::: conseil S’entraîner sans rester dépendant du tableau
Chercher d’abord de mémoire, puis vérifier dans la table. Varier l’ordre des calculs et alterner résultat à trouver et facteur à trouver. Les dessins aident à comprendre ; l’entraînement permet ensuite de répondre rapidement. À la fin du CE2, le repère est de compléter douze égalités de tables en une minute.
:::

## III. Reconnaître un multiple

::: definition Former un nombre de groupes entiers
Un multiple de 4 est un nombre obtenu en multipliant 4 par un nombre entier : 0, 4, 8, 12, 16, 20, 24… Par exemple, 20 est un multiple de 4 car 4 × 5 = 20. Il faut pouvoir former des groupes complets, sans objet restant.
:::

[IMAGE_3]

::: exemple Deux cas à comparer
20 jetons font cinq groupes complets de quatre : 20 est un multiple de 4. Pour 22 jetons, cinq groupes de quatre utilisent 20 jetons et il reste 2 jetons : 22 n’est pas un multiple de 4.
:::

::: retenir Un produit donne des multiples
Comme 3 × 8 = 24, le produit 24 est un multiple de 3 et aussi de 8. Zéro est un multiple de ces nombres : zéro groupe ne contient aucun objet.
:::

## IV. Zéro, un et dix

::: propriete Trois repères
- Multiplier par 0 donne 0 : aucun groupe, donc aucun objet.
- Multiplier par 1 garde le nombre : un seul groupe de 32 objets contient 32 objets.
- La table de 10 donne des dizaines : 10 × 6 = 60 et 6 × 10 = 60.
:::

::: attention Ne pas confondre zéro et un
0 × 32 = 0, tandis que 1 × 32 = 32. Ajouter zéro garde un nombre ; multiplier par zéro donne zéro.
:::

## V. Relier les multiples de deux aux nombres pairs

Un nombre est **pair** si ses objets peuvent tous être rangés par deux. Il est alors un multiple de 2. S’il reste un objet seul, le nombre est **impair**.

[IMAGE_4]

::: exemple Une paire ou un objet seul
26 = 2 × 13 : les 26 jetons font treize paires. Avec 27 jetons, les treize paires utilisent 26 jetons et il reste un jeton seul : 27 est impair.
:::

::: retenir Regarder le chiffre des unités
Un entier terminé par 0, 2, 4, 6 ou 8 est pair. Un entier terminé par 1, 3, 5, 7 ou 9 est impair. Cela reste vrai pour les grands nombres du CE2 : 8 426 est pair, 8 427 est impair et 10 000 est pair.
:::

::: retenir Les mots à garder
Facteurs : nombres multipliés. Produit : résultat. Multiple : nombre de groupes entiers d’une même quantité. Pair : multiple de 2 ; impair : un objet reste seul après les paires. Une table se connaît avec le résultat ou avec un facteur à retrouver.
:::
'''.replace('TABLE_A',tables[0]).replace('TABLE_B',tables[1]))
write('fiche_278.txt',r'''Titre: Tables, facteurs et multiples

<!-- optitab:1 -->
::: retenir Les mots
Dans 3 × 8 = 24, les facteurs sont 3 et 8, le produit est 24. Le produit 24 est un multiple de chacun des facteurs : 3 et 8.
:::

[IMAGE_1]

::: methode Utiliser les tables
Chercher le résultat : 3 × 8 = 24. Chercher un facteur : 3 × … = 24 se complète par 8. Changer l’ordre garde le produit : 8 × 3 = 24. Pour retrouver un résultat oublié, partir d’un produit connu et ajouter un groupe entier.
:::

::: retenir Zéro, un et dix
0 × 32 = 0 ; 1 × 32 = 32 ; 10 × 6 = 60. Multiplier par zéro ne signifie pas ajouter zéro.
:::

::: retenir Pair ou impair
Pair : les objets font des paires complètes ; le nombre est multiple de 2 et finit par 0, 2, 4, 6 ou 8. Impair : il reste un objet seul ; le nombre finit par 1, 3, 5, 7 ou 9. Un multiple de 3 peut être impair : 15 = 3 × 5.
:::

::: attention Un groupe de plus
Passer de sept groupes à huit groupes ajoute tout le contenu d’un groupe, pas un seul objet.
:::
''')
E=[]
def ex(oid,title,enonce,qs,short,err):
 t=f'=== {title}\nId: {oid}\nDifficulté: '+('easy' if oid==4662 else 'medium')+'\n\nÉnoncé:\n<!-- optitab:1 -->\n'+enonce+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(head,method,steps,result) in enumerate(qs,1):t+=f'\n## Question {j} : {head}\n\n::: methode\n{method}\n:::\n\n::: etape Raisonnement\n{steps}\n:::\n\n::: resultat\n{result}\n:::\n'
 t+='\n::: attention Erreur fréquente\n'+err+'\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+short+'\n\n===\n';E.append(t)
ex(4662,'Découverte - Lire un rectangle de jetons',r'''Le dessin montre 4 rangées de 7 jetons.

[IMAGE_1]

1. Écrire l’addition de quatre termes égaux, puis la multiplication qui donne le total.
2. Lire le même rectangle par colonnes. Quelle autre multiplication donne le même total ? Expliquer.
3. Nommer les facteurs et le produit, puis dire de quels deux nombres le total est un multiple.''',[
('Compter par rangées','Chaque rangée contient sept jetons.','7 + 7 + 7 + 7 = 28. Quatre fois sept jetons s’écrit 4 × 7 = 28.\n\n[IMAGE_2]','28 jetons : 4 × 7 = 28.'),
('Changer le sens de lecture','Compter les colonnes du même dessin, sans ajouter de jeton.','Il y a sept colonnes, contenant chacune quatre jetons. Donc 7 × 4 = 28. Les deux lectures comptent exactement les mêmes jetons.','4 × 7 = 7 × 4 = 28.'),
('Relier les trois mots','Les deux nombres multipliés sont les facteurs ; leur résultat est le produit.','Les facteurs sont 4 et 7, le produit est 28. On peut former quatre groupes de sept ou sept groupes de quatre : 28 est multiple de 7 et de 4.','Facteurs : 4 et 7 ; produit : 28 ; multiple de 4 et de 7.')],
'1. 7 + 7 + 7 + 7 = 28 ; 4 × 7 = 28.\n2. 7 × 4 = 28, mêmes jetons.\n3. Facteurs 4 et 7, produit 28 ; multiple de 4 et de 7.',
'Changer l’ordre des facteurs ne change pas le total. Dans une histoire, expliquer ce que compte chaque facteur.')
ex(4663,'Entraînement - Mémoriser et retrouver les produits',r'''On cherche d’abord de mémoire : 7 × 8 ; 6 × 9 ; 8 × 8 ; 9 × 7. Le dessin peut aider pour 6 × 9.

[IMAGE_1]

1. Calculer les quatre produits, puis vérifier dans les tables du cours.
2. Retrouver 6 × 9 à partir de 6 × 10, en expliquant ce qu’on enlève.
3. Défi, sans regarder les tables : compléter en une minute les douze égalités suivantes. Noter le nombre de bonnes réponses pour observer ses progrès : 2 × 3 = … ; 4 × 5 = … ; 3 × 7 = … ; 8 × 2 = … ; 5 × 9 = … ; 6 × 4 = … ; 7 × 3 = … ; 9 × 2 = … ; 8 × 5 = … ; 6 × 6 = … ; 4 × 7 = … ; 9 × 9 = … .''',[
('Retrouver les quatre résultats','Utiliser la ligne d’un facteur et la colonne de l’autre.','7 × 8 = 56 ; 6 × 9 = 54 ; 8 × 8 = 64 ; 9 × 7 = 63. On vérifie chaque produit dans le tableau, après sa recherche personnelle.','56 ; 54 ; 64 ; 63.'),
('Enlever un groupe entier','Neuf groupes, c’est dix groupes moins un groupe.','6 × 10 = 60. Pour ne garder que neuf groupes de six, on enlève six objets : 60 − 6 = 54. Donc 6 × 9 = 54.\n\n[IMAGE_2]','6 × 9 = 54 ; enlever 6, pas 1.'),
('Vérifier le défi','Comparer ses réponses aux produits, dans le même ordre.','2 × 3 = 6 ; 4 × 5 = 20 ; 3 × 7 = 21 ; 8 × 2 = 16 ; 5 × 9 = 45 ; 6 × 4 = 24 ; 7 × 3 = 21 ; 9 × 2 = 18 ; 8 × 5 = 40 ; 6 × 6 = 36 ; 4 × 7 = 28 ; 9 × 9 = 81. Compter une bonne réponse par égalité. Reprendre ensuite les produits hésitants sans chronomètre.','Dans l’ordre : 6 ; 20 ; 21 ; 16 ; 45 ; 24 ; 21 ; 18 ; 40 ; 36 ; 28 ; 81. Score sur 12.')],
'1. 56 ; 54 ; 64 ; 63.\n2. 60 − 6 = 54.\n3. 6 ; 20 ; 21 ; 16 ; 45 ; 24 ; 21 ; 18 ; 40 ; 36 ; 28 ; 81.',
'Le défi mesure un progrès personnel. Si un produit manque, le reconstruire avec des groupes puis le mémoriser ; compter un à un n’est pas l’objectif final.')
ex(4664,'Entraînement - Retrouver un facteur manquant',r'''Six paquets identiques contiennent ensemble 42 jetons. Chaque paquet contient le même nombre de jetons.

[IMAGE_1]

1. Compléter 6 × … = 42 en retrouvant le contenu d’un paquet.
2. Compléter aussi … × 8 = 72 et 56 = 7 × … .
3. Pour la dernière égalité, un élève propose 49 parce qu’il calcule 56 − 7. Pourquoi cela ne répond-il pas à la question ? Vérifier le bon facteur.''',[
('Chercher le contenu d’un groupe','Dans la table de six, chercher le produit 42.','6 × 7 = 42. Six paquets de sept jetons donnent bien les 42 jetons annoncés.\n\n[IMAGE_2]','Chaque paquet contient 7 jetons.'),
('Lire la multiplication dans les deux sens','Chercher le facteur qui produit le total donné.','Dans la table de 8, 9 × 8 = 72 : il manque 9. Dans la table de 7, 7 × 8 = 56 : il manque 8.','9 et 8, respectivement.'),
('Ne pas confondre produit et différence','Le nombre manquant doit multiplier 7 pour donner 56.','56 − 7 = 49 est un retrait, pas la recherche du facteur de 7 × … = 56. Le facteur est 8 ; on vérifie 7 × 8 = 56. Un paquet de sept ne correspond pas à un seul jeton.','Le bon facteur est 8, pas 49.')],
'1. 7 jetons.\n2. 9 ; 8.\n3. Il faut un facteur : 7 × 8 = 56 ; soustraire 7 ne le donne pas.',
'Dans une multiplication à trou, remplacer le trou puis refaire le produit : il doit retrouver le résultat donné.')
ex(4665,'Entraînement - Former des paquets complets',r'''On cherche des multiples de 6. Le dessin représente 18 jetons rangés par paquets de six.

[IMAGE_1]

1. Expliquer avec le dessin pourquoi 18 est un multiple de 6.
2. Parmi 25, 30, 42, 49 et 66, relever les autres multiples de 6. Pour chaque nombre retenu, donner une multiplication ; expliquer le rejet des deux autres.
3. Zéro est-il un multiple de 6 ? Expliquer avec le nombre de paquets.''',[
('Reconnaître les groupes complets','Aucun jeton ne doit rester hors d’un paquet.','Il y a trois paquets complets de six : 6 × 3 = 18. Il ne reste aucun jeton isolé.\n\n[IMAGE_2]','18 est un multiple de 6.'),
('Vérifier chaque candidat','Utiliser la table de six et prolonger d’un groupe si nécessaire.','6 × 5 = 30 ; 6 × 7 = 42. Après 6 × 10 = 60, un groupe de six de plus donne 60 + 6 = 66 : 6 × 11 = 66. Pour 25, quatre groupes donnent 24 et il reste 1 ; pour 49, huit groupes donnent 48 et il reste 1.','Multiples : 30, 42 et 66. Ni 25 ni 49.'),
('Prendre zéro paquet','Zéro paquet contient zéro objet.','6 × 0 = 0. Aucun objet ne reste : zéro est bien un multiple de 6.','Oui : 0 = 6 × 0.')],
'1. 6 × 3 = 18.\n2. 30, 42, 66 ; 25 et 49 laissent un jeton.\n3. Oui : 6 × 0 = 0.',
'Un nombre proche d’un multiple n’est pas forcément un multiple : un seul jeton restant suffit à empêcher les paquets complets.')
ex(4666,'Entraînement - Distinguer zéro, un et dix',r'''Compléter les totaux des groupes indiqués dans le tableau.

[IMAGE_1]

1. Calculer 1 × 47 et 0 × 83. Expliquer la différence entre un groupe et aucun groupe.
2. Calculer 10 × 9 et 5 × 10 en utilisant les dizaines et l’ordre des facteurs.
3. Un élève dit que multiplier par zéro garde le nombre, comme ajouter zéro. Corriger en comparant 83 + 0 et 83 × 0.''',[
('Un groupe ou aucun','Un groupe garde tout son contenu ; aucun groupe ne contient aucun objet.','1 × 47 = 47. Avec zéro groupe de 83 objets, il n’y a aucun objet : 0 × 83 = 0.','47 et 0.'),
('Reconnaître les dizaines','Dix fois neuf et neuf fois dix donnent le même produit.','10 × 9 = 9 × 10 = 90. Cinq groupes de dix donnent cinq dizaines : 5 × 10 = 50.\n\n[IMAGE_2]','90 et 50.'),
('Distinguer addition et multiplication','Les deux signes demandent des actions différentes.','83 + 0 = 83 : aucun ajout. Mais 83 × 0 = 0 : le produit comporte un facteur nul, donc aucun objet n’est compté.','Ajouter zéro garde 83 ; multiplier par zéro donne 0.')],
'1. 47 ; 0.\n2. 90 ; 50.\n3. 83 + 0 = 83, mais 83 × 0 = 0.',
'Ne pas transférer une règle d’une opération à une autre : regarder le signe + ou × avant de calculer.')
ex(4667,'Entraînement - Employer les mots précis',r'''On connaît l’égalité 9 × 4 = 36. Les étiquettes sous les nombres sont à compléter.

[IMAGE_1]

1. Nommer les facteurs et le produit dans cette égalité.
2. Justifier que 36 est un multiple de 9 et aussi un multiple de 4.
3. Peut-on en déduire que 4 est un multiple de 36 ? Expliquer.''',[
('Distinguer les rôles des nombres','Les facteurs sont multipliés ; le produit est obtenu.','9 et 4 sont les facteurs. Le résultat 36 est le produit.\n\n[IMAGE_2]','Facteurs : 9 et 4 ; produit : 36.'),
('Donner une égalité pour chaque multiple','Un nombre est multiple d’un autre s’il peut former des groupes complets de cette taille.','9 × 4 = 36 montre quatre groupes de neuf. En changeant l’ordre, 4 × 9 = 36 montre neuf groupes de quatre.','36 est multiple de 9 et de 4.'),
('Respecter le sens du mot multiple','Chercher si des groupes entiers de 36 peuvent donner 4.','Zéro groupe de 36 donne 0 ; un groupe ou davantage donne au moins 36. On ne peut pas obtenir 4 avec un nombre entier de groupes de 36.','Non, 4 n’est pas un multiple de 36.')],
'1. Facteurs 9 et 4, produit 36.\n2. 9 × 4 = 36 et 4 × 9 = 36.\n3. Non : zéro groupe donne 0, au moins un groupe donne au moins 36.',
'Dire « 36 est un multiple de 4 » ne veut pas dire « 4 est un multiple de 36 ». La relation se lit dans un sens précis.')
ex(4668,'Problème - Compter des sacs de pommes',r'''Sept sacs contiennent chacun neuf pommes. Chaque cadre représente un sac.

[IMAGE_1]

1. Écrire l’opération qui permet de compter toutes les pommes. Dire ce que compte chaque facteur.
2. Calculer le total en utilisant la table ; vérifier avec cinq sacs puis deux sacs.
3. On ajoute un huitième sac contenant lui aussi neuf pommes. Combien y a-t-il de pommes maintenant ? Expliquer l’augmentation.''',[
('Repérer les groupes égaux','Il y a sept groupes ayant chacun neuf objets.','On calcule 7 × 9. Le facteur 7 compte les sacs ; le facteur 9 compte les pommes dans chaque sac.','Opération : 7 × 9.'),
('Réunir cinq sacs et deux sacs','Utiliser un produit connu, puis compléter les groupes.','7 × 9 = 63. Vérification : 5 × 9 = 45 et 2 × 9 = 18 ; 45 + 18 = 63.\n\n[IMAGE_2]','Il y a 63 pommes.'),
('Ajouter tout un sac','Un sac de plus ajoute neuf pommes.','63 + 9 = 72, soit 8 × 9 = 72. On ajoute 9 pommes, pas une seule.','Il y a maintenant 72 pommes.')],
'1. 7 × 9 ; sept sacs, neuf pommes par sac.\n2. 63 pommes.\n3. 72 pommes, soit neuf de plus.',
'Un sac est un groupe de neuf pommes. Ajouter un sac ne signifie pas ajouter une pomme.')
ex(4669,'Problème - Former des paires de boutons',r'''Une boîte contient 54 boutons. On veut les ranger par paires, sans bouton isolé.

[IMAGE_1]

1. Montrer que 54 est pair et donner le nombre de paires complètes.
2. On ajoute un bouton. Le nouveau nombre est-il pair ou impair ? Expliquer avec les paires.
3. Un multiple de 3 est-il toujours pair ? Donner un exemple impair avec une multiplication.''',[
('Faire des groupes de deux','Vérifier qu’aucun bouton ne reste seul.','54 = 2 × 27 : vingt-sept paires utilisent tous les boutons. Donc 54 est pair et multiple de 2.\n\n[IMAGE_2]','54 est pair ; 27 paires.'),
('Ajouter un objet seul','Les vingt-sept paires contiennent déjà cinquante-quatre boutons.','54 + 1 = 55. Les vingt-sept paires restent complètes, mais un bouton est seul : 55 est impair.\n\n[IMAGE_3]','55 est impair : un bouton reste seul.'),
('Tester une affirmation générale','Chercher un multiple de trois qui finit par un chiffre impair.','9 = 3 × 3. Neuf est donc multiple de 3, mais ses objets donnent quatre paires et un objet seul : 9 est impair.','Non : 9 = 3 × 3 est un multiple impair de 3.')],
'1. 54 = 2 × 27 ; pair, 27 paires.\n2. 55 est impair, un bouton seul.\n3. Non : 9 = 3 × 3.',
'Tous les multiples de 2 sont pairs. Cette règle ne s’étend pas à tous les multiples de 3.')
ex(4670,'Synthèse - Ajouter un groupe entier',r'''Lina connaît 7 × 7 = 49. Pour trouver 7 × 8, elle propose 49 + 1. Le dessin représente sa proposition : sept rangées de sept jetons, puis un seul jeton ajouté.

[IMAGE_1]

1. Calculer la proposition de Lina. Pourquoi ne représente-t-elle pas huit groupes de sept ?
2. Corriger son raisonnement et trouver 7 × 8.
3. Utiliser le résultat pour trouver 7 × 9, en nommant exactement la quantité ajoutée.''',[
('Lire ce qui a été ajouté','Comparer un objet ajouté et un groupe ajouté.','49 + 1 = 50. Lina n’a ajouté qu’un jeton ; pour passer de sept à huit groupes de sept, il faut un groupe entier de sept jetons.','Sa proposition vaut 50 et ne convient pas.'),
('Compléter le groupe manquant','Ajouter sept jetons, pas un seul.','7 × 8 = 7 × 7 + 7 = 49 + 7 = 56. Le rectangle corrigé contient huit colonnes de sept jetons.\n\n[IMAGE_2]','7 × 8 = 56.'),
('Ajouter encore un groupe','Neuf groupes de sept, c’est huit groupes puis un groupe de sept.','56 + 7 = 63. Donc 7 × 9 = 63 ; la quantité ajoutée est encore 7.','7 × 9 = 63 ; on ajoute 7 jetons.')],
'1. 50 ; un jeton ajouté au lieu d’un groupe de sept.\n2. 49 + 7 = 56.\n3. 56 + 7 = 63 ; ajout de sept.',
'Augmenter un facteur de 1 ajoute un groupe entier de la taille indiquée par l’autre facteur. Le produit n’augmente pas forcément de 1.')
write('exercices.txt','\n'.join(E));write('exercices_retires.txt','')
write('etat.json',json.dumps({'statut':'en_cours','agent':'Codex directement — sans sous-agent','maj':'2026-11-14'},ensure_ascii=False))
