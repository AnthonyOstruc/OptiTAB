"""Rédaction initiale. Ne pas relancer après les retouches des fichiers finaux."""
from pathlib import Path
import re
D=Path(__file__).resolve().parent
def write(n,t):
 t=re.sub(r'(?<=\d) (?=\d{3}(?!\d))','\u00a0',t)
 (D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_345.txt',r'''Titre: Multiplier en colonnes par un chiffre

<!-- optitab:1 -->
::: objectifs
- Poser le petit facteur sous les unités.
- Multiplier en commençant par les unités, puis aller vers la gauche.
- Comprendre une retenue comme un échange vers le rang suivant.
- Ajouter la retenue après le produit du rang, puis vérifier le résultat.
:::

## I. Réunir des groupes égaux

Trois boîtes contiennent chacune 246 jetons. Pour trouver le total, on peut réunir trois quantités égales. La multiplication 246 × 3 résume cette addition.

[IMAGE_1]

::: rappel Choisir une méthode
Quand un calcul est facile mentalement, on garde cette méthode. Pour des nombres moins commodes, la multiplication en colonnes permet d’organiser les produits des unités, des dizaines et des centaines. Les nombres multipliés sont les **facteurs** ; le résultat est le **produit**.
:::

## II. Poser et comprendre les retenues

::: methode Préparer les colonnes
Écrire 246, puis placer le facteur 3 sous le chiffre des unités, donc sous 6. Tracer le trait du résultat. M, C, D et U signifient milliers, centaines, dizaines et unités. On commence à droite, dans les unités.
:::

::: exemple Les unités : un échange
6 × 3 = 18 unités. On échange dix de ces unités contre une dizaine. Il reste huit unités : on écrit 8 dans la colonne U et on garde une dizaine pour la colonne D. C’est la retenue 1.
:::

[IMAGE_2]

::: methode Poursuivre 246 × 3
1. Unités : 6 × 3 = 18. Écrire 8 et retenir 1 dizaine.
2. Dizaines : 4 × 3 = 12 dizaines, puis ajouter la dizaine retenue : 12 + 1 = 13 dizaines. Écrire 3 et retenir 1 centaine.
3. Centaines : 2 × 3 = 6 centaines, puis 6 + 1 = 7 centaines. Écrire 7.
:::

[IMAGE_3]

::: resultat
246 × 3 = 738 jetons. Vérification : 200 × 3 = 600 ; 40 × 3 = 120 ; 6 × 3 = 18. Puis 600 + 120 + 18 = 738.
:::

Les petites retenues vertes du dessin sont déjà utilisées dans le calcul du rang suivant. Elles ne changent pas le nombre de départ.

::: attention Multiplier, puis ajouter la retenue
Pour les dizaines de 246 × 3, faire 4 × 3, puis ajouter 1. Ne pas ajouter d’abord la retenue à 4 pour multiplier le tout par 3 : la retenue serait alors comptée trois fois.
:::

## III. Écrire les zéros et les milliers

::: exemple 325 × 4, pas à pas
Unités : 5 × 4 = 20 ; écrire 0, retenir 2 dizaines.

Dizaines : 2 × 4 = 8, puis 8 + 2 = 10 ; écrire 0, retenir 1 centaine.

Centaines : 3 × 4 = 12, puis 12 + 1 = 13 centaines. Comme il n’y a plus de chiffre à multiplier, écrire ces 13 centaines : une dans M et trois dans C.
:::

[IMAGE_4]

::: resultat
325 × 4 = 1 300. Les deux zéros gardent les places des dizaines et des unités. Vérification : 1 200 + 80 + 20 = 1 300.
:::

::: retenir Quand le nombre contient un zéro
La colonne existe même si le chiffre vaut zéro. Multiplier ce zéro, puis ajouter la retenue éventuelle. Ne sauter aucune colonne. Un résultat intermédiaire peut dépasser neuf : on échange alors dix éléments d’un rang contre un élément du rang suivant.
:::

## IV. Vérifier et répondre

::: methode Trois contrôles
1. Vérifier l’alignement : le facteur à un chiffre est sous les unités, même dans une écriture comme 3 × 246.
2. Vérifier les produits des tables et chaque retenue, ajoutée une seule fois après le produit.
3. Contrôler par décomposition ou estimation. Par exemple 200 × 3 = 600 et 300 × 3 = 900 : 738 se situe bien entre les deux.
:::

::: retenir
Unités d’abord, puis dizaines, puis centaines. À chaque rang : multiplier, ajouter la retenue reçue, écrire le chiffre et garder la nouvelle retenue s’il en faut une. Au dernier rang, écrire tout ce qui reste à gauche. Dans un problème, ajouter l’unité et une phrase de réponse.
:::
''')
write('fiche_283.txt',r'''Titre: Multiplier en colonnes par un chiffre

<!-- optitab:1 -->
::: methode Dans le bon ordre
Placer le facteur à un chiffre sous les unités. Commencer par les unités. À chaque rang : multiplier, puis ajouter la retenue ; écrire le chiffre de ce rang et échanger si nécessaire.
:::

[IMAGE_1]

::: exemple Pour 246 × 3
6 × 3 = 18 : écrire 8, retenir 1 dizaine.

4 × 3 = 12 ; 12 + 1 = 13 : écrire 3, retenir 1 centaine.

2 × 3 = 6 ; 6 + 1 = 7 : écrire 7. Donc 246 × 3 = 738.
:::

::: attention Les retenues
Une retenue vient du rang précédent. L’ajouter **après** le produit du rang, sans la multiplier encore. Ne pas sauter un zéro ; au dernier rang, écrire toute la quantité restante à gauche.
:::

::: retenir Vérifier
Contrôler les tables, les rangs et les retenues. Vérifier par décomposition : 600 + 120 + 18 = 738. Dans un problème, écrire ce que compte le résultat.
:::
''')
EX=[]
def exercise(oid,title,statement,questions,answers,error,level='medium'):
 assert len(questions)==len(answers)==3
 t=f'=== {title}\nId: {oid}\nDifficulté: {level}\n\nÉnoncé:\n<!-- optitab:1 -->\n{statement}\n\n'
 t+='\n'.join(f'{i}. {q}' for i,q in enumerate(questions,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for i,(h,m,r,v,short) in enumerate(answers,1):t+=f'\n## Question {i} : {h}\n\n::: methode\n{m}\n:::\n\n::: etape Raisonnement\n{r}\n:::\n\n::: resultat\n{v}\n:::\n'
 t+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{i}. {a[4]}' for i,a in enumerate(answers,1))+'\n\n===\n';EX.append(t)
exercise(4707,'Découverte - Multiplier chaque rang sans retenue',
'''On cherche 123 × 3. Le cadre aide à aligner les rangs. Les cases de résultat sont vides ; celle des milliers peut rester vide si elle n’est pas nécessaire.

[IMAGE_1]''',
['Sous quel chiffre doit-on placer le facteur 3 ? Pourquoi ?', 'Effectuer le calcul, des unités vers les centaines.', 'Vérifier le résultat en séparant 123 en centaines, dizaines et unités.'],[
('Aligner les unités','Le petit facteur est un nombre d’unités.', 'Le chiffre des unités de 123 est 3. On place le facteur 3 juste en dessous. Les chiffres 2 et 1 restent dans les colonnes D et C.', 'Le facteur 3 se place sous le 3 des unités.', 'Sous le 3 des unités de 123.'),
('Calculer de droite à gauche','Multiplier chaque chiffre par 3 ; ici, aucun échange n’est nécessaire.', 'Unités : 3 × 3 = 9.\n\nDizaines : 2 × 3 = 6.\n\nCentaines : 1 × 3 = 3.\n\n[IMAGE_2]', '123 × 3 = 369.', '9 unités, 6 dizaines, 3 centaines : 369.'),
('Recomposer les trois produits','Les trois rangs représentent 100, 20 et 3.', '100 × 3 = 300 ; 20 × 3 = 60 ; 3 × 3 = 9. On réunit : 300 + 60 + 9 = 369.', 'Le calcul posé est confirmé : 369.', '300 + 60 + 9 = 369.')
], 'Le chiffre des centaines est traité en dernier. Ne pas placer le facteur sous les centaines.', 'easy')
exercise(4708,'Entraînement - Reporter la retenue au rang suivant',
'''Poser 247 × 4. Les cases sont à compléter ; les retenues ne sont pas encore écrites.

[IMAGE_1]''',
['Calculer le produit des unités. Quel chiffre écrit-on et quelle quantité retient-on ?', 'Terminer les dizaines, puis les centaines, et donner le produit.', 'Expliquer la valeur des deux retenues utilisées, avec leurs rangs.'],[
('Échanger les unités','Dix unités deviennent une dizaine.', '7 × 4 = 28 unités. On écrit 8 dans U et on retient 2 dizaines.\n\n[IMAGE_3]', 'Écrire 8 ; retenir 2 dizaines.', '28 unités : 8 unités et 2 dizaines retenues.'),
('Utiliser chaque retenue une fois','Multiplier le chiffre du rang, puis ajouter ce qui arrive du rang précédent.', 'Dizaines : 4 × 4 = 16 ; 16 + 2 = 18 dizaines. Écrire 8, retenir 1 centaine.\n\nCentaines : 2 × 4 = 8 ; 8 + 1 = 9 centaines.\n\n[IMAGE_2]', '247 × 4 = 988.', '8 unités ; 8 dizaines ; 9 centaines : 988.'),
('Nommer les quantités échangées','Le rang donne la valeur du petit chiffre.', 'Le premier petit 2 représente deux dizaines, soit 20 unités. Le petit 1 au-dessus des centaines représente une centaine, soit dix dizaines. Ces quantités sont ajoutées au rang où elles arrivent.', 'Première retenue : 2 dizaines ; suivante : 1 centaine.', '2 dizaines, puis 1 centaine.')
], 'Une retenue n’est pas un chiffre ajouté au nombre 247 : elle sert au produit du rang suivant.')
exercise(4709,'Entraînement - Faire apparaître les milliers',
'''On cherche 386 × 4. Le tableau comprend une colonne des milliers, si elle devient nécessaire.

[IMAGE_1]''',
['Avant de poser, encadrer le produit en utilisant 300 et 400.', 'Effectuer la multiplication et détailler les retenues.', 'Expliquer comment les milliers apparaissent à la dernière étape.'],[
('Prévoir une taille de résultat','386 est compris entre 300 et 400.', '300 × 4 = 1 200 et 400 × 4 = 1 600. Le produit cherché est donc plus grand que 1 200 et plus petit que 1 600.', 'Produit entre 1 200 et 1 600.', 'Entre 1 200 et 1 600.'),
('Calculer avec les échanges','Commencer par les unités et reporter chaque retenue.', 'Unités : 6 × 4 = 24 ; écrire 4, retenir 2 dizaines.\n\nDizaines : 8 × 4 = 32 ; 32 + 2 = 34 ; écrire 4, retenir 3 centaines.\n\nCentaines : 3 × 4 = 12 ; 12 + 3 = 15 centaines.\n\n[IMAGE_2]', '386 × 4 = 1 544, dans l’intervalle prévu.', '386 × 4 = 1 544.'),
('Transformer quinze centaines','Dix centaines font un millier.', 'Les 15 centaines obtenues à gauche représentent un millier et cinq centaines. Les quatre dizaines et quatre unités déjà écrites restent à leur place.', 'Écrire 1 dans M et 5 dans C.', '15 centaines donnent 1 millier et 5 centaines.')
], 'La dernière étape peut donner deux chiffres : il faut les écrire tous les deux à gauche.')
exercise(4710,'Entraînement - Ne sauter aucune colonne',
'''Calculer 507 × 6. Un zéro apparaît dans le nombre de départ ; on garde sa colonne.

[IMAGE_1]''',
['Que représente le zéro de 507 ? Pourquoi ne doit-on pas écrire 57 à la place ?', 'Effectuer le calcul en traitant aussi la colonne du zéro.', 'Noé lit seulement 342 comme résultat. Expliquer quelle place manque dans son écriture.'],[
('Lire le nombre de départ','Un zéro garde un rang vide.', '507 contient cinq centaines, zéro dizaine et sept unités. Dans 57, le 5 serait dans les dizaines : ce ne serait plus le même nombre.', 'Le zéro garde la place des dizaines de 507.', 'Zéro dizaine ; 507 et 57 sont différents.'),
('Multiplier zéro puis ajouter la retenue','Le produit du zéro peut recevoir une retenue.', 'Unités : 7 × 6 = 42 ; écrire 2, retenir 4 dizaines.\n\nDizaines : 0 × 6 = 0 ; 0 + 4 = 4 dizaines. Écrire 4, sans nouvelle retenue.\n\nCentaines : 5 × 6 = 30 centaines, soit trois milliers et zéro centaine.\n\n[IMAGE_2]', '507 × 6 = 3 042.', '507 × 6 = 3 042.'),
('Garder aussi le rang vide du résultat','Lire les chiffres dans M, C, D et U.', 'Le résultat contient trois milliers, zéro centaine, quatre dizaines et deux unités. En écrivant 342, Noé déplace le 3 dans les centaines. Il a oublié le zéro des centaines.', 'Il manque le zéro des centaines : 3 042.', 'Garder le zéro dans C : 3 042.')
], 'Zéro fois six donne zéro, mais la retenue de quatre dizaines s’ajoute ensuite : on ne doit pas l’oublier.')
exercise(4711,'Entraînement - Comprendre les zéros du produit',
'''Poser 875 × 8. On peut garder la trace des retenues au-dessus des colonnes.

[IMAGE_1]''',
['Effectuer le calcul et préciser les échanges à chaque rang.', 'Pourquoi le produit se termine-t-il par trois zéros ? Vérifier en doublant le produit 875 × 4, qui vaut 3 500.', 'Sans refaire toute la multiplication, déduire 876 × 8 et expliquer la quantité ajoutée.'],[
('Enchaîner les échanges','Écrire le chiffre du rang et transmettre le reste au suivant.', 'Unités : 5 × 8 = 40 ; écrire 0, retenir 4 dizaines.\n\nDizaines : 7 × 8 = 56 ; 56 + 4 = 60 ; écrire 0, retenir 6 centaines.\n\nCentaines : 8 × 8 = 64 ; 64 + 6 = 70 centaines.\n\n[IMAGE_2]', '875 × 8 = 7 000.', '875 × 8 = 7 000 ; retenues 4 dizaines, puis 6 centaines.'),
('Lire les trois rangs vides','Les échanges ont laissé zéro unité, zéro dizaine et zéro centaine.', 'Les 70 centaines font sept milliers, sans centaine restante. Les colonnes C, D et U portent donc chacune zéro. Vérification : 3 500 + 3 500 = 7 000.', 'Trois zéros gardent les rangs C, D et U.', 'Sept milliers ; vérification 3 500 + 3 500 = 7 000.'),
('Augmenter chaque groupe d’une unité','876 est plus grand que 875 d’une unité, prise huit fois.', 'Chaque groupe gagne une unité ; avec huit groupes, on ajoute huit au produit précédent : 7 000 + 8 = 7 008.', '876 × 8 = 7 008.', 'Ajouter 8 : 7 008.')
], 'Les zéros ne sont pas décoratifs : 7, 70, 700 et 7 000 n’ont pas la même valeur.')
exercise(4712,'Entraînement - Croiser deux méthodes de calcul',
'''On cherche 409 × 5. On utilisera d’abord la décomposition, puis la multiplication posée pour vérifier.

[IMAGE_1]''',
['Décomposer 409 en deux parties utiles et calculer le produit mentalement.', 'Poser la multiplication et comparer avec le premier résultat.', 'Pour 40 × 5, faut-il absolument poser ? Donner une méthode plus courte.'],[
('Séparer les centaines et les unités','Le zéro dizaine permet une décomposition en 400 et 9.', '409 = 400 + 9. Puis 400 × 5 = 2 000 et 9 × 5 = 45. En réunissant : 2 000 + 45 = 2 045.', '409 × 5 = 2 045.', '2 000 + 45 = 2 045.'),
('Contrôler par les colonnes','Les deux méthodes doivent donner le même produit.', 'Unités : 9 × 5 = 45 ; écrire 5, retenir 4 dizaines.\n\nDizaines : 0 × 5 = 0 ; 0 + 4 = 4 dizaines.\n\nCentaines : 4 × 5 = 20 centaines, soit deux milliers.\n\n[IMAGE_2]', 'Produit posé : 2 045, conforme à la décomposition.', '2 045 dans les deux méthodes.'),
('Utiliser directement les dizaines','Un calcul facile mentalement n’exige pas la pose.', '40 représente quatre dizaines. Cinq fois quatre dizaines donnent vingt dizaines, soit 200.', '40 × 5 = 200, mentalement.', '40 × 5 = 200 : vingt dizaines.')
], 'Le calcul posé est un outil. On garde le calcul mental lorsqu’il est plus simple.')
exercise(4713,'Problème - Préparer les étiquettes d’une imprimerie',
'''Une imprimerie prépare six paquets de 248 étiquettes. Le cadre sert à poser le produit.

[IMAGE_1]''',
['Écrire le produit qui donne le nombre d’étiquettes dans les six paquets.', 'Calculer le total en posant et expliquer les retenues.', 'On ajoute douze étiquettes isolées à ces paquets. Combien d’étiquettes y a-t-il maintenant ?'],[
('Repérer les six groupes égaux','La quantité de chaque paquet est répétée six fois.', 'On cherche six fois 248. Pour poser, on écrit le nombre à trois chiffres au-dessus et le facteur 6 sous ses unités.', 'Opération : 248 × 6.', '248 × 6.'),
('Calculer le contenu des paquets','Traiter les trois rangs et leurs retenues.', 'Unités : 8 × 6 = 48 ; écrire 8, retenir 4 dizaines.\n\nDizaines : 4 × 6 = 24 ; 24 + 4 = 28 ; écrire 8, retenir 2 centaines.\n\nCentaines : 2 × 6 = 12 ; 12 + 2 = 14 centaines.\n\n[IMAGE_2]', 'Les six paquets contiennent 1 488 étiquettes.', '248 × 6 = 1 488 étiquettes.'),
('Ajouter les étiquettes isolées','Les douze étiquettes sont ajoutées une seule fois au total.', '1 488 + 12 = 1 500. On ajoute seulement les douze étiquettes isolées, pas douze par paquet.', 'Il y a maintenant 1 500 étiquettes.', '1 488 + 12 = 1 500 étiquettes.')
], 'Le nombre de paquets multiplie 248. Les douze étiquettes isolées s’ajoutent ensuite au total.')
exercise(4714,'Problème - Prévoir assez de feuilles pour les classes',
'''Sept classes doivent recevoir chacune 125 feuilles. L’école dispose d’une réserve de 900 feuilles.

[IMAGE_1]''',
['Écrire le produit donnant le nombre de feuilles à distribuer.', 'Calculer ce nombre avec une multiplication posée.', 'La réserve suffit-elle ? Dire combien de feuilles restent, ou combien il en manque.'],[
('Modéliser la distribution','Sept quantités égales de 125 sont nécessaires.', 'Chaque classe reçoit 125 feuilles ; sept classes en demandent sept fois autant. La réserve servira ensuite à comparer.', 'Opération : 125 × 7.', '125 × 7.'),
('Effectuer les échanges','Commencer par les unités.', 'Unités : 5 × 7 = 35 ; écrire 5, retenir 3 dizaines.\n\nDizaines : 2 × 7 = 14 ; 14 + 3 = 17 ; écrire 7, retenir 1 centaine.\n\nCentaines : 1 × 7 = 7 ; 7 + 1 = 8 centaines.\n\n[IMAGE_2]', 'Il faut 875 feuilles.', '125 × 7 = 875 feuilles.'),
('Comparer besoin et réserve','Soustraire les feuilles nécessaires de la réserve.', '875 est inférieur à 900 : les feuilles suffisent. Il reste 900 − 875 = 25 feuilles. Vérification : 875 + 25 = 900.', 'Oui, il reste 25 feuilles.', '900 − 875 = 25 feuilles restantes.')
], 'Les 900 feuilles sont la réserve disponible, pas la quantité par classe à multiplier.')
exercise(4715,'Synthèse - Ajouter la retenue après le produit',
'''Pour 38 × 4, Noé écrit 122. Il a écrit 2 après le produit des unités, puis il a oublié la retenue. Le cadre montre l’opération à corriger.

[IMAGE_1]''',
['Calculer le produit des unités et expliquer l’échange oublié.', 'Terminer correctement la multiplication.', 'Au rang des dizaines, faut-il ajouter la retenue aux trois dizaines avant de multiplier, ou l’ajouter après le produit ? Justifier.'],[
('Retrouver les dizaines échangées','Le produit des unités peut contenir des dizaines.', '8 × 4 = 32 unités. Cela fait trois dizaines et deux unités. Noé a gardé les deux unités, mais il doit encore ajouter trois dizaines au rang suivant.\n\n[IMAGE_3]', 'Retenue oubliée : 3 dizaines.', '32 unités : 2 unités écrites et 3 dizaines retenues.'),
('Finir les dizaines','Multiplier les trois dizaines, puis ajouter la retenue.', '3 × 4 = 12 dizaines ; 12 + 3 = 15 dizaines. On écrit une centaine et cinq dizaines, avec les deux unités déjà obtenues.\n\n[IMAGE_2]', '38 × 4 = 152.', '38 × 4 = 152.'),
('Respecter le rôle de la retenue','La retenue vient des unités déjà multipliées.', 'On calcule d’abord 3 × 4, puis on ajoute 3. Ces trois dizaines viennent des 32 unités : elles sont ajoutées une seule fois. Ajouter d’abord trois dizaines aux trois dizaines du départ, puis multiplier par quatre, ferait multiplier la retenue une nouvelle fois.', 'Ajouter la retenue après le produit du rang.', 'Faire 3 × 4, puis ajouter 3 ; ne pas multiplier la retenue.')
], 'Une retenue n’est ni oubliée ni multipliée une deuxième fois : elle s’ajoute après le produit du rang.', 'hard')
write('exercices.txt','\n'.join(EX))
write('exercices_retires.txt','')
print('344 : neuf exercices, 27 questions, cours et fiche rédigés.')
