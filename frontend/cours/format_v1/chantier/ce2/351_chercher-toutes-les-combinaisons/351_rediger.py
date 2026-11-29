"""Rédaction initiale unique ; les fichiers finaux relus feront ensuite foi."""
from pathlib import Path
D=Path(__file__).resolve().parent
def write(name,text):(D/name).write_text(text.strip()+'\n',encoding='utf-8')
write('cours_352.txt','''Titre: Chercher toutes les combinaisons

<!-- optitab:1 -->
::: objectifs
- Former un choix complet avec un élément de chaque catégorie.
- Organiser les couples dans un tableau.
- Lire et compléter un arbre pour trois catégories.
- Compter sans oubli et sans doublon.
:::

## I. Qu’est-ce qu’un choix complet ?

On prépare un sandwich avec un pain rond ou long, et une garniture : fromage, œuf ou tomate. Chaque sandwich contient exactement un pain et une garniture. « Pain rond et fromage » est un choix complet ; « pain rond » seul ne suffit pas.

::: definition Une combinaison
Une combinaison réunit les choix demandés, un dans chaque catégorie. Deux combinaisons sont différentes si au moins un de leurs choix change.
:::

## II. Organiser deux catégories dans un tableau

On code les pains R et L ; les garnitures F, O et T. R-F signifie « pain rond, fromage ». Garder d’abord le pain rond et l’associer à chacune des garnitures ; recommencer ensuite avec le pain long.

[IMAGE_1]

::: methode Une case, un couple
Les lignes indiquent les pains ; les colonnes indiquent les garnitures. À leur croisement, écrire le couple correspondant. Chaque case donne un sandwich différent.
:::

[IMAGE_2]

::: exemple Compter après avoir organisé
Avec R : R-F, R-O, R-T. Avec L : L-F, L-O, L-T. Il y a 3 choix pour chacun des 2 pains : 2 × 3 = 6 sandwichs.
:::

::: attention Ne pas additionner les catégories
2 pains et 3 garnitures ne donnent pas 5 sandwichs. On ne compte pas les aliments séparément : on forme tous les couples pain-garniture.
:::

## III. Organiser trois catégories dans un arbre

Pour un costume, on choisit un chapeau : casquette C ou feutre F ; un haut : rouge R ou bleu B ; un pantalon : gris G ou noir N. Chaque costume contient un choix de chaque catégorie.

[IMAGE_3]

::: methode Un chemin, un choix complet
Partir du départ. Choisir un chapeau, puis un haut, puis un pantalon. À chaque nouveau choix, dessiner toutes les possibilités de la catégorie suivante. Écrire le code du costume au bout du chemin.
:::

[IMAGE_4]

::: exemple Lire et compter les chemins
C-R-G décrit la casquette, le haut rouge et le pantalon gris. Pour un chapeau, les deux hauts permettent chacun deux pantalons : 2 × 2 = 4 costumes. Avec les deux chapeaux : 2 × 4 = 8 costumes.
:::

::: attention Garder le même ordre
Un code sans pantalon décrit un costume incomplet. Un code avec deux pantalons ne respecte pas la règle. Dans chaque code, garder l’ordre chapeau, haut, pantalon.
:::

## IV. Vérifier que la recherche est complète

::: retenir
Fixer un premier choix. Parcourir tous les choix suivants dans le même ordre. Recommencer avec le premier choix suivant. Vérifier chaque case du tableau ou chaque chemin de l’arbre : aucun choix complet ne manque et aucun ne figure deux fois.
:::

::: conseil Quand on ajoute une option
Ne pas recommencer au hasard. Chercher les nouveaux couples ou chemins que cette option permet, en gardant toutes les possibilités des autres catégories.
:::
''')
write('fiche_290.txt','''Titre: Chercher toutes les combinaisons

<!-- optitab:1 -->
::: retenir Un choix dans chaque catégorie
Un couple réunit deux choix. Avec trois catégories, un chemin complet de l’arbre contient trois choix. Toujours garder le même ordre dans les codes.
:::

[IMAGE_1]

::: methode Tableau ou arbre
Deux catégories : une ligne et une colonne se rencontrent dans une case. Trois catégories : suivre un chemin depuis le départ jusqu’au dernier choix. Fixer le premier choix et parcourir tous les suivants avant de changer le premier.
:::

::: exemple
Deux pains et trois garnitures donnent 2 × 3 = 6 sandwichs complets. On compte les couples, pas les aliments séparés.
:::

::: attention Vérifier
Un choix de chaque catégorie, pas d’oubli, pas de doublon. Un total correct ne suffit pas si la liste contient deux fois le même choix et en oublie un autre.
:::
''')
EX=[]
def ex(i,title,statement,questions,steps,error,difficulty='medium'):
 t=f'=== {title}\nId: {i}\nDifficulté: {difficulty}\n\nÉnoncé:\n<!-- optitab:1 -->\n{statement}\n\n[IMAGE_1]\n\n'
 t+='\n'.join(f'{j}. {q}' for j,q in enumerate(questions,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(heading,method,reason,result,short) in enumerate(steps,1):
  t+=f'\n## Question {j} : {heading}\n\n::: methode\n{method}\n:::\n\n::: etape Raisonnement\n{reason}\n:::\n\n::: resultat\n{result}\n:::\n'
 t+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
 t+='\n'.join(f'{j}. {s[4]}' for j,s in enumerate(steps,1))+'\n\n===\n';EX.append(t)

ex(4770,'Découverte - Associer une lettre et un nombre',
'On choisit une lettre parmi A, B et C, puis un nombre parmi 1 et 2. Le code commence toujours par la lettre : A1, par exemple.',
['Garder la lettre A et écrire tous les codes possibles avec cette lettre.', 'Compléter les codes pour B et C, puis donner la liste complète.', 'Compter les codes et expliquer pourquoi la liste est complète.'],[
('Fixer une lettre','Parcourir les deux nombres sans changer A.', 'On associe A au nombre 1, puis au nombre 2. On obtient A1 et A2.', 'Avec A : A1 et A2.', 'A1, A2.'),
('Parcourir les autres lignes','Recommencer le même parcours avec B, puis C.', 'Avec B : B1, B2. Avec C : C1, C2. Chaque ligne du tableau contient tous les nombres.\n\n[IMAGE_2]', 'Liste complète : A1, A2, B1, B2, C1, C2.', 'A1, A2, B1, B2, C1, C2.'),
('Contrôler les couples','Une case du tableau correspond à un seul code.', 'Il y a 2 codes pour chacune des 3 lettres : 3 × 2 = 6. On a parcouru chaque lettre et les deux nombres, sans écrire deux fois le même code.', 'Il y a 6 codes différents.', '3 × 2 = 6 codes.')
], 'Changer de lettre avant d’avoir utilisé tous les nombres peut faire oublier un couple.', 'easy')

ex(4771,'Entraînement - Ajouter un fruit au choix',
'Un dessert contient un yaourt et un fruit. Les yaourts sont vanille V, fraise F, chocolat C ou nature N. Les fruits sont pomme P ou banane B. On code d’abord le yaourt, puis le fruit.',
['Écrire les desserts possibles avec le yaourt vanille, puis expliquer comment compléter le tableau.', 'Trouver le nombre de desserts différents proposés au départ.', 'On ajoute le kiwi K aux fruits possibles. Quels nouveaux desserts apparaissent ? Combien y en a-t-il maintenant ?'],[
('Fixer le yaourt','Associer chaque fruit au même yaourt.', 'Avec la vanille : V-P et V-B. Pour chaque autre yaourt, on recommence avec P, puis B.', 'Deux desserts avec la vanille ; même parcours pour chaque yaourt.', 'V-P et V-B, puis les autres yaourts avec les deux fruits.'),
('Compter les desserts de départ','Chaque yaourt peut accompagner chacun des deux fruits.', 'Les lignes donnent V-P, V-B ; F-P, F-B ; C-P, C-B ; N-P, N-B. Donc 4 × 2 = 8 desserts.\n\n[IMAGE_2]', 'Au départ, il y a 8 desserts différents.', '4 × 2 = 8 desserts.'),
('Compter seulement les nouveautés','Associer le kiwi aux quatre yaourts.', 'Les nouveaux codes sont V-K, F-K, C-K et N-K. Il y a 4 nouveaux desserts : 8 + 4 = 12. Vérification : 4 yaourts avec 3 fruits donnent 4 × 3 = 12 desserts.', 'Avec le kiwi, il y a 12 desserts différents.', 'V-K, F-K, C-K, N-K ; 12 desserts en tout.')
], 'Le nouveau fruit ne donne pas un seul dessert : il peut accompagner chacun des yaourts.')

ex(4772,'Entraînement - Repérer un doublon et un oubli',
'Pour une tenue, on choisit un tee-shirt rouge R, bleu B ou vert V, et un short noir N, gris G, blanc C ou marron M. Lina écrit cette liste, en commençant par le tee-shirt : R-N, R-G, R-C, R-M, B-N, B-G, B-C, B-M, V-N, V-G, V-C, R-N.',
['Repérer le code écrit deux fois. Que représente-t-il ?', 'Utiliser le tableau pour retrouver le code manquant et écrire la liste correcte.', 'Compter les tenues différentes. Pourquoi le nombre de codes écrits par Lina ne suffisait-il pas à vérifier sa liste ?'],[
('Chercher une répétition','Comparer les codes à l’intérieur de chaque groupe de tee-shirts.', 'R-N apparaît au début et à la fin. Il décrit le tee-shirt rouge avec le short noir. Cette tenue ne doit compter qu’une fois.', 'Le doublon est R-N.', 'R-N : tee-shirt rouge et short noir.'),
('Remplir chaque case une fois','Parcourir les quatre shorts pour chaque tee-shirt.', 'La ligne verte doit contenir V-N, V-G, V-C et V-M. Le code V-M manque. On remplace le dernier R-N par V-M.\n\n[IMAGE_2]', 'Liste correcte : R-N, R-G, R-C, R-M ; B-N, B-G, B-C, B-M ; V-N, V-G, V-C, V-M.', 'Remplacer le dernier R-N par V-M.'),
('Vérifier la liste et son total','Compter les choix distincts, pas seulement les écritures.', 'Chaque tee-shirt donne 4 tenues : 3 × 4 = 12. La liste de Lina avait 12 écritures, mais une répétition : elle ne contenait que 11 tenues différentes et en oubliait une.', 'Il y a 12 tenues différentes dans la liste corrigée.', '3 × 4 = 12 ; 12 écritures ne garantissent pas 12 choix distincts.')
], 'Un doublon peut masquer un oubli même lorsque le nombre d’écritures semble correct.')

ex(4773,'Entraînement - Fabriquer tous les drapeaux',
'Un drapeau utilise une couleur de fond, rouge R ou bleu B, et un symbole : cercle C, triangle T, lune L, losange D ou étoile E. On garde l’ordre couleur-symbole dans les codes.',
['Expliquer ce que signifie le code B-L. Quelles catégories donnent les lignes et les colonnes du tableau ?', 'Compléter tous les drapeaux en associant un symbole à chaque fond.', 'Compter les drapeaux et vérifier que chaque symbole apparaît avec chaque couleur.'],[
('Lire une case','Utiliser un choix de chaque catégorie.', 'B-L signifie fond bleu et lune. Les lignes correspondent aux couleurs ; les colonnes correspondent aux symboles.', 'B-L : un drapeau bleu avec une lune.', 'Lignes : couleurs ; colonnes : symboles.'),
('Construire tous les couples','Fixer le fond avant de changer de symbole.', 'Avec R : R-C, R-T, R-L, R-D, R-E. Avec B : B-C, B-T, B-L, B-D, B-E.\n\n[IMAGE_2]', 'Chaque fond est associé aux cinq symboles.', 'Les cinq symboles avec R, puis les cinq avec B.'),
('Compter les possibilités','Vérifier par lignes puis par colonnes.', 'Deux couleurs avec cinq symboles donnent 2 × 5 = 10 drapeaux. Par colonnes, chaque symbole a deux fonds : 5 × 2 = 10. Les deux comptages sont cohérents.', 'Il y a 10 drapeaux différents.', '2 × 5 = 10 drapeaux.')
], 'Un drapeau avec deux symboles ne respecte pas la règle d’un seul choix dans chaque catégorie.')

ex(4774,'Entraînement - Suivre les trois choix d’un menu',
'Un menu comporte une entrée, un plat et un dessert. Entrées : soupe S ou salade T. Plats : pâtes P, riz R ou omelette O. Desserts : fruit F ou yaourt Y. Le code garde cet ordre : entrée, plat, dessert.',
['Décrire le menu S-P-Y. Pourquoi un code S-P ne décrit-il pas un menu complet ?', 'Compléter l’arbre en indiquant les desserts et les codes complets de tous les menus.', 'Compter les menus pour une entrée, puis pour les deux entrées. Vérifier qu’aucun chemin ne s’arrête trop tôt.'],[
('Lire un chemin complet','Prendre une option dans chacune des trois catégories.', 'S-P-Y signifie soupe, pâtes et yaourt. S-P indique l’entrée et le plat, mais il manque le dessert.', 'Un menu complet a trois choix.', 'S-P-Y : soupe, pâtes, yaourt ; S-P est incomplet.'),
('Terminer toutes les branches','Après chaque plat, proposer les deux desserts.', 'Avec S : S-P-F, S-P-Y, S-R-F, S-R-Y, S-O-F, S-O-Y. Avec T : T-P-F, T-P-Y, T-R-F, T-R-Y, T-O-F, T-O-Y.\n\n[IMAGE_2]', 'Chaque chemin se termine par un dessert et un code complet.', 'Six codes commençant par S et six commençant par T.'),
('Compter les menus','Compter d’abord les choix après une entrée fixée.', 'Pour une entrée, chaque plat donne deux desserts : 3 × 2 = 6 menus. Pour deux entrées : 2 × 6 = 12 menus. On vérifie que chaque plat a bien ses deux branches de desserts.', 'Il y a 12 menus complets.', '3 × 2 = 6 ; 2 × 6 = 12 menus.')
], 'Compter les branches d’un seul niveau ne compte pas les chemins complets de l’arbre.')

ex(4775,'Entraînement - Vérifier les costumes complets du robot',
'Le robot choisit un chapeau rouge R ou bleu B, un haut blanc C ou vert V, puis un pantalon gris G ou noir N. Le code suit cet ordre. On propose trois codes : R-C-G ; R-C ; R-C-G-N.',
['Lequel des trois codes respecte exactement les trois catégories ? Expliquer ce qui manque ou ce qui est en trop dans les autres.', 'Compléter les codes de tous les costumes possibles et les compter.', 'On ajoute un chapeau jaune J. Écrire les nouveaux codes et trouver le nouveau nombre de costumes.'],[
('Vérifier un code','Chercher un seul choix dans chacune des trois positions.', 'R-C-G décrit un chapeau rouge, un haut blanc et un pantalon gris. R-C n’a pas de pantalon. R-C-G-N demande deux pantalons : il ne respecte pas la règle.', 'Seul R-C-G est un costume complet autorisé.', 'R-C-G convient ; R-C est incomplet ; R-C-G-N a deux pantalons.'),
('Énumérer les costumes valides','Après chaque chapeau, parcourir les deux hauts et les deux pantalons.', 'Avec R : R-C-G, R-C-N, R-V-G, R-V-N. Avec B : B-C-G, B-C-N, B-V-G, B-V-N. Pour un chapeau : 2 × 2 = 4 costumes. Pour deux chapeaux : 2 × 4 = 8.\n\n[IMAGE_2]', 'Il y a 8 costumes complets au départ.', 'Quatre costumes avec R, quatre avec B : 8 en tout.'),
('Ajouter un premier choix','Le nouveau chapeau garde tous les choix des catégories suivantes.', 'Les nouveautés sont J-C-G, J-C-N, J-V-G et J-V-N : 4 costumes. Donc 8 + 4 = 12 costumes. On retrouve 3 chapeaux avec 4 possibilités pour chacun : 3 × 4 = 12.', 'Avec le chapeau jaune, il y a 12 costumes.', 'Quatre nouveaux codes commençant par J ; 12 costumes en tout.')
], 'Un code n’est pas valide simplement parce qu’il utilise des lettres connues : chaque catégorie doit apparaître exactement une fois.')

ex(4776,'Problème - Corriger l’addition des catégories',
'Un sandwich contient un pain : rond R, long L ou complet C ; et une garniture : fromage F, œuf O, tomate T ou jambon J. Noé annonce : « Trois pains et quatre garnitures font sept sandwichs différents. »',
['Expliquer ce que compte l’addition de Noé et pourquoi elle ne compte pas les sandwichs.', 'Organiser tous les sandwichs dans le tableau et trouver leur nombre.', 'Vérifier le résultat en fixant d’abord la garniture au lieu du pain.'],[
('Distinguer options et couples','Un sandwich réunit deux options, ce n’est pas une option isolée.', '3 + 4 = 7 compte les sortes de pains et de garnitures séparément. Mais chaque pain peut être associé à chacune des quatre garnitures.', 'Il faut compter les couples pain-garniture.', 'Sept compte les options séparées, pas leurs associations.'),
('Former tous les sandwichs','Parcourir les quatre garnitures pour chacun des trois pains.', 'Avec R : R-F, R-O, R-T, R-J. Avec L : L-F, L-O, L-T, L-J. Avec C : C-F, C-O, C-T, C-J. Donc 3 × 4 = 12 sandwichs.\n\n[IMAGE_2]', 'Il y a 12 sandwichs différents.', '3 × 4 = 12 sandwichs.'),
('Compter par colonnes','Fixer une garniture et parcourir les trois pains.', 'Chaque garniture donne 3 sandwichs : les trois pains avec F, puis avec O, T et J. Cela donne 4 × 3 = 12. Les deux parcours retrouvent exactement les mêmes couples.', 'Le comptage par garniture confirme 12 sandwichs.', '4 × 3 = 12, comme le comptage par pain.')
], 'Additionner les nombres de choix ne donne pas le nombre de couples possibles.')

ex(4777,'Problème - Garder un seul codage pour les deux roues',
'Une roue indique A, B ou C ; une autre indique 1, 2 ou 3. On note un résultat par la lettre suivie du nombre, par exemple A1. On cherche seulement les résultats différents que les deux roues peuvent afficher ensemble.',
['Fixer le nombre 2 et écrire les résultats possibles avec ce nombre.', 'Organiser et compter tous les résultats lettre-nombre.', 'Lina voudrait compter A1 et 1A comme deux résultats différents. Expliquer pourquoi cela ne respecte pas le codage choisi.'],[
('Changer de parcours','Fixer le nombre et parcourir les lettres.', 'Avec le nombre 2, les lettres donnent A2, B2 et C2. On peut commencer par le nombre pour chercher, tout en écrivant la lettre en premier dans chaque code.', 'Avec 2 : A2, B2, C2.', 'A2, B2 et C2.'),
('Remplir le tableau','Chaque lettre peut accompagner chacun des trois nombres.', 'Avec A : A1, A2, A3. Avec B : B1, B2, B3. Avec C : C1, C2, C3. Donc 3 × 3 = 9 résultats différents.\n\n[IMAGE_2]', 'Il y a 9 résultats différents.', '3 × 3 = 9 résultats.'),
('Éviter un faux doublon de notation','Un résultat décrit les deux roues, pas l’ordre des lettres sur le papier.', 'A1 signifie A sur la roue des lettres et 1 sur la roue des nombres. Écrire 1A pour ces mêmes choix ne crée pas un nouveau résultat ; en plus, notre règle impose la lettre d’abord.', 'On garde A1 et on ne recompte pas les mêmes choix avec une autre écriture.', 'A1 et 1A décriraient les mêmes choix ; le code autorisé est A1.')
], 'Changer la façon d’écrire un même choix ne crée pas une nouvelle combinaison.')

ex(4778,'Synthèse - Inventer un choix qui donne douze couples',
'On souhaite inventer une situation avec deux catégories. On choisira exactement une option de chaque catégorie, et l’on veut obtenir 12 couples différents. On peut utiliser des couleurs, formes, vêtements ou accessoires.',
['Proposer deux organisations différentes en donnant le nombre d’options de chaque catégorie et des noms pour ces options.', 'Pour la première organisation, organiser les couples dans un tableau et vérifier qu’ils sont tous différents.', 'Vérifier les deux organisations et expliquer comment éviter un oubli ou un doublon.'],[
('Construire deux situations','Chercher deux façons de former des groupes égaux donnant douze.', 'Exemples : 3 couleurs R, B, V et 4 formes C, T, L, E ; ou 2 chapeaux A, B et 6 foulards numérotés de 1 à 6. D’autres choix conviennent si toutes les associations sont autorisées.', 'Deux organisations possibles : 3 avec 4 ; 2 avec 6.', 'Exemples : 3 couleurs et 4 formes ; 2 chapeaux et 6 foulards.'),
('Énumérer les couples de la première situation','Fixer une couleur avant de parcourir les quatre formes.', 'Avec R : R-C, R-T, R-L, R-E. Avec B : B-C, B-T, B-L, B-E. Avec V : V-C, V-T, V-L, V-E. Chaque case correspond à une association différente.\n\n[IMAGE_2]', 'Les douze couples sont écrits une seule fois.', 'Les quatre formes avec R, puis B, puis V.'),
('Vérifier la recherche complète','Compter et contrôler chaque premier choix.', 'Pour les couleurs et formes : 3 × 4 = 12. Pour les chapeaux et foulards : 2 × 6 = 12. Dans chaque situation, on fixe un premier choix et on parcourt tous les seconds. On coche chaque case une seule fois.', 'Les deux organisations donnent bien 12 couples sans oubli ni doublon.', '3 × 4 = 12 et 2 × 6 = 12 ; parcourir chaque case une seule fois.')
], 'Pour compter toutes les associations avec une multiplication, chaque option de la première catégorie doit pouvoir accompagner chaque option de la seconde.', 'hard')

write('exercices.txt','\n'.join(EX));write('exercices_retires.txt','')
print('351 : cours, fiche, neuf exercices et 27 questions rédigés.')
