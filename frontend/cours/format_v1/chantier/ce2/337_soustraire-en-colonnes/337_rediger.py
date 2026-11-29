from pathlib import Path
import json,re
D=Path(__file__).resolve().parent
def doc(n,t):
 t=t.strip()+'\n'
 if n.endswith('.txt'):
  h,b=t.split('\n',1) if n.startswith(('cours_','fiche_')) else ('',t)
  b=re.sub(r'(?<=\d) (?=\d{3}(?!\d))','\u00a0',b)
  t=(h+'\n' if h else '')+b
 (D/n).write_text(t,encoding='utf8')
doc('etat.json',json.dumps({'statut':'en_cours','agent':'Codex directement — sans sous-agent','maj':'2026-11-14'},ensure_ascii=False))
doc('cours_338.txt',r'''
Titre: Soustraire en colonnes

<!-- optitab:1 -->
::: objectifs
- Comprendre le mot différence et reconnaître une quantité à retirer.
- Aligner les rangs et calculer de droite à gauche.
- Expliquer les échanges, y compris à travers les zéros.
- Vérifier par une addition et choisir le mental quand il suffit.
:::

## I. Retirer ou chercher ce qui manque

Une école a 2 764 feuilles et en utilise 1 321. Pour savoir combien il reste de feuilles, on retire la quantité utilisée de la quantité de départ.

::: definition Termes et différence
Dans 2 764 − 1 321, les deux nombres sont les **termes** de la soustraction. Le résultat est la **différence**. On peut aussi utiliser une soustraction pour chercher un écart ou un complément : combien manque-t-il à 1 321 pour atteindre 2 764 ?
:::

::: methode Aligner, puis retirer
Poser les unités sous les unités et respecter les autres rangs. Commencer par la droite : unités, dizaines, centaines et milliers. Ici, chaque colonne permet de retirer directement : 4 − 1 = 3 ; 6 − 2 = 4 ; 7 − 3 = 4 ; 2 − 1 = 1.
:::

[IMAGE_1]

::: resultat
$$2\,764-1\,321=1\,443$$
Il reste **1 443 feuilles**. Inverser les deux termes n'est pas une autre façon d'effectuer ce même retrait.
:::

## II. Échanger avant de retirer

Quand il n'y a pas assez d'unités d'un rang, on ouvre un groupe du rang supérieur. **La quantité de départ reste la même** : seul son rangement change.

[IMAGE_2]

::: exemple Une dizaine devient dix unités
46 unités s'écrivent 4 dizaines et 6 unités. En ouvrant une dizaine, on obtient **3 dizaines et 16 unités** :
$$40+6=30+16=46$$
La dizaine ouverte est retirée des dizaines ; ses 10 unités rejoignent les 6 unités. On ne peut pas garder 4 dizaines et ajouter encore 10 unités : cela changerait le total.
:::

## III. Traverser des rangs qui contiennent zéro

Calculons **5 003 − 2 768**. On ne peut pas retirer 8 unités aux 3 unités isolées. Il n'y a pas de dizaine ni de centaine isolée à ouvrir : il faut partir des milliers.

::: methode Préparer les groupes disponibles
1. Ouvrir un millier : 4 milliers, 10 centaines, 0 dizaine, 3 unités.
2. Ouvrir une de ces centaines : 4 milliers, 9 centaines, 10 dizaines, 3 unités.
3. Ouvrir une de ces dizaines : 4 milliers, 9 centaines, 9 dizaines, 13 unités.
Chaque ligne représente toujours **5 003 objets**.
:::

[IMAGE_3]

::: methode Retirer dans chaque rang
- Unités : $13-8=5$.
- Dizaines : $9-6=3$.
- Centaines : $9-7=2$.
- Milliers : $4-2=2$.
Dans la pose ci-dessous, les nombres verts au-dessus du nombre retiré sont les groupes disponibles après échanges. Ils remplacent les groupes du premier terme, sans ajouter d'objets.
:::

[IMAGE_4]

::: resultat
$$5\,003-2\,768=2\,235$$
:::

::: attention Un zéro ne donne pas un groupe qu'il n'a pas
Pour traverser un zéro, continuer vers la gauche jusqu'à trouver un groupe à ouvrir. Les rangs intermédiaires reçoivent dix groupes puis en donnent un au rang suivant : il leur en reste neuf. Ne pas oublier de diminuer le rang qui a donné.
:::

## IV. Vérifier par l'addition

::: methode Retrouver la quantité de départ
Ajouter la différence au nombre retiré. Si le résultat est correct, on retrouve exactement le premier terme :
$$2\,235+2\,768=5\,003$$
On peut aussi estimer : 5 000 − 2 800 vaut environ 2 200. La différence 2 235 est cohérente ; l'addition vérifie ensuite tous les chiffres.
:::

[IMAGE_5]

::: attention Garder une seule méthode d'écriture
Ici, les échanges modifient les groupes du premier terme. Suivre les étapes de cette méthode sans ajouter en même temps les retenues d'une autre technique. Si une autre méthode est utilisée en classe, la suivre sans mélanger les écritures.
:::

## V. Choisir une méthode simple

::: exemple Calculer mentalement quand c'est facile
6 000 − 3 = 5 997 : reculer de trois unités. 5 050 − 50 = 5 000 : enlever les cinq dizaines isolées. Ces calculs ne nécessitent pas une longue pose.
:::

::: retenir Donner du sens aux échanges
Repérer ce que l'on retire ou ce qui manque. Aligner les rangs, préparer les groupes nécessaires, puis retirer depuis les unités. Les échanges conservent la quantité de départ. Vérifier : différence + quantité retirée = quantité de départ.
:::
''')
doc('fiche_276.txt',r'''
Titre: Soustraire en colonnes

<!-- optitab:1 -->
::: retenir Les mots et le sens
Le résultat d'une soustraction est la différence. Pour un retrait, partir de la quantité totale et enlever la quantité utilisée. Pour un complément, chercher ce qui manque pour atteindre le total.
:::

::: methode Les échanges
Aligner les unités et les autres rangs. Commencer à droite. Si un rang ne suffit pas, ouvrir un groupe à gauche : le rang qui donne diminue de 1 et le rang suivant reçoit 10 groupes. Traverser les zéros si nécessaire, sans changer la quantité totale.
:::

[IMAGE_1]

::: methode La vérification
Différence + nombre retiré = nombre de départ. Ici : 2 235 + 2 768 = 5 003. Une estimation aide à repérer une erreur, puis l'addition contrôle exactement.
:::

::: attention À ne pas mélanger
Ne pas inverser les chiffres d'une colonne pour éviter un échange. Ne pas oublier le groupe donné. Garder une seule méthode d'écriture. Préférer le mental pour un calcul simple, comme 6 000 − 3 = 5 997.
:::
''')
EX=[]
def ex(i,t,d,con,qs,steps,sol,error):
 assert len(qs)==len(steps)==len(sol)==3
 e=f'=== {t}\nId: {i}\nDifficulté: {d}\n\nÉnoncé:\n<!-- optitab:1 -->\n{con}\n\n[IMAGE_1]\n\n'
 e+='\n'.join(f'{j}. {q}' for j,q in enumerate(qs,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(title,method,reason,result) in enumerate(steps,1):e+=f'\n## Question {j} : {title}\n\n::: methode\n{method}\n:::\n\n::: etape Raisonnement\n{reason}\n:::\n\n::: resultat\n{result}\n:::\n'
 e+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {s}' for j,s in enumerate(sol,1))+'\n\n===\n';EX.append(e)
ex(4644,'Découverte - Retirer sans échange','easy','Calculer 5 867 − 2 345. Les chiffres de chaque rang sont déjà alignés dans le support.',
 ['Calculer de droite à gauche, puis nommer les termes et la différence.','Vérifier le résultat par une addition. Pourquoi n’a-t-on eu besoin d’aucun échange ?','Sans tout reposer, que devient la différence si on retire 2 344 au lieu de 2 345 ? Justifier.'],
 [('Retirer dans le même rang','Ne jamais déplacer les chiffres d’une colonne à l’autre.',
 'Unités : 7 − 5 = 2. Dizaines : 6 − 4 = 2. Centaines : 8 − 3 = 5. Milliers : 5 − 2 = 3.\n\n[IMAGE_2]',
 'Termes : 5 867 et 2 345 ; différence : 3 522.'),
 ('Retrouver le premier terme','Additionner la différence et le nombre retiré.',
 '3 522 + 2 345 = 5 867. On retrouve la quantité de départ. Chaque chiffre du premier terme suffisait pour retirer celui du second : aucun échange n’était nécessaire.',
 'Vérification correcte ; aucun échange.'),
 ('Retirer un objet de moins','Un objet retiré de moins laisse un objet de plus.',
 'La différence augmente de 1 : 3 522 + 1 = 3 523. Donc 5 867 − 2 344 = 3 523.',
 'Nouvelle différence : 3 523.')],
 ['3 522 ; termes 5 867 et 2 345.','3 522 + 2 345 = 5 867 ; chaque rang suffisait.','3 523 : on retire un objet de moins.'],
 'La différence est le résultat du retrait. Elle n’est pas un troisième nombre à retirer.')
ex(4645,'Entraînement - Expliquer trois échanges','medium','On calcule 4 325 − 1 786. On doit parfois préparer davantage de groupes avant de retirer.',
 ['Estimer la différence avec 4 300 − 1 800.','Poser et calculer la différence, en expliquant chaque échange.','Aux unités, peut-on remplacer 5 − 6 par 6 − 5 pour éviter l’échange ? Expliquer et vérifier le résultat exact par addition.'],
 [('Prévoir une différence plausible','Prendre des nombres proches et simples.',
 '4 300 − 1 800 = 2 500. La différence exacte devrait être proche de 2 500.','Environ 2 500.'),
 ('Ouvrir des groupes successivement','Après chaque don, utiliser les nouveaux groupes disponibles.',
 'Pour les unités, une dizaine donne 15 unités ; il reste 1 dizaine. Pour les dizaines, une centaine donne 11 dizaines ; il reste 2 centaines. Pour les centaines, un millier donne 12 centaines ; il reste 3 milliers. On retire : 15 − 6 = 9 ; 11 − 8 = 3 ; 12 − 7 = 5 ; 3 − 1 = 2.\n\n[IMAGE_2]',
 '4 325 − 1 786 = 2 539.'),
 ('Respecter le sens du retrait','C’est au premier terme qu’on enlève le second, même dans une colonne difficile.',
 'Non : 6 − 5 ne représenterait plus le retrait demandé. Il faut ouvrir une dizaine et calculer 15 − 6. Vérification : 2 539 + 1 786 = 4 325.',
 'On n’inverse pas les chiffres ; différence confirmée : 2 539.')],
 ['Environ 2 500.','2 539.','Non ; 15 − 6 = 9 ; 2 539 + 1 786 = 4 325.'],
 'Un échange est nécessaire quand les groupes isolés du rang ne suffisent pas. Inverser les chiffres donnerait un autre calcul.')
ex(4646,'Entraînement - Ouvrir un groupe à travers les zéros','medium','On veut retirer 2 758 à 6 004. Les colonnes des centaines et des dizaines contiennent zéro avant les échanges.',
 ['Décrire les échanges nécessaires pour obtenir assez d’unités. Quelle quantité représente toujours la première ligne ?','Calculer la différence, puis la vérifier par une addition.','Après les échanges, pourquoi reste-t-il 5 milliers et non 6 milliers ?'],
 [('Traverser les rangs vides','Remonter jusqu’au premier rang qui peut donner un groupe.',
 'On ouvre un des 6 milliers : 5 milliers et 10 centaines. On ouvre une centaine : 5 milliers, 9 centaines et 10 dizaines. On ouvre une dizaine : 5 milliers, 9 centaines, 9 dizaines et 14 unités. Cela vaut toujours 6 004.',
 'Groupes disponibles : 5 M, 9 C, 9 D, 14 U ; même quantité 6 004.'),
 ('Retirer après la préparation','Utiliser les groupes disponibles, pas les anciens zéros.',
 'Unités : 14 − 8 = 6. Dizaines : 9 − 5 = 4. Centaines : 9 − 7 = 2. Milliers : 5 − 2 = 3. Vérification : 3 246 + 2 758 = 6 004.\n\n[IMAGE_2]',
 '6 004 − 2 758 = 3 246.'),
 ('Retirer le groupe qui a été ouvert','Le millier échangé existe maintenant dans les petits rangs.',
 'Un des six milliers a servi à former les centaines, puis les dizaines et les unités. On ne le garde pas aussi aux milliers : sinon on aurait ajouté 1 000 à la quantité de départ.',
 'Il reste 5 milliers ; le sixième a été décomposé.')],
 ['5 M, 9 C, 9 D, 14 U : toujours 6 004.','3 246 ; 3 246 + 2 758 = 6 004.','Un millier a été ouvert ; le garder aussi ferait compter 1 000 deux fois.'],
 'Un zéro ne peut pas donner un groupe isolé. Il faut ouvrir un groupe plus loin à gauche et suivre tout le chemin.')
ex(4647,'Entraînement - Retirer à des milliers entiers','medium','Calculer 8 000 − 3 486. Avant de poser, chercher où le résultat peut se trouver.',
 ['En comparant 3 486 à 3 000 et 4 000, montrer que la différence est entre 4 000 et 5 000.','Poser et calculer la soustraction en expliquant la préparation des unités.','Calculer mentalement 8 000 − 0 et 8 000 − 8 000. Expliquer la différence entre ces deux retraits.'],
 [('Encadrer le résultat','Retirer davantage laisse moins, retirer moins laisse davantage.',
 '8 000 − 3 000 = 5 000 et 8 000 − 4 000 = 4 000. Comme 3 486 est entre 3 000 et 4 000, la différence est strictement entre 4 000 et 5 000.',
 '4 000 < différence < 5 000.'),
 ('Préparer les rangs vides','Ouvrir un millier, puis une centaine et une dizaine.',
 '8 000 devient 7 milliers, 9 centaines, 9 dizaines et 10 unités. On retire : 10 − 6 = 4 ; 9 − 8 = 1 ; 9 − 4 = 5 ; 7 − 3 = 4.\n\n[IMAGE_2]',
 '8 000 − 3 486 = 4 514, dans l’encadrement annoncé.'),
 ('Retirer rien ou retirer tout','Zéro retiré ne change rien ; retirer toute la quantité ne laisse rien.',
 '8 000 − 0 = 8 000. Mais 8 000 − 8 000 = 0 : tous les objets ont été retirés.',
 '8 000 et 0, respectivement.')],
 ['Entre 4 000 et 5 000.','4 514.','8 000 − 0 = 8 000 ; 8 000 − 8 000 = 0.'],
 'Les trois zéros n’empêchent pas de retirer des unités : les milliers peuvent être ouverts, sans changer le total.')
ex(4648,'Entraînement - Aligner le terme le plus court','medium','Calculer 7 041 − 876. Les deux termes n’ont pas la même longueur.',
 ['Indiquer sous quels chiffres de 7 041 placer le 6, le 7 et le 8 de 876.','Calculer en donnant les groupes disponibles après les échanges.','Compléter et calculer 876 + … = 7 041 pour vérifier la différence.'],
 [('Garder les rangs','Aligner les unités, et non les premiers chiffres à gauche.',
 'Le 6 des unités va sous le 1. Le 7 des dizaines va sous le 4 et le 8 des centaines sous le zéro des centaines. Aucun chiffre sous le 7 des milliers.',
 '6 sous 1 ; 7 sous 4 ; 8 sous le zéro des centaines.'),
 ('Préparer, puis retirer','Une dizaine est ouverte pour les unités ; ensuite un millier permet de préparer les dizaines.',
 'On obtient 6 milliers, 9 centaines, 13 dizaines et 11 unités, toujours 7 041. Puis 11 − 6 = 5 ; 13 − 7 = 6 ; 9 − 8 = 1 ; 6 − 0 = 6.\n\n[IMAGE_2]',
 '7 041 − 876 = 6 165.'),
 ('Retrouver le total par addition','La différence est le complément de 876 pour atteindre 7 041.',
 '876 + 6 165 = 7 041. L’addition confirme la soustraction et l’alignement.',
 'Nombre manquant : 6 165.')],
 ['6 sous 1 ; 7 sous 4 ; 8 sous zéro des centaines.','6 165 ; disponibles 6 M, 9 C, 13 D, 11 U.','876 + 6 165 = 7 041.'],
 'Le 8 représente huit centaines. Le placer dans les milliers reviendrait à retirer un autre nombre.')
ex(4649,'Entraînement - Choisir entre mental et pose','medium','Trois différences sont proposées : 10 000 − 1 ; 9 998 − 8 ; 7 305 − 2 487. Le support en colonnes est disponible si nécessaire.',
 ['Quels calculs sont faciles mentalement ? Les calculer et expliquer.','Calculer 7 305 − 2 487 avec les étapes utiles.','Vérifier le troisième résultat par une addition.'],
 [('Utiliser un voisin ou les unités isolées','Un retrait très simple ne nécessite pas de longue pose.',
 '10 000 − 1 = 9 999 : c’est le nombre juste avant dix-mille. 9 998 − 8 = 9 990 : on enlève les huit unités isolées.',
 'Mentalement : 9 999 et 9 990.'),
 ('Suivre les échanges sur la pose','Préparer les groupes en gardant la même quantité.',
 '7 305 devient 6 milliers, 12 centaines, 9 dizaines et 15 unités. On retire : 15 − 7 = 8 ; 9 − 8 = 1 ; 12 − 4 = 8 ; 6 − 2 = 4.\n\n[IMAGE_2]',
 '7 305 − 2 487 = 4 818.'),
 ('Ajouter ce qui reste à ce qui a été retiré','Le contrôle doit retrouver 7 305.',
 '4 818 + 2 487 = 7 305. On retrouve exactement le premier terme.',
 'Différence confirmée : 4 818.')],
 ['9 999 ; 9 990, mentalement.','4 818.','4 818 + 2 487 = 7 305.'],
 'Choisir le mental quand il est simple ne signifie pas supprimer les étapes utiles d’un calcul plus difficile.')
ex(4650,'Problème - Calculer le stock après une vente','medium','Un magasin a 3 204 enveloppes et en vend 1 875. Il reçoit ensuite 171 enveloppes et souhaite disposer de 1 500 enveloppes.',
 ['Écrire l’opération qui donne le stock après la vente, avant la livraison. Expliquer le choix.','Calculer ce stock avec une soustraction posée.','Après la livraison de 171 enveloppes, le magasin dispose-t-il de 1 500 enveloppes ? Vérifier par une addition.'],
 [('Retirer la vente du stock','Les enveloppes vendues quittent le magasin.',
 'On part de 3 204 et on retire 1 875 : 3 204 − 1 875. Les 171 enveloppes arrivent plus tard et ne doivent pas être ajoutées à ce premier calcul.',
 'Opération : 3 204 − 1 875.'),
 ('Calculer le reste après la vente','Préparer les groupes nécessaires aux trois petits rangs.',
 '3 204 devient 2 milliers, 11 centaines, 9 dizaines et 14 unités. On retire : 14 − 5 = 9 ; 9 − 7 = 2 ; 11 − 8 = 3 ; 2 − 1 = 1.\n\n[IMAGE_2]',
 'Il reste 1 329 enveloppes après la vente.'),
 ('Ajouter la livraison au reste','Repartir du stock après la vente.',
 '1 329 + 171 = 1 500. Le magasin atteint exactement le stock souhaité.\n\n[IMAGE_3]',
 'Oui : 1 500 enveloppes après la livraison.')],
 ['3 204 − 1 875.','1 329 enveloppes.','1 329 + 171 = 1 500 enveloppes ; oui.'],
 'Ne pas confondre le stock après la vente et le stock après la livraison : ce sont deux moments différents.')
ex(4651,'Problème - Mesurer ce qui reste à parcourir','medium','Un trajet mesure 2 450 m. Une marcheuse a déjà parcouru 1 675 m. Le dessin représente la partie parcourue et la partie restante.',
 ['Écrire une égalité à compléter avec la distance restante, puis la soustraction correspondante.','Calculer la distance restante et vérifier qu’en l’ajoutant à 1 675 m on retrouve le trajet entier.','La marcheuse parcourt encore 100 m. Quelle distance lui reste-t-il alors ?'],
 [('Chercher un complément','Partie parcourue + partie restante = trajet entier.',
 'L’égalité est 1 675 + … = 2 450. Pour trouver la partie manquante, on calcule 2 450 − 1 675.',
 'Distance à chercher : 2 450 − 1 675.'),
 ('Retirer la partie déjà parcourue','La distance est mesurée dans la même unité, le mètre.',
 '2 450 devient 1 millier, 13 centaines, 14 dizaines et 10 unités. On retire : 10 − 5 = 5 ; 14 − 7 = 7 ; 13 − 6 = 7 ; 1 − 1 = 0. Le zéro au début de l’écriture du résultat n’est pas nécessaire : on écrit 775. Vérification : 1 675 + 775 = 2 450.\n\n[IMAGE_2]',
 'Il reste 775 m.'),
 ('Mettre à jour la partie restante','Les 100 m supplémentaires sont retirés du reste précédent.',
 '775 − 100 = 675. La marcheuse a alors parcouru 1 775 m, et 1 775 + 675 = 2 450.',
 'Il reste alors 675 m.')],
 ['1 675 + … = 2 450 ; soustraction 2 450 − 1 675.','775 m ; 1 675 + 775 = 2 450.','675 m.'],
 '775 désigne des mètres restants. Conserver l’unité dans la réponse et ne pas ajouter la partie parcourue au trajet total.')
ex(4652,'Synthèse - Contrôler avant de corriger','medium','Lina annonce : « 4 002 − 1 678 = 3 324. » Le support permet de contrôler sa proposition par une addition.',
 ['Calculer 3 324 + 1 678. La proposition de Lina est-elle correcte ?','Reposer 4 002 − 1 678 avec les échanges et donner la différence correcte.','Lina a oublié de diminuer le nombre de milliers après l’échange. Quelle quantité a-t-elle comptée en trop ? Vérifier la bonne différence par addition.'],
 [('Tester la différence proposée','La différence ajoutée au nombre retiré doit retrouver 4 002.',
 '3 324 + 1 678 = 5 002. Ce total dépasse 4 002 : la proposition est fausse.\n\n[IMAGE_2]',
 'Lina n’a pas trouvé la bonne différence.'),
 ('Préparer les rangs à partir de 4 002','Un millier est ouvert pour traverser les deux zéros.',
 '4 002 devient 3 milliers, 9 centaines, 9 dizaines et 12 unités. Puis 12 − 8 = 4 ; 9 − 7 = 2 ; 9 − 6 = 3 ; 3 − 1 = 2.\n\n[IMAGE_3]',
 '4 002 − 1 678 = 2 324.'),
 ('Repérer le millier compté deux fois','Le millier donné est déjà présent dans les petits rangs.',
 'Lina a compté 1 000 de trop : 3 324 − 2 324 = 1 000. La bonne différence vérifie 2 324 + 1 678 = 4 002.',
 'Erreur de 1 000 ; différence correcte : 2 324.')],
 ['3 324 + 1 678 = 5 002 ; proposition fausse.','2 324.','1 000 de trop ; 2 324 + 1 678 = 4 002.'],
 'Quand un groupe est ouvert, il doit être enlevé du rang qui le donne. Sinon, on augmente la quantité au lieu de la conserver.')
doc('exercices.txt','\n'.join(EX));doc('exercices_retires.txt','')
