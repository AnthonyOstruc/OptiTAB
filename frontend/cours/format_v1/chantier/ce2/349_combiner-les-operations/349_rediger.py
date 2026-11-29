"""Rédaction initiale unique ; les fichiers finaux relus font ensuite foi."""
from pathlib import Path
import re
D=Path(__file__).resolve().parent
def write(name,t):
 t=re.sub(r'(?<=\d) (?=\d{3}(?!\d))','\u00a0',t)
 t=re.sub(r'(?<=\d) (?=€\b|€|cm\b|g\b)','\u00a0',t)
 (D/name).write_text(t.strip()+'\n',encoding='utf-8')

write('cours_350.txt','''Titre: Combiner les opérations

<!-- optitab:1 -->
::: objectifs
- Comprendre ce que l’on cherche avant de choisir les opérations.
- Organiser deux ou trois étapes et nommer chaque résultat.
- Combiner des groupes égaux, un ajout, un retrait ou un partage.
- Vérifier la réponse dans l’histoire.
:::

## I. Des groupes différents à réunir

On prépare deux boîtes de 7 craies et trois boîtes de 5 craies. Combien y a-t-il de craies en tout ? On ne peut pas multiplier le nombre de toutes les boîtes par 7 : elles ne contiennent pas toutes la même quantité.

[IMAGE_1]

::: methode Deux branches, puis le total
1. Deux boîtes de 7 : 2 × 7 = 14 craies.
2. Trois boîtes de 5 : 3 × 5 = 15 craies.
3. Réunir les deux collections : 14 + 15 = 29 craies.
:::

[IMAGE_2]

::: attention Ce que chaque nombre compte
2 et 3 comptent des boîtes ; 7 et 5 comptent des craies dans une boîte. On ne peut pas additionner ces quatre nombres pour trouver toutes les craies.
:::

## II. Choisir un ordre utile

::: methode Partir de la question finale
Reformuler l’histoire. Chercher ce qu’il faut connaître juste avant de répondre. Faire un schéma, prévoir les étapes, puis calculer. Après chaque calcul, écrire ce que compte le résultat et son unité.
:::

Pour préparer quatre kits, on met dans chacun 5 feuilles blanches et 2 feuilles colorées. On peut d’abord chercher les feuilles d’un kit, puis répéter ce kit : 5 + 2 = 7 feuilles ; 4 × 7 = 28 feuilles.

[IMAGE_3]

::: retenir Plusieurs organisations possibles
On pourrait aussi chercher toutes les feuilles blanches et toutes les feuilles colorées, puis réunir les deux collections. Expliquer le sens de chaque étape permet de vérifier que l’on n’a rien oublié.
:::

## III. Chercher un prix avant la monnaie

Mila achète trois cahiers à 4 € chacun et un crayon à 2 €. Elle donne 20 €. Combien lui rend-on ?

::: exemple Trois résultats à nommer
Cahiers : 3 × 4 = 12 €.

Tous les achats : 12 + 2 = 14 €.

Monnaie : 20 − 14 = 6 €. On peut compter de 14 à 20 pour vérifier : 14 + 6 = 20.
:::

[IMAGE_4]

::: attention Ne pas s’arrêter au prix des cahiers
12 € ne paient que les cahiers. Il faut encore compter le crayon avant de chercher la monnaie.
:::

## IV. Préparer un partage

On possède 45 jetons. On en garde 9 pour un jeu. On partage tous les autres également entre 6 enfants. Combien reçoit chacun ?

::: methode Retirer, puis partager
Jetons à partager : 45 − 9 = 36. Part de chaque enfant : 36 ÷ 6 = 6, car 6 × 6 = 36. Chaque enfant reçoit 6 jetons.
:::

[IMAGE_5]

::: resultat Vérifier toute l’histoire
Les six parts redonnent 36 jetons ; avec les 9 gardés, on retrouve le départ : 36 + 9 = 45.
:::

## V. Contrôler sa réponse

::: retenir
Comprendre → dessiner ou organiser → calculer et nommer → répondre et vérifier. Répéter une quantité égale peut demander une multiplication ; chercher une part égale peut demander une division. Les mots de l’énoncé ne suffisent pas : c’est le sens de l’histoire qui guide le choix.
:::

::: conseil Garder une trace
Écrire les calculs séparément plutôt qu’une longue chaîne. Pour vérifier, refaire les groupes, utiliser une opération inverse ou reconstituer la quantité de départ. Sans calculatrice, on peut s’aider des tables, d’un dessin ou de petits calculs mentaux.
:::
''')
write('fiche_288.txt','''Titre: Combiner les opérations

<!-- optitab:1 -->
::: methode Organiser
Que cherche-t-on à la fin ? Quelle quantité faut-il connaître avant ? Prévoir les étapes, puis écrire chaque résultat avec son nom et son unité.
:::

[IMAGE_1]

::: exemple Des groupes différents
Deux boîtes de 7 craies donnent 14 craies ; trois boîtes de 5 donnent 15 craies. Total : 14 + 15 = 29 craies. Les deux sortes de boîtes se calculent séparément.
:::

::: attention
Un résultat intermédiaire n’est pas forcément la réponse finale. Ne pas mélanger un nombre de boîtes et un nombre d’objets ; ne pas oublier un achat avant de chercher la monnaie.
:::

::: retenir Vérifier
Relire la question. Reconstituer un total, refaire les groupes ou utiliser une opération inverse. La phrase finale indique ce que compte la réponse.
:::
''')
EX=[]
def ex(i,title,statement,questions,steps,error,difficulty='medium'):
 t=f'=== {title}\nId: {i}\nDifficulté: {difficulty}\n\nÉnoncé:\n<!-- optitab:1 -->\n{statement}\n\n[IMAGE_1]\n\n'
 t+='\n'.join(f'{j}. {q}' for j,q in enumerate(questions,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(heading,method,reason,result,short) in enumerate(steps,1):
  t+=f'\n## Question {j} : {heading}\n\n::: methode\n{method}\n:::\n\n::: etape Raisonnement\n{reason}\n:::\n\n::: resultat\n{result}\n:::\n'
 t+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
 t+='\n'.join(f'{j}. {s[4]}' for j,s in enumerate(steps,1))+'\n\n===\n'
 EX.append(t)

ex(4752,'Découverte - Réunir deux sortes de tables',
'Une salle possède 5 tables de 6 places et 4 tables de 4 places. Toutes les places peuvent être utilisées. Combien de personnes peut-elle accueillir ?',
['Pourquoi faut-il distinguer les deux sortes de tables ? Prévoir les calculs sans les effectuer.', 'Calculer le nombre de places de chaque sorte de tables.', 'Calculer la capacité totale, puis vérifier que les deux groupes sont bien comptés.'],[
('Lire les groupes égaux','Une multiplication ne réunit directement que des groupes de même taille.', 'Les 5 grandes tables ont chacune 6 places. Les 4 autres ont chacune 4 places. On cherchera les places de chaque sorte avant de les réunir.', 'Deux produits, puis une addition.', 'Calculer séparément les deux sortes de tables, puis réunir les places.'),
('Calculer les deux collections','Utiliser les tables de multiplication.', '5 × 6 = 30 places pour les grandes tables. 4 × 4 = 16 places pour les autres.', '30 places et 16 places.', '5 × 6 = 30 ; 4 × 4 = 16 places.'),
('Réunir toutes les places','Ajouter les deux nombres de places.', '30 + 16 : 30 + 10 = 40 ; 40 + 6 = 46. Vérification : 46 − 30 = 16. Le reste correspond bien aux places des 4 petites tables.\n\n[IMAGE_2]', 'La salle peut accueillir 46 personnes.', '30 + 16 = 46 places.')
], '9 tables ne signifient pas 9 groupes de 6 places : les tables n’ont pas toutes la même capacité.', 'easy')

ex(4753,'Entraînement - Trouver le prix avant la monnaie',
'Une classe achète 6 albums à 8 € chacun. Elle donne 50 € à la libraire. Quelle monnaie reçoit-elle ?',
['Quelle somme faut-il connaître avant de calculer la monnaie ? Prévoir les deux opérations.', 'Calculer cette somme et dire ce qu’elle représente.', 'Calculer la monnaie et vérifier le paiement.'],[
('Préparer les achats','Chercher d’abord le prix de tous les albums.', '8 € est le prix d’un seul album. Il faut le répéter 6 fois, puis retirer le prix obtenu des 50 € donnés.', 'Multiplier pour les albums, puis soustraire pour la monnaie.', 'Prix des albums, puis monnaie.'),
('Calculer le prix total','Six prix identiques se calculent avec un produit.', '6 × 8 = 48. Les albums coûtent ensemble 48 €.', 'Prix des achats : 48 €.', '6 × 8 = 48 €.'),
('Retrouver ce qui est rendu','Chercher le complément du prix jusqu’au paiement.', 'De 48 à 50, il manque 2 : 50 − 48 = 2. Vérification : 48 + 2 = 50.\n\n[IMAGE_2]', 'La classe reçoit 2 € de monnaie.', '50 − 48 = 2 €.')
], '50 − 8 ne paierait qu’un album au lieu des six.')

ex(4754,'Entraînement - Regrouper avant de partager',
'On ouvre 3 boîtes de 12 feutres. On répartit tous les feutres également entre 4 groupes d’élèves. Combien de feutres chaque groupe reçoit-il ?',
['Pourquoi ne peut-on pas partager seulement les 12 feutres d’une boîte ? Prévoir les deux étapes.', 'Calculer le nombre de feutres disponibles.', 'Trouver la part de chaque groupe et vérifier que tous les feutres sont distribués.'],[
('Définir le tout à partager','Il faut ouvrir et réunir les trois boîtes.', 'Les 12 feutres ne représentent qu’une boîte. On calcule d’abord les feutres des 3 boîtes, puis on partage cette quantité entre 4 groupes.', 'Tout réunir, puis partager en quatre parts égales.', 'Multiplier pour le total, puis diviser par 4.'),
('Compter tous les feutres','Décomposer 12 en 10 et 2.', '3 × 10 = 30 ; 3 × 2 = 6 ; 30 + 6 = 36. Donc 3 × 12 = 36.', 'On dispose de 36 feutres.', '3 × 12 = 36 feutres.'),
('Chercher une part égale','Utiliser la table de 4 à l’envers.', '4 × 9 = 36, donc 36 ÷ 4 = 9. Quatre parts de 9 redonnent tous les feutres.\n\n[IMAGE_2]', 'Chaque groupe reçoit 9 feutres.', '36 ÷ 4 = 9 feutres par groupe.')
], 'Partager une seule boîte oublierait les feutres des deux autres boîtes.')

ex(4755,'Entraînement - Ajouter les cartes hors des paquets',
'On prépare 7 paquets de 25 cartes. Il reste aussi 18 cartes hors des paquets. Combien y a-t-il de cartes en tout ?',
['Quelles cartes la multiplication compte-t-elle ? Prévoir ce qu’il faudra faire ensuite.', 'Calculer les cartes contenues dans les paquets.', 'Calculer la collection complète et vérifier qu’aucune carte n’est oubliée.'],[
('Distinguer les paquets et les cartes isolées','Les 18 cartes sont ajoutées une seule fois.', 'Chaque paquet contient 25 cartes. Le produit de 7 par 25 compte les paquets seulement. On ajoutera ensuite les 18 cartes hors des paquets.', 'Multiplier, puis ajouter les 18 cartes.', '7 groupes de 25, puis 18 cartes isolées.'),
('Compter les cartes des paquets','Décomposer 25 en 20 et 5.', '7 × 20 = 140 ; 7 × 5 = 35 ; 140 + 35 = 175. Donc 7 × 25 = 175.', 'Les paquets contiennent 175 cartes.', '7 × 25 = 175 cartes.'),
('Reconstituer toute la collection','Ajouter la partie hors des paquets.', '175 + 10 = 185 ; 185 + 8 = 193. Vérification : 193 − 18 = 175, ce qui redonne les cartes des paquets.\n\n[IMAGE_2]', 'Il y a 193 cartes en tout.', '175 + 18 = 193 cartes.')
], 'Ajouter 18 à chaque paquet compterait sept fois les cartes isolées.')

ex(4756,'Entraînement - Réunir puis répartir les pommes',
'Quatre sacs contiennent 9 pommes chacun. On ajoute 12 pommes à la collection. On répartit ensuite toutes les pommes également entre 6 paniers. Combien de pommes met-on dans chaque panier ?',
['Prévoir les trois étapes sans calculer. Pourquoi faut-il ajouter les 12 pommes avant le partage ?', 'Calculer les pommes des sacs, puis toutes les pommes à répartir.', 'Calculer la part d’un panier et vérifier la répartition.'],[
('Organiser trois actions','Le partage porte sur toute la collection.', 'On cherche les pommes des 4 sacs, on ajoute les 12 autres, puis on partage entre 6 paniers. Les 12 pommes ne restent pas à part.', 'Sacs → collection complète → un panier.', 'Multiplier, ajouter, puis partager.'),
('Préparer la collection à répartir','Garder les deux résultats nommés.', '4 × 9 = 36 pommes dans les sacs. 36 + 12 : 36 + 10 = 46 ; 46 + 2 = 48. On répartit donc 48 pommes.', '36 pommes dans les sacs ; 48 pommes à répartir.', '4 × 9 = 36 ; 36 + 12 = 48 pommes.'),
('Trouver le contenu d’un panier','Chercher le nombre répété six fois.', '6 × 8 = 48, donc 48 ÷ 6 = 8. Les six paniers redonnent 48 pommes. En retirant les 12 ajoutées, on retrouve 48 − 12 = 36 pommes des sacs.\n\n[IMAGE_2]', 'Chaque panier contient 8 pommes.', '48 ÷ 6 = 8 pommes par panier.')
], 'Partager seulement les pommes des sacs oublierait les 12 pommes ajoutées.')

ex(4757,'Entraînement - Construire un kit avant de le répéter',
'On prépare 5 kits identiques. Dans chacun, on met 6 crayons et 3 gommes. Combien d’objets faut-il en tout ?',
['Quelles quantités peut-on réunir dans un seul kit avant de répéter ce kit ?', 'Calculer le nombre d’objets d’un kit, puis celui des cinq kits.', 'Vérifier par une autre organisation : compter séparément tous les crayons et toutes les gommes.'],[
('Choisir une première étape utile','Construire un kit complet.', 'Un kit contient des crayons et des gommes. Les deux sont des objets : on peut donc additionner leurs nombres pour connaître les objets d’un kit.', 'Chercher les objets d’un kit, puis répéter cinq fois.', 'Réunir les 6 crayons et les 3 gommes d’un kit.'),
('Calculer un kit et tous les kits','Additionner avant de multiplier.', '6 + 3 = 9 objets dans un kit. 5 × 9 = 45 objets pour cinq kits.\n\n[IMAGE_2]', 'Il faut 45 objets.', '6 + 3 = 9 ; 5 × 9 = 45 objets.'),
('Contrôler avec deux collections','Compter chaque sorte d’objets séparément.', '5 × 6 = 30 crayons. 5 × 3 = 15 gommes. 30 + 15 = 45 objets : les deux méthodes donnent le même total.', 'La vérification redonne 45 objets.', '30 crayons et 15 gommes donnent 45 objets.')
], '5 × 6 + 3 compterait les gommes d’un seul kit.')

ex(4758,'Problème - Payer les carnets et le stylo',
'Lina achète 4 carnets à 6 € chacun et un stylo à 3 €. Elle donne 30 €. Quelle monnaie reçoit-elle ?',
['Prévoir les trois étapes et expliquer pourquoi le prix du stylo intervient une seule fois.', 'Calculer le prix des carnets, puis le prix de tous les achats.', 'Calculer la monnaie et vérifier le paiement.'],[
('Construire le plan des achats','Distinguer le prix répété et l’achat unique.', 'Il y a 4 carnets au même prix, mais un seul stylo. On calcule les carnets, on ajoute 3 €, puis on retire le prix total des 30 € donnés.', 'Carnets → tous les achats → monnaie.', 'Multiplier pour les carnets, ajouter le stylo, puis soustraire.'),
('Calculer la dépense complète','Nommer le prix de chaque étape.', '4 × 6 = 24 € pour les carnets. Avec le stylo : 24 + 3 = 27 €.', 'Les achats coûtent 27 €.', 'Carnets : 24 € ; achats : 27 €.'),
('Trouver ce qui reste du paiement','Chercher le complément de 27 à 30.', '30 − 27 = 3, car 27 + 3 = 30. Le prix de tous les achats et la monnaie redonnent le paiement.\n\n[IMAGE_2]', 'Lina reçoit 3 € de monnaie.', '30 − 27 = 3 € de monnaie.')
], 'Multiplier aussi le prix du stylo par 4 ferait payer quatre stylos.')

ex(4759,'Problème - Ajouter dans chaque pochette',
'On répartit 72 images également dans 8 pochettes. Puis on ajoute 3 nouvelles images dans chacune des pochettes. Combien une pochette contient-elle alors d’images ?',
['Cherche-t-on les images de toutes les pochettes ou d’une seule ? Prévoir les deux étapes.', 'Calculer le contenu d’une pochette avant l’ajout.', 'Calculer son nouveau contenu et vérifier le premier partage.'],[
('Identifier l’unité cherchée','La réponse concerne une seule pochette.', 'On trouve d’abord une part égale des 72 images. Puis on ajoute 3 à cette part, car chaque pochette reçoit 3 nouvelles images.', 'Partager par 8, puis ajouter 3 à une part.', 'Chercher une pochette avant et après l’ajout.'),
('Retrouver la première part','Utiliser la table de 8.', '8 × 9 = 72. Donc 72 ÷ 8 = 9 images dans chaque pochette avant l’ajout.', 'Une pochette contient d’abord 9 images.', '72 ÷ 8 = 9 images.'),
('Ajouter à la bonne quantité','Ajouter les nouvelles images à une seule part.', '9 + 3 = 12 images dans une pochette après l’ajout. Vérification du départ : 12 − 3 = 9, puis 8 × 9 = 72 images.\n\n[IMAGE_2]', 'Une pochette contient maintenant 12 images.', '9 + 3 = 12 images par pochette.')
], '72 + 3 compterait un ajout unique au total ; l’histoire dit trois images dans chaque pochette.')

ex(4760,'Synthèse - Distribuer seulement les crayons utilisables',
'Une boîte contient 24 crayons rouges et 18 crayons bleus. Parmi tous ces crayons, 6 sont abîmés et ne sont pas distribués. On partage les autres également entre 4 enfants. Combien chaque enfant reçoit-il de crayons ? Sami propose de partager tout de suite les 24 crayons rouges.',
['Expliquer ce que la proposition de Sami oublie. Prévoir les trois étapes utiles.', 'Calculer tous les crayons, puis les crayons utilisables.', 'Calculer la part de chaque enfant et vérifier toute l’histoire.'],[
('Reprendre le plan de résolution','Tous les crayons utilisables doivent être distribués.', 'Sami oublie les crayons bleus et le retrait des crayons abîmés. Il faut réunir les deux couleurs, retirer les 6 crayons abîmés, puis partager les autres entre 4 enfants.', 'Réunir → retirer les abîmés → partager.', 'Additionner les couleurs, retirer 6, puis partager par 4.'),
('Préparer le bon tout','Les crayons abîmés sont retirés du total des deux couleurs.', '24 + 18 : 24 + 10 = 34 ; 34 + 8 = 42 crayons. Puis 42 − 6 = 36 crayons utilisables.', '42 crayons en tout ; 36 à distribuer.', '24 + 18 = 42 ; 42 − 6 = 36 crayons.'),
('Distribuer et contrôler','Reconstituer le départ avec les parts et les crayons écartés.', '4 × 9 = 36, donc 36 ÷ 4 = 9 crayons par enfant. Les quatre parts redonnent 36 crayons ; 36 + 6 = 42 redonne tous les crayons, rouges et bleus.\n\n[IMAGE_2]', 'Chaque enfant reçoit 9 crayons.', '36 ÷ 4 = 9 ; contrôle : 36 + 6 = 42 crayons.')
], 'On ignore la couleur des crayons abîmés ; il faut les retirer une seule fois du total, sans inventer une répartition par couleur.', 'hard')

write('exercices.txt','\n'.join(EX))
write('exercices_retires.txt','')
print('349 : un cours, une fiche, neuf exercices, 27 questions.')
