"""Rédaction initiale uniquement. Les fichiers finaux relus font ensuite foi."""
from pathlib import Path
import re,json
D=Path(__file__).resolve().parent
def write(name,text):
 text=re.sub(r'(?<=\d) (?=\d{3}(?!\d))','\u00a0',text)
 (D/name).write_text(text.strip()+'\n',encoding='utf-8')
write('cours_344.txt',r'''Titre: Multiplier par 4 et par 8

<!-- optitab:1 -->
::: objectifs
- Comprendre pourquoi deux doubles donnent quatre fois la quantité.
- Multiplier par 8 en doublant trois fois.
- Garder les résultats intermédiaires et vérifier le nombre de doubles.
- Choisir une table ou les dizaines quand c’est plus rapide.
:::

## I. Voir les groupes qui doublent

Un petit sachet contient trois jetons. On prend deux sachets identiques, puis quatre, puis huit. À chaque étape, on prend deux fois toute la collection précédente.

[IMAGE_1]

::: exemple Une collection qui grandit
Un sachet : 3 jetons. Deux sachets : 3 + 3 = 6 jetons. Quatre sachets : 6 + 6 = 12 jetons. Huit sachets : 12 + 12 = 24 jetons. On n’ajoute pas toujours trois : on double la quantité que l’on vient de trouver.
:::

::: propriete Compter les doubles
**Multiplier par 4, c’est doubler deux fois de suite** : on passe d’une fois à deux fois, puis à quatre fois.

**Multiplier par 8, c’est doubler trois fois de suite** : une fois, deux fois, quatre fois, puis huit fois.
:::

## II. Multiplier par quatre

::: methode Deux doubles pour 45 × 4
1. Doubler 45 : 45 + 45 = 90.
2. Doubler le résultat 90 : 90 + 90 = 180.
Ainsi, 45 × 4 = 180. La dernière quantité représente quatre groupes de 45.
:::

[IMAGE_2]

Les flèches des chaînes signifient « multiplier par deux », donc « doubler ». Les indications à gauche comptent les groupes du nombre de départ.

::: attention Deux doubles, pas deux additions du départ
Pour 19 × 4, on trouve d’abord 19 + 19 = 38. Ajouter seulement encore 19 donnerait 57 : cela ne ferait que trois groupes de 19. Il faut doubler 38 : 38 + 38 = 76. Donc 19 × 4 = 76.
:::

## III. Multiplier par huit

::: methode Trois doubles pour 27 × 8
1. Premier double : 27 + 27 = 54, soit deux groupes de 27.
2. Deuxième double : 54 + 54 = 108, soit quatre groupes de 27.
3. Troisième double : 108 + 108 = 216, soit huit groupes de 27.
Ainsi, 27 × 8 = 216. On peut écrire 27 → 54 → 108 → 216 sur l’ardoise.
:::

[IMAGE_3]

::: retenir Dans les deux ordres
8 × 27 = 216 comme 27 × 8 = 216. On double le nombre 27 trois fois, même si 8 est écrit en premier. Pour 4 × 45, on double 45 deux fois.
:::

## IV. Choisir et contrôler

::: exemple Une méthode plus courte
6 × 4 = 24 est un fait de table. Pour 8 × 40, on peut calculer 8 × 4 dizaines : 32 dizaines, soit 320. Il n’est pas nécessaire de refaire une longue chaîne quand le résultat vient directement d’une table ou des dizaines.
:::

::: methode Vérifier avant de répondre
Compter les flèches : deux pour ×4, trois pour ×8. À chaque flèche, doubler le nombre juste avant. Vérifier un double en séparant centaines, dizaines et unités si nécessaire : le double de 108 est 200 + 16 = 216. Écrire l’unité dans un problème.
:::

::: conseil Devenir plus à l’aise
Les traces sur l’ardoise sont autorisées pour soulager la mémoire. Comprendre d’abord, puis alléger les traces quand on réussit. En fin de CE2, l’objectif général des procédures de calcul mental est d’obtenir quinze résultats en trois minutes sur une série adaptée et variée ; ce n’est pas une obligation de chronométrer chaque découverte.
:::

::: retenir
×4 : double, puis double. ×8 : double, puis double, puis double. Doubler veut dire ajouter le nombre à lui-même, jamais ajouter 2. Les règles de zéro restent vraies : 0 × 4 = 0 et 0 × 8 = 0.
:::
''')
write('fiche_282.txt',r'''Titre: Multiplier par 4 et par 8

<!-- optitab:1 -->
::: retenir Les deux repères
Pour multiplier par 4, doubler deux fois. Pour multiplier par 8, doubler trois fois. À chaque fois, doubler le **dernier résultat**.
:::

[IMAGE_1]

::: methode Un exemple
27 × 8 : 27 + 27 = 54 ; 54 + 54 = 108 ; 108 + 108 = 216. Donc 27 × 8 = 216. Les nombres à gauche de la chaîne indiquent une fois, deux fois, quatre fois, puis huit fois 27.
:::

::: attention Compter les étapes
Deux doubles donnent quatre groupes ; trois doubles donnent huit groupes. Doubler n’est pas ajouter 2, ni ajouter toujours le nombre de départ.
:::

::: retenir Choisir et vérifier
Utiliser directement une table ou les dizaines quand c’est plus court. Sinon, noter les doubles sur l’ardoise. Contrôler chaque double et le nombre de flèches ; dans un problème, écrire l’unité du résultat.
:::
''')

