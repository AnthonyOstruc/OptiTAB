"""Rédaction initiale seulement ; les fichiers finaux relus prennent ensuite le relais."""
from pathlib import Path
import re
D=Path(__file__).resolve().parent
def write(n,t):
 t=re.sub(r'(?<=\d) (?=\d{3}(?!\d))','\u00a0',t)
 (D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_347.txt',r'''Titre: Diviser, partager et grouper

<!-- optitab:1 -->
::: objectifs
- Distinguer le partage en parts égales et la formation de groupes de même taille.
- Utiliser le signe ÷ et les tables de multiplication pour une division exacte.
- Trouver et interpréter ce qui reste.
- Vérifier que les groupes et le reste redonnent toute la quantité.
:::

## I. Chercher combien chacun reçoit

Quatre enfants se partagent équitablement 24 jetons. On connaît le total et le nombre d’enfants ; on cherche la quantité pour chacun. On peut distribuer un jeton à chaque enfant, puis recommencer jusqu’à épuiser les jetons.

[IMAGE_1]

::: exemple Quatre parts égales
Chaque enfant reçoit six jetons. On vérifie : 4 × 6 = 24. On écrit 24 ÷ 4 = 6, qui se lit « vingt-quatre divisé par quatre égale six ». La réponse est **six jetons par enfant**.
:::

## II. Chercher combien de groupes on peut former

Avec les mêmes 24 jetons, on forme cette fois des groupes de six jetons. On connaît le total et la taille d’un groupe ; on cherche le nombre de groupes. On peut entourer six jetons, puis six autres, et continuer.

[IMAGE_2]

::: exemple Des groupes de six
On forme quatre groupes. On vérifie : 4 × 6 = 24. On écrit 24 ÷ 6 = 4. Ici, la réponse est **quatre groupes**, pas quatre jetons dans chaque groupe.
:::

::: retenir Deux questions différentes
Dans un partage, le nombre de parts est donné : on cherche ce qu’il y a dans une part. Dans un groupement, la taille d’un groupe est donnée : on cherche combien de groupes on peut former. Toujours dire ce que compte la réponse.
:::

## III. Utiliser une multiplication connue

::: propriete Passer du produit aux divisions
Comme 4 × 6 = 24, on peut écrire 24 ÷ 4 = 6 et 24 ÷ 6 = 4. La multiplication permet de vérifier les deux divisions exactes. Dans une division exacte, toute la quantité est répartie : il ne reste rien.
:::

::: methode Chercher le facteur manquant
Pour calculer 56 ÷ 7, chercher : « sept fois combien fait cinquante-six ? » Comme 7 × 8 = 56, on obtient 56 ÷ 7 = 8. On peut s’aider des tables, d’un dessin ou d’une décomposition simple.
:::

::: exemple Les cas simples
Une seule part reçoit tout : 24 ÷ 1 = 24. Si six enfants se partagent zéro jeton, chacun en reçoit zéro : 0 ÷ 6 = 0, car 6 × 0 = 0.
:::

[IMAGE_3]

## IV. Quand il reste des objets

On a 38 jetons et on forme des groupes de six. Six groupes utilisent 36 jetons ; il reste deux jetons.

[IMAGE_4]

::: methode Vérifier les groupes complets et le reste
1. 6 × 6 = 36 jetons dans les groupes complets.
2. 38 − 36 = 2 jetons restants.
3. 36 + 2 = 38 : tous les jetons sont comptés. Les deux restants ne suffisent pas pour faire un nouveau groupe de six.
:::

::: attention Ne pas écrire une fausse division exacte
Six groupes de six ne donnent que 36, et non 38. Il ne s’agit donc pas d’une division exacte. On répond « six groupes complets et deux jetons restants », puis on vérifie 6 × 6 + 2 = 38.
:::

Dans un groupement terminé, le reste est plus petit que la taille d’un groupe. Pour un partage équitable d’objets entiers entre des enfants, le reste est plus petit que le nombre d’enfants : sinon on pourrait encore donner un objet à chacun.

## V. Revenir à la question du problème

::: conseil Le même reste ne conduit pas toujours à la même réponse
Pour ranger tous les objets dans des boîtes, les objets restants ont encore besoin d’une boîte. Pour fabriquer seulement des objets complets, les éléments restants ne suffisent pas à en fabriquer un de plus. Dire ce que deviennent ces objets, au lieu de répondre seulement par un nombre.
:::

::: rappel Avec de l’argent
On peut partager une somme en pensant en centimes. Un euro vaut 100 centimes. Les pièces permettent de représenter les parts, puis de vérifier qu’elles réunissent la somme de départ.
:::

::: retenir
Lire ce qui est connu et ce qui est cherché. Représenter les objets si cela aide. Chercher une multiplication utile, répartir ou grouper, puis vérifier toute la quantité et donner une réponse avec son unité.
:::
''')
write('fiche_285.txt',r'''Titre: Diviser, partager et grouper

<!-- optitab:1 -->
::: retenir Les deux sens
Partager : le nombre de parts est connu, on cherche la quantité dans chacune. Grouper : la taille d’un groupe est connue, on cherche le nombre de groupes.
:::

[IMAGE_1]

::: exemple Une multiplication pour deux divisions
4 × 6 = 24 permet de calculer 24 ÷ 4 = 6 et 24 ÷ 6 = 4. La réponse compte des objets par part ou un nombre de groupes, selon la question.
:::

::: methode S’il reste des objets
Vérifier que les groupes complets et les objets restants redonnent le total. Dans un groupement terminé, le reste ne suffit pas pour former un autre groupe complet. Pour partager entre des enfants, il ne suffit pas non plus pour donner encore un objet à chacun.
:::

::: attention Répondre à la situation
Une boîte supplémentaire peut être nécessaire pour ranger les objets restants. Des objets incomplets ne comptent pas comme des fabrications terminées. Une division avec un reste n’est pas une égalité de division exacte.
:::
''')
EX=[]
def exercise(oid,title,statement,questions,answers,error,level='medium'):
 assert len(questions)==len(answers)==3
 t=f'=== {title}\nId: {oid}\nDifficulté: {level}\n\nÉnoncé:\n<!-- optitab:1 -->\n{statement}\n\n'
 t+='\n'.join(f'{i}. {q}' for i,q in enumerate(questions,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for i,(h,m,r,v,short) in enumerate(answers,1):t+=f'\n## Question {i} : {h}\n\n::: methode\n{m}\n:::\n\n::: etape Raisonnement\n{r}\n:::\n\n::: resultat\n{v}\n:::\n'
 t+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{i}. {a[4]}' for i,a in enumerate(answers,1))+'\n\n===\n';EX.append(t)
exercise(4725,'Découverte - Relier un produit à deux divisions',
'''On sait que 8 × 6 = 48. Le dessin représente les 48 cartes, avant leur rangement ou leur distribution.

[IMAGE_1]''',
['Écrire les deux divisions exactes que cette multiplication permet de trouver.', 'On partage les 48 cartes entre six enfants. Combien chaque enfant reçoit-il ? Préciser ce que compte la réponse.', 'On range les 48 cartes par paquets de six. Combien de paquets forme-t-on ? Expliquer ce qui a changé dans la question.'],[
('Chercher les facteurs dans le produit','Une multiplication connue permet de retrouver chacun de ses deux facteurs.', 'Le total est 48. Si on le divise par 6, on retrouve 8 ; si on le divise par 8, on retrouve 6. Les vérifications sont 6 × 8 = 48 et 8 × 6 = 48.', '48 ÷ 6 = 8 ; 48 ÷ 8 = 6.', '48 ÷ 6 = 8 et 48 ÷ 8 = 6.'),
('Chercher la taille d’une part','Le nombre d’enfants est donné : six parts égales.', 'Comme 6 × 8 = 48, chacun des six enfants reçoit huit cartes. Toute la collection est distribuée.\n\n[IMAGE_2]', 'Chaque enfant reçoit 8 cartes.', '48 ÷ 6 = 8 cartes par enfant.'),
('Chercher le nombre de paquets','Cette fois, six est le nombre de cartes dans un paquet.', 'Huit paquets de six cartes utilisent 8 × 6 = 48 cartes. Le résultat huit compte maintenant des paquets, alors qu’il comptait des cartes par enfant dans le partage.\n\n[IMAGE_3]', 'On forme 8 paquets de 6 cartes.', '48 ÷ 6 = 8 paquets, avec six cartes par paquet.')
], 'Le calcul peut être le même, mais l’unité de la réponse dépend de ce que l’on cherche.', 'easy')
exercise(4726,'Entraînement - Retrouver les facteurs grâce aux tables',
'''Calculer 35 ÷ 5 ; 63 ÷ 7 ; 72 ÷ 9. Les 35 points du dessin peuvent aider pour le premier calcul.

[IMAGE_1]''',
['Trouver les facteurs manquants : 5 × … = 35 ; 7 × … = 63 ; 9 × … = 72.', 'Donner les trois divisions et vérifier chacune par une multiplication.', 'Calculer 0 ÷ 5 et 35 ÷ 1. Expliquer les deux situations de partage.'],[
('Se rappeler trois faits de table','Chercher combien de fois le petit nombre donne le total.', '5 × 7 = 35 ; 7 × 9 = 63 ; 9 × 8 = 72.', 'Facteurs manquants : 7 ; 9 ; 8.', '7 ; 9 ; 8.'),
('Lire les divisions exactes','Le facteur manquant est le résultat de la division.', '35 ÷ 5 = 7, car 5 × 7 = 35.\n\n63 ÷ 7 = 9, car 7 × 9 = 63.\n\n72 ÷ 9 = 8, car 9 × 8 = 72.\n\n[IMAGE_2]', 'Résultats : 7 ; 9 ; 8.', '35 ÷ 5 = 7 ; 63 ÷ 7 = 9 ; 72 ÷ 9 = 8.'),
('Comprendre zéro objet ou une seule part','Garder le sens du partage.', 'Si cinq enfants se partagent zéro objet, chacun reçoit zéro : 0 ÷ 5 = 0. Si un seul enfant reçoit les 35 objets, il les reçoit tous : 35 ÷ 1 = 35.', '0 ÷ 5 = 0 ; 35 ÷ 1 = 35.', '0 et 35.')
], 'Diviser ne veut pas dire toujours soustraire une fois : on cherche une répartition complète.')
exercise(4727,'Entraînement - Partager sans favoriser une part',
'''Quatre enfants se partagent équitablement 60 images. On peut représenter les images par les points ; les quatre cadres vides attendent les parts.

[IMAGE_1]''',
['Connaît-on le nombre de parts ou la quantité d’une part ? Dire ce que l’on cherche.', 'Calculer le nombre d’images par enfant, en partageant 40 images puis 20 images.', 'Un élève propose les parts 12, 16, 16 et 16. Le total est-il correct ? Le partage est-il équitable ?'],[
('Identifier l’inconnue','Chaque enfant doit recevoir la même quantité.', 'On connaît le nombre de parts : quatre enfants, donc quatre parts. On cherche combien d’images contient chaque part.', 'On cherche le nombre d’images par enfant.', 'Quatre parts connues ; quantité de chaque part à chercher.'),
('Partager en deux distributions','60 = 40 + 20 ; distribuer chacune des deux collections équitablement.', '40 images donnent dix images à chacun, car 4 × 10 = 40. Les 20 autres donnent cinq images à chacun, car 4 × 5 = 20. Chacun reçoit donc 10 + 5 = 15 images.\n\n[IMAGE_2]', '60 ÷ 4 = 15 images par enfant.', '10 + 5 = 15 images chacun ; 4 × 15 = 60.'),
('Contrôler le total et l’égalité des parts','Deux conditions différentes sont à vérifier.', '12 + 16 + 16 + 16 = 60 : le total est correct. Mais 12 et 16 sont différents ; un enfant reçoit moins que les autres. Le partage n’est donc pas équitable.', 'Total correct, mais parts inégales : proposition refusée.', '60 images au total, mais le partage n’est pas équitable.')
], 'Utiliser toutes les images ne suffit pas : les quatre parts doivent aussi être égales.')
exercise(4728,'Entraînement - Chercher un nombre de boîtes',
'''On range 42 crayons dans des boîtes contenant chacune exactement six crayons. Le dessin montre les 42 crayons avant le rangement.

[IMAGE_1]''',
['Cherche-t-on le nombre de boîtes ou le nombre de crayons par boîte ? Quelle quantité est déjà donnée ?', 'Calculer le nombre de boîtes et vérifier s’il reste des crayons.', 'On utilise maintenant des boîtes de sept crayons pour la même collection. Combien de boîtes faut-il ?'],[
('Distinguer la taille du groupe et le nombre de groupes','Six est la contenance connue d’une boîte.', 'Le nombre de crayons par boîte est donné : six. On cherche combien de groupes de six peuvent être formés avec 42 crayons.', 'On cherche le nombre de boîtes.', 'Nombre de boîtes inconnu ; six crayons dans chacune.'),
('Utiliser la table de six','Chercher un produit égal à 42.', '7 × 6 = 42. On remplit sept boîtes ; 42 − 42 = 0, aucun crayon ne reste.\n\n[IMAGE_2]', '42 ÷ 6 = 7 boîtes, sans reste.', 'Sept boîtes complètes, aucun crayon restant.'),
('Changer la taille des groupes','Le total reste 42, mais chaque boîte contient sept crayons.', '6 × 7 = 42, donc 42 ÷ 7 = 6. On utilise six boîtes au lieu de sept ; chaque boîte contient davantage de crayons.', 'Il faut 6 boîtes de 7 crayons.', '42 ÷ 7 = 6 boîtes.')
], 'Le nombre 6 de l’énoncé compte les crayons par boîte, pas le nombre de boîtes.')
exercise(4729,'Entraînement - Distribuer des objets entiers avec un reste',
'''Quatre enfants se partagent 29 jetons. Chacun doit recevoir autant de jetons entiers que les autres ; les jetons non distribués sont gardés à côté.

[IMAGE_1]''',
['Trouver combien de jetons reçoit chaque enfant et combien restent.', 'Expliquer pourquoi on ne peut pas encore donner un jeton à chaque enfant.', 'On ajoute trois jetons à la collection. Combien chaque enfant peut-il recevoir maintenant, sans reste ?'],[
('Distribuer jusqu’au dernier tour complet','Chercher le plus grand produit de quatre qui ne dépasse pas 29.', '4 × 7 = 28 et 4 × 8 = 32. On peut donner sept jetons à chacun, mais pas huit. Il reste 29 − 28 = 1 jeton.\n\n[IMAGE_2]', '7 jetons chacun et 1 jeton restant.', '4 × 7 + 1 = 29 : sept chacun, un reste.'),
('Comparer le reste au nombre d’enfants','Un nouveau tour de distribution demande quatre jetons.', 'Il reste un seul jeton. Pour en donner encore un à chacun des quatre enfants, il en faudrait quatre. Le reste est plus petit que quatre.', 'Le reste ne permet pas un nouveau tour complet.', '1 est plus petit que 4 : pas un jeton supplémentaire pour chacun.'),
('Compléter le tour de distribution','Le jeton restant et les trois nouveaux font quatre jetons.', '29 + 3 = 32. Le reste d’un jeton et les trois nouveaux permettent de donner un jeton de plus à chacun. Chaque enfant passe de sept à huit jetons.\n\n[IMAGE_3]', '32 ÷ 4 = 8 jetons chacun, sans reste.', 'Huit jetons chacun ; 4 × 8 = 32.')
], 'Un jeton restant n’est pas un jeton pour chacun : il appartient à la collection entière.')
exercise(4730,'Entraînement - Prévoir une page pour les photos restantes',
'''On veut ranger 35 photos dans un album. Chaque page possède huit emplacements. Le dessin montre les 35 photos ; les pages restent à organiser.

[IMAGE_1]''',
['Combien de pages peut-on remplir complètement ? Combien de photos restent ensuite ?', 'Combien de pages faut-il en tout pour ranger toutes les photos ?', 'Combien d’emplacements resteront vides sur la dernière page ?'],[
('Remplir les pages complètes','Chercher combien de groupes de huit tiennent dans 35.', '4 × 8 = 32 et 5 × 8 = 40. On remplit quatre pages, puis il reste 35 − 32 = 3 photos.', '4 pages pleines et 3 photos restantes.', 'Quatre pages pleines ; trois photos restent.'),
('Ranger aussi les photos restantes','Une page supplémentaire peut rester incomplète.', 'Les trois dernières photos ont besoin d’une cinquième page. Il faut donc 4 + 1 = 5 pages.\n\n[IMAGE_2]', 'Il faut 5 pages en tout.', 'Cinq pages : quatre pleines et une incomplète.'),
('Compter les places encore libres','La dernière page a huit emplacements, dont trois utilisés.', '8 − 3 = 5 emplacements restent vides. Les photos sont pourtant toutes rangées.', '5 emplacements vides sur la dernière page.', '8 − 3 = 5 places vides.')
], 'Quatre pages ne suffisent pas : les photos restantes doivent aussi être rangées.')
exercise(4731,'Problème - Fabriquer seulement des bracelets complets',
'''On dispose de 53 perles. Chaque bracelet complet demande six perles. Le dessin représente la collection de départ.

[IMAGE_1]''',
['Combien de bracelets complets peut-on fabriquer ? Combien de perles restent ?', 'Pourquoi ne peut-on pas fabriquer un bracelet complet de plus ?', 'On reçoit une perle supplémentaire. Combien de bracelets complets peut-on alors fabriquer en tout ?'],[
('Former des groupes de six','Chercher le nombre de groupes complets possibles.', '8 × 6 = 48 ; 53 − 48 = 5 perles restent.\n\n[IMAGE_2]', '8 bracelets complets et 5 perles restantes.', 'Huit bracelets ; 8 × 6 + 5 = 53.'),
('Vérifier le manque pour le suivant','Un bracelet complet demande six perles.', 'Il reste cinq perles, donc une de moins que six. Neuf bracelets demanderaient 9 × 6 = 54 perles ; on n’en a que 53.', 'Il manque 1 perle pour un neuvième bracelet.', 'Cinq perles ne suffisent pas ; il en manque une.'),
('Compléter le dernier groupe','La perle reçue complète les cinq restantes.', '53 + 1 = 54 et 9 × 6 = 54. On peut maintenant fabriquer neuf bracelets complets, sans reste.', '9 bracelets complets, sans perle restante.', 'Neuf bracelets en tout, car 54 = 9 × 6.')
], 'Les cinq perles restantes ne forment pas déjà un bracelet complet : la réponse dépend de la fabrication demandée.')
exercise(4732,'Problème - Répartir une somme avec les centimes',
'''Trois enfants se partagent équitablement 9,60 €. On peut échanger les pièces si nécessaire. Rappel : 1 € = 100 centimes. Le dessin représente la somme à distribuer.

[IMAGE_1]''',
['Exprimer la somme totale en centimes.', 'Partager cette somme entre les trois enfants en séparant les centaines de centimes et les autres centimes.', 'Exprimer la part de chacun en euros et centimes, puis vérifier le total.'],[
('Utiliser une seule unité de compte','Neuf euros et soixante centimes forment la somme de départ.', '9 € représentent 900 centimes. Avec les 60 centimes : 900 + 60 = 960 centimes.', '9,60 € représentent 960 centimes.', '960 centimes.'),
('Partager les deux parties','900 et 60 peuvent être répartis séparément.', '900 centimes partagés entre trois donnent 300 centimes chacun, car 3 × 300 = 900. Les 60 centimes donnent 20 centimes chacun, car 3 × 20 = 60. Au total, chacun reçoit 300 + 20 = 320 centimes.', '960 ÷ 3 = 320 centimes chacun.', '320 centimes par enfant.'),
('Revenir à l’unité euro','Cent centimes valent un euro.', '320 centimes représentent trois euros et vingt centimes, soit 3,20 €. Vérification en centimes : 3 × 320 = 960.\n\n[IMAGE_2]', 'Chaque enfant reçoit 3,20 €.', '3 € et 20 centimes chacun ; trois parts redonnent 960 centimes.')
], 'Partager 9,60 € ne consiste pas à partager seulement les euros : les soixante centimes font aussi partie de la somme.')
exercise(4733,'Synthèse - Vérifier qu’un groupement est terminé',
'''Avec 37 objets, Lina propose six groupes de cinq objets et sept objets restants. Son dessin est reproduit : on doit vérifier si elle a terminé les groupes complets.

[IMAGE_1]''',
['Vérifier que Lina a bien compté les 37 objets, sans perte ni ajout.', 'Expliquer pourquoi son groupement peut encore être poursuivi.', 'Terminer les groupes et donner le nombre de groupes complets et le reste. Vérifier.'],[
('Contrôler la quantité totale','Additionner ce qui est groupé et ce qui reste à côté.', '6 × 5 = 30 objets dans les groupes ; 30 + 7 = 37. Lina a bien conservé les trente-sept objets.', 'La quantité totale est correcte : 37 objets.', '6 × 5 + 7 = 37.'),
('Comparer le reste à la taille d’un groupe','Cinq objets suffisent pour créer un groupe de plus.', 'Il reste sept objets, donc au moins cinq. On peut encore entourer cinq des objets restants. Le groupement de Lina n’est pas terminé.', 'On peut former un groupe supplémentaire.', 'Sept est plus grand que cinq : un autre groupe est possible.'),
('Achever puis vérifier','Prendre cinq objets dans les sept restants.', 'On ajoute un groupe aux six déjà formés : 6 + 1 = 7 groupes. Il reste 7 − 5 = 2 objets. Vérification : 7 × 5 + 2 = 37 et 2 est plus petit que 5.\n\n[IMAGE_2]', '7 groupes complets de 5 et 2 objets restants.', 'Sept groupes et deux objets restants.')
], 'Une bonne quantité totale ne prouve pas que tous les groupes possibles ont été formés : contrôler aussi le reste.', 'hard')
write('exercices.txt','\n'.join(EX));write('exercices_retires.txt','')
print('346 : cours, fiche et neuf exercices, 27 questions rédigées.')