EX=[]
def exercise(oid,title,enonce,questions,answers,error,level='medium'):
 assert len(questions)==len(answers)==3
 t=f'=== {title}\nId: {oid}\nDifficulté: {level}\n\nÉnoncé:\n<!-- optitab:1 -->\n{enonce.strip()}\n\n'
 t+='\n'.join(f'{j}. {q}' for j,q in enumerate(questions,1))
 t+='\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(heading,method,reason,result,short) in enumerate(answers,1):
  t+=f'\n## Question {j} : {heading}\n\n::: methode\n{method}\n:::\n\n::: etape Raisonnement\n{reason}\n:::\n\n::: resultat\n{result}\n:::\n'
 t+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
 t+='\n'.join(f'{j}. {a[4]}' for j,a in enumerate(answers,1))+'\n\n===\n'
 EX.append(t)
exercise(4698,'Découverte - Passer de un à quatre groupes',
'''Un sachet contient 18 jetons. On réunit deux sachets identiques, puis quatre. Les rectangles sont des sachets ; chacun porte son nombre de jetons. Les totaux sont à trouver.

[IMAGE_1]''',
['Combien de jetons y a-t-il dans deux sachets ? Écrire une addition.',
 'Combien y en a-t-il dans quatre sachets ? Doubler la quantité précédente.',
 'Écrire le produit correspondant aux quatre sachets et expliquer pourquoi deux doubles suffisent.'],
[
('Compter deux sachets','Réunir deux quantités égales de 18.', '18 + 18 = 36 : les deux sachets contiennent ensemble 36 jetons.', 'Deux sachets : 36 jetons.', '18 + 18 = 36 jetons.'),
('Doubler toute la première collection','Quatre sachets sont deux groupes de deux sachets.', 'On réunit deux collections de 36 jetons : 36 + 36 = 72.\n\n[IMAGE_2]', 'Quatre sachets : 72 jetons.', '36 + 36 = 72 jetons.'),
('Relier les doubles au produit','Compter les sachets plutôt que les additions seules.', 'On part d’un sachet. Le premier double en donne deux ; le deuxième double en donne quatre. La quantité est donc prise quatre fois.', '18 × 4 = 72 ; deux doubles.', '18 × 4 = 72 ; un sachet, puis deux, puis quatre.')
], 'Après le premier double, doubler 36, pas seulement ajouter encore 18.', 'easy')
exercise(4699,'Entraînement - Calculer quatre fois une quantité',
'''Calculer 16 × 4 ; 35 × 4 ; 75 × 4. Chaque flèche de la chaîne signifie « doubler ». Le dessin aide pour 16 × 4.

[IMAGE_1]''',
['Écrire le premier double de chacun des nombres 16, 35 et 75.',
 'Doubler chacun de ces résultats pour donner les trois produits par 4.',
 'Expliquer le passage à une centaine entière dans le calcul avec 75.'],
[
('Préparer trois premiers doubles','Ajouter chaque nombre à lui-même.', '16 + 16 = 32.\n\n35 + 35 = 70.\n\n75 + 75 = 150.', 'Premiers doubles : 32 ; 70 ; 150.', '32 ; 70 ; 150.'),
('Doubler les résultats obtenus','Multiplier par quatre demande deux doubles.', '32 + 32 = 64, donc 16 × 4 = 64.\n\n70 + 70 = 140, donc 35 × 4 = 140.\n\n150 + 150 = 300, donc 75 × 4 = 300.\n\n[IMAGE_2]', '16 × 4 = 64 ; 35 × 4 = 140 ; 75 × 4 = 300.', '64 ; 140 ; 300.'),
('Comprendre les centaines','Compter les dizaines de 150.', '150 représente 15 dizaines. Le double fait 30 dizaines, soit trois centaines : 300. Les dizaines et les unités sont alors à zéro.\n\n[IMAGE_3]', '150 + 150 = 300, soit trois centaines.', '15 dizaines doublées donnent 30 dizaines, soit 300.')
], 'Deux doubles de 75 donnent 300 : le premier résultat 150 n’est que le produit par 2.')
exercise(4700,'Entraînement - Aller jusqu’au troisième double',
'''Calculer 13 × 8 ; 25 × 8 ; 45 × 8. Chaque flèche signifie « doubler ». La chaîne du dessin est à compléter pour 13.

[IMAGE_1]''',
['Pour 13 × 8, écrire les trois doubles successifs et le résultat.',
 'Calculer 25 × 8 et 45 × 8 avec les étapes intermédiaires.',
 'Pour 25 × 8, expliquer à quoi correspondent le deuxième double et le troisième.'],
[
('Doubler trois fois treize','Doubler le résultat juste avant.', '13 + 13 = 26 ; 26 + 26 = 52 ; 52 + 52 = 104.\n\n[IMAGE_2]', '13 × 8 = 104.', '13 → 26 → 52 → 104 ; produit 104.'),
('Garder les trois étapes','Noter les doubles pour ne pas en oublier.', 'Pour 25 : 25 + 25 = 50 ; 50 + 50 = 100 ; 100 + 100 = 200. Donc 25 × 8 = 200.\n\nPour 45 : 45 + 45 = 90 ; 90 + 90 = 180 ; 180 + 180 = 360. Donc 45 × 8 = 360.', '25 × 8 = 200 ; 45 × 8 = 360.', '25 → 50 → 100 → 200 ; 45 → 90 → 180 → 360.'),
('Distinguer quatre et huit fois','Compter les groupes de 25 après chaque double.', 'Le deuxième double donne quatre groupes de 25, donc 100. Le troisième donne huit groupes de 25, donc 200. S’arrêter à 100 reviendrait à calculer 25 × 4.\n\n[IMAGE_3]', 'Deuxième double : quatre fois ; troisième : huit fois.', '100 = 25 × 4 ; 200 = 25 × 8.')
], 'Trois doubles correspondent à ×8, pas à ×6 : les groupes passent de 1 à 2, puis 4, puis 8.')
exercise(4701,'Entraînement - Compléter puis prolonger une chaîne',
'''Le départ est 37. Chaque flèche signifie « doubler » ; les deux cases suivantes sont inconnues.

[IMAGE_1]''',
['Compléter les deux cases en écrivant les deux additions.',
 'Quel produit a-t-on obtenu après ces deux flèches ? Expliquer.',
 'Prolonger la chaîne d’une seule flèche pour calculer 37 × 8.'],
[
('Remplir les deux cases','Prendre le double à chaque flèche.', '37 + 37 = 74 ; puis 74 + 74 = 148.\n\n[IMAGE_2]', 'Cases : 74 puis 148.', '37 → 74 → 148.'),
('Identifier le facteur quatre','Deux doubles donnent quatre groupes de départ.', 'La première flèche donne deux groupes de 37. La deuxième donne deux groupes de deux, donc quatre groupes de 37.', '37 × 4 = 148.', '37 × 4 = 148 : deux doubles.'),
('Faire un double de plus','Passer de quatre à huit groupes.', 'On double le dernier nombre : 148 + 148 = 296. Vérification du double : 100 + 100 = 200 ; 48 + 48 = 96 ; 200 + 96 = 296.\n\n[IMAGE_3]', '37 × 8 = 296.', '148 + 148 = 296 ; 37 × 8 = 296.')
], 'Une flèche supplémentaire fait passer de ×4 à ×8. Elle n’ajoute pas seulement 37.')
exercise(4702,'Entraînement - Garder les rangs dans les doubles',
'''Calculer 125 × 8 ; 250 × 4 ; 1 200 × 4. La chaîne aide pour 125 × 8 ; chaque flèche signifie « doubler ».

[IMAGE_1]''',
['Calculer 125 × 8 en notant tous les doubles.',
 'Calculer 250 × 4 et 1 200 × 4 ; écrire les étapes.',
 'Pourquoi 125 × 8 et 250 × 4 donnent-ils le même résultat ? Expliquer avec les groupes.'],
[
('Atteindre mille','Doubler trois fois, en gardant tous les rangs.', '125 + 125 = 250 ; 250 + 250 = 500 ; 500 + 500 = 1 000.\n\n[IMAGE_2]', '125 × 8 = 1 000.', '125 → 250 → 500 → 1 000.'),
('Calculer deux chaînes de deux doubles','Pour ×4, doubler deux fois.', '250 + 250 = 500 ; 500 + 500 = 1 000. Donc 250 × 4 = 1 000.\n\n1 200 + 1 200 = 2 400 ; 2 400 + 2 400 = 4 800. Donc 1 200 × 4 = 4 800.', '250 × 4 = 1 000 ; 1 200 × 4 = 4 800.', '250 → 500 → 1 000 ; 1 200 → 2 400 → 4 800.'),
('Regrouper les huit paquets par deux','Deux groupes de 125 font un groupe de 250.', 'Huit groupes de 125 peuvent être réunis deux par deux. Cela donne quatre groupes de 250. On n’ajoute et on n’enlève rien ; la quantité totale reste mille.', 'Huit fois 125 et quatre fois 250 représentent la même quantité.', '8 groupes de 125 = 4 groupes de 250 : même total 1 000.')
], 'Dans 1 200, le 2 compte des centaines. Son double est 2 400, pas 2 040.')
exercise(4703,'Entraînement - Choisir le chemin le plus court',
'''On propose 4 × 8 ; 8 × 30 ; 4 × 26. Le dessin peut aider pour le dernier produit. Chaque flèche signifie « doubler ».

[IMAGE_1]''',
['Choisir une méthode pour chaque calcul : table connue, dizaines ou doubles.',
 'Calculer les trois produits et détailler les doubles pour 4 × 26.',
 'Donner 26 × 4 sans refaire la chaîne et expliquer pourquoi.'],
[
('Choisir des appuis connus','Éviter les étapes inutiles quand un résultat est connu.', '4 × 8 est dans les tables. Pour 8 × 30, on compte des dizaines. Pour 4 × 26, deux doubles de 26 sont pratiques. La décomposition de 26 en 20 et 6 serait aussi possible.', 'Table ; dizaines ; deux doubles.', '4 × 8 : table ; 8 × 30 : dizaines ; 4 × 26 : doubles.'),
('Effectuer les trois calculs','Appliquer chaque méthode choisie.', '4 × 8 = 32.\n\n8 × 30 : huit fois trois dizaines donnent 24 dizaines, soit 240.\n\nPour 4 × 26 : 26 + 26 = 52 ; 52 + 52 = 104.\n\n[IMAGE_2]', '32 ; 240 ; 104.', '4 × 8 = 32 ; 8 × 30 = 240 ; 4 × 26 = 104.'),
('Changer l’ordre des facteurs','Les deux facteurs peuvent échanger leur place.', '26 × 4 et 4 × 26 ont la même valeur. Le calcul précédent donne donc directement la réponse.', '26 × 4 = 104.', '26 × 4 = 104, comme 4 × 26.')
], 'Le facteur 4 peut être placé à gauche : on double toujours le nombre 26 deux fois.')
exercise(4704,'Problème - Réunir quatre classes',
'''Quatre classes comptent chacune 28 élèves. Les rectangles représentent des classes de même effectif, réunies d’abord par deux, puis par quatre. Les totaux sont à chercher.

[IMAGE_1]''',
['Écrire le produit qui donne le nombre total d’élèves et expliquer les facteurs.',
 'Calculer ce nombre par doubles successifs.',
 'Pour chanter, on partage ensuite tous ces élèves en deux groupes égaux. Combien d’élèves y a-t-il dans chaque groupe ?'],
[
('Repérer les quatre quantités égales','Compter les classes et les élèves par classe.', 'Il y a quatre classes, chacune avec 28 élèves. On cherche donc quatre fois 28.', 'Opération : 4 × 28.', '4 × 28 : quatre classes de 28 élèves.'),
('Réunir deux classes puis quatre','Le double de deux classes en donne quatre.', '28 + 28 = 56 élèves dans deux classes. Puis 56 + 56 = 112 élèves dans quatre classes.\n\n[IMAGE_2]', 'Les quatre classes réunissent 112 élèves.', '28 → 56 → 112 : 112 élèves.'),
('Prendre la moitié du total','Chercher deux quantités égales dont la somme fait 112.', '56 + 56 = 112. Chaque groupe de chant contient donc 56 élèves. On retrouve l’effectif de deux classes.', 'Chaque groupe contient 56 élèves.', 'La moitié de 112 est 56 élèves.')
], 'Le 4 compte des classes ; le résultat compte des élèves. On ne fait pas 28 + 4.')
exercise(4705,'Problème - Peser huit paquets de graines',
'''Huit paquets contiennent chacun 75 g de graines. Les rectangles représentent des paquets de 75 g. On les réunit par doubles successifs.

[IMAGE_1]''',
['Écrire l’opération donnant la masse totale et préciser l’unité.',
 'Calculer la masse des graines dans les huit paquets en trois doubles.',
 'On verse toutes ces graines dans un récipient vide de 100 g. Quelle est la masse du récipient rempli ?'],
[
('Choisir une multiplication','Huit masses identiques sont réunies.', 'Chaque paquet contient 75 g de graines. Pour huit paquets, on calcule 8 × 75 et on répond en grammes.', 'Opération : 8 × 75, résultat en grammes.', '8 × 75 ; unité : g.'),
('Passer de un à huit paquets','Doubler trois fois la masse précédente.', '75 + 75 = 150 g pour deux paquets.\n\n150 + 150 = 300 g pour quatre paquets.\n\n300 + 300 = 600 g pour huit paquets.\n\n[IMAGE_2]', 'Les huit paquets contiennent 600 g de graines.', '75 → 150 → 300 → 600 : 600 g.'),
('Ajouter la masse du récipient','La masse remplie réunit graines et récipient vide.', 'Les graines pèsent 600 g ; le récipient vide pèse 100 g. On additionne : 600 + 100 = 700 g.', 'Le récipient rempli pèse 700 g.', '600 + 100 = 700 g.')
], 'Le résultat de 8 × 75 représente les graines seules. Les 100 g du récipient s’ajoutent une seule fois.')
exercise(4706,'Synthèse - Corriger une fausse suite de doubles',
'''Pour calculer 23 × 4, Lina double 23, puis ajoute encore 23 au résultat. Le schéma indique la chaîne de doubles qu’elle devrait suivre. Chaque flèche signifie « doubler ».

[IMAGE_1]''',
['Calculer ce qu’obtient Lina et dire combien de groupes de 23 elle a réunis.',
 'Corriger sa méthode pour obtenir 23 × 4.',
 'Prolonger la chaîne correcte pour obtenir 23 × 8. Expliquer le nombre total de doubles.'],
[
('Compter les groupes réellement réunis','Écrire les deux additions proposées.', 'Lina fait 23 + 23 = 46, puis 46 + 23 = 69. Elle a réuni trois groupes de 23 : les deux premiers, puis un seul de plus.', 'Lina obtient 69, soit trois fois 23.', '46 puis 69 : trois groupes de 23.'),
('Doubler le premier résultat','Pour quatre groupes, doubler les deux groupes déjà obtenus.', 'Le premier double est 46. Il faut faire 46 + 46 = 92.\n\n[IMAGE_2]', '23 × 4 = 92.', '23 → 46 → 92 ; produit 92.'),
('Doubler une troisième fois','Passer de quatre à huit groupes de 23.', '92 + 92 = 184. On a fait trois doubles depuis 23 : 23 → 46 → 92 → 184.\n\n[IMAGE_3]', '23 × 8 = 184 ; trois doubles au total.', '23 × 8 = 184, après trois doubles.')
], 'Ajouter le nombre de départ n’est pas doubler le dernier résultat. Doubler 46 veut dire faire 46 + 46.', 'hard')
write('exercices.txt','\n'.join(EX))
write('exercices_retires.txt','# Aucun retrait : neuf identifiants conservés, 4698 à 4706.')
print('343 : cours, fiche et neuf exercices rédigés ; 27 questions.')
