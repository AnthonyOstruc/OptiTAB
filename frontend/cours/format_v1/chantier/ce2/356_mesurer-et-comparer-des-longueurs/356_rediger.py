"""Rédaction initiale unique : ne pas relancer après retouches."""
from pathlib import Path
D=Path(__file__).resolve().parent
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_357.txt',r'''Titre: Mesurer et comparer des longueurs

<!-- optitab:1 -->
::: objectifs
- Choisir une unité et un instrument adaptés.
- Lire une règle et tracer une longueur précise.
- Utiliser les relations entre mm, cm, dm, m et km.
- Comparer, calculer et estimer des longueurs.
:::

## I. Choisir une unité et un repère

La longueur peut décrire une épaisseur, la taille d’un objet ou une distance. Pour l’épaisseur d’une pièce, on utilise plutôt le millimètre, noté mm. Pour un cahier, le centimètre, noté cm, est pratique. Pour une salle, on utilise le mètre, noté m ; entre des villes, le kilomètre, noté km.

[IMAGE_1]

::: retenir Des références utiles
Une règle de classe mesure souvent 30 cm. Une porte mesure environ 2 m de haut. On peut comparer un objet à ces longueurs pour en estimer la taille, puis vérifier en le mesurant. Ces références sont des repères, pas des mesures exactes de tous les objets.
:::

## II. Lire les graduations d’une règle

Entre deux grands traits de centimètres, une règle comporte dix petits intervalles égaux. Chacun représente un millimètre.

[IMAGE_2]

::: propriete
$$1\text{ cm}=10\text{ mm}.$$
Il faut compter les intervalles, pas seulement les traits. Cinq millimètres correspondent au milieu entre deux centimètres.
:::

Le segment ci-dessous commence au zéro. Sa fin tombe après quatre centimètres, sur le sixième petit trait.

[IMAGE_3]

::: methode Lire puis convertir
Quatre centimètres valent quarante millimètres. On ajoute les six millimètres :
$$4\text{ cm}+6\text{ mm}=40\text{ mm}+6\text{ mm}=46\text{ mm}.$$
:::

[IMAGE_4]

::: attention Le zéro et l’écran
Pour mesurer un objet, on aligne une extrémité avec le zéro, pas avec le bord de la règle. La taille d’une image varie avec l’écran : on lit les graduations indiquées ; pour tracer, on travaille sur sa feuille avec une vraie règle.
:::

## III. Échanger les unités

::: propriete Les relations à connaître
$$1\text{ dm}=10\text{ cm}.$$
$$1\text{ m}=10\text{ dm}.$$
$$1\text{ m}=100\text{ cm}.$$
$$1\text{ m}=1\,000\text{ mm}.$$
$$1\text{ km}=1\,000\text{ m}.$$
:::

[IMAGE_5]

::: methode S’appuyer sur une relation connue
Pour exprimer 2 m et 35 cm en centimètres, on échange les mètres contre des centimètres :
$$2\text{ m}=200\text{ cm}.$$
$$200\text{ cm}+35\text{ cm}=235\text{ cm}.$$
On garde la même longueur ; seule l’unité change. On peut aussi regrouper des petites unités pour retrouver de grandes unités.
:::

## IV. Comparer avec la même unité

On compare 6 cm et 2 mm à 65 mm.

::: methode Tout exprimer en millimètres
$$6\text{ cm}+2\text{ mm}=60\text{ mm}+2\text{ mm}=62\text{ mm}.$$
Comme $62<65$, la première longueur est plus petite. L’écart vaut $65-62=3$ mm.
:::

[IMAGE_6]

::: attention Regarder l’unité avec le nombre
Un nombre plus grand ne désigne pas toujours une longueur plus grande. Avant de comparer ou de calculer, on choisit une unité commune.
:::

## V. Tracer et contrôler

Pour tracer 4 cm et 6 mm, on peut utiliser la règle de la partie II comme guide.

::: methode Sur sa feuille
1. Marquer une première extrémité.
2. Placer le trait zéro de la règle sur ce point.
3. Repérer quatre centimètres, puis encore six millimètres.
4. Marquer la seconde extrémité et tracer entre les deux points.
5. Vérifier les deux extrémités et la longueur.
:::

Si un segment est placé entre les repères 10 mm et 56 mm, on ne lit pas sa longueur au seul repère final : elle vaut $56-10=46$ mm.

## VI. Estimer avant de mesurer

Une estimation donne une longueur approximative. On utilise un objet dont on connaît la longueur, sans chercher d’abord une mesure exacte.

[IMAGE_7]

::: exemple Comparer à une règle de 30 cm
Une table qui paraît aussi longue que quatre règles de 30 cm mesure environ 120 cm : $4\times30=120$. C’est environ 1 m et 20 cm. On vérifie ensuite avec un mètre ; la vraie mesure peut être un peu différente.
:::

::: retenir Pour réussir
Choisir la bonne unité. Partir de zéro pour mesurer ou tracer. Échanger les unités à l’aide des relations connues. Utiliser la même unité pour calculer ou comparer. Estimer avec un repère, puis mesurer pour vérifier.
:::
''')
write('fiche_295.txt',r'''Titre: Mesurer et comparer des longueurs

<!-- optitab:1 -->
::: retenir Les unités
mm : petite épaisseur ; cm : cahier ; dm : dizaine de centimètres ; m : salle ; km : trajet entre villes.
:::

[IMAGE_1]

::: propriete
$$1\text{ cm}=10\text{ mm}.$$
$$1\text{ dm}=10\text{ cm}.$$
$$1\text{ m}=100\text{ cm}=1\,000\text{ mm}.$$
$$1\text{ km}=1\,000\text{ m}.$$
:::

::: methode Mesurer ou tracer
Commencer au trait zéro. Compter les centimètres puis les millimètres. Sur papier, vérifier les deux extrémités. Si le départ n’est pas au zéro, retirer le repère de départ au repère d’arrivée.
:::

::: methode Comparer ou calculer
Exprimer les longueurs dans une unité commune en utilisant les relations connues. Ne pas additionner directement des nombres qui n’ont pas la même unité.
:::

::: retenir Estimer
Utiliser une longueur connue, par exemple une règle de 30 cm. Comparer l’objet à cette référence, annoncer une valeur approximative, puis mesurer pour vérifier.
:::

::: attention
Une image à l’écran n’a pas une taille fixe en centimètres. Lire ses graduations ; utiliser une vraie règle pour les tracés sur feuille. Toujours écrire l’unité avec le nombre.
:::
''')
EX=[]
def ex(i,title,statement,questions,steps,error,difficulty='medium'):
 t=f'=== {title}\nId: {i}\nDifficulté: {difficulty}\n\nÉnoncé:\n<!-- optitab:1 -->\n{statement}\n\n[IMAGE_1]\n\n'
 t+='\n'.join(f'{j}. {q}' for j,q in enumerate(questions,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(h,m,r,result,s) in enumerate(steps,1):
  t+=f'\n## Question {j} : {h}\n\n::: methode\n{m}\n:::\n\n::: etape Raisonnement\n{r}\n:::\n\n::: resultat\n{result}\n:::\n'
 t+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
 t+='\n'.join(f'{j}. {s[4]}' for j,s in enumerate(steps,1))+'\n\n===\n';EX.append(t)

ex(4815,'Découverte - Lire deux règles sans commencer au zéro',
'Les repères écrits au-dessus des segments sont des positions en millimètres. Les nombres sous les règles indiquent les centimètres. On lit le schéma, sans le mesurer sur l’écran.',
['Calculer la longueur du segment A en millimètres.', 'Calculer la longueur du segment B en millimètres.', 'Quel segment est le plus long ? Calculer l’écart entre leurs longueurs.'],[
('Lire le segment A','Retirer le repère de départ au repère d’arrivée.','A va de 10 mm à 63 mm. La partie avant 10 mm ne fait pas partie du segment. Sa longueur est $63-10=53$ mm.', 'A mesure 53 mm.', '53 mm.'),
('Lire le segment B','Utiliser la même méthode pour les deux extrémités.','B va de 10 mm à 82 mm. Sa longueur est $82-10=72$ mm.'+'\n\n[IMAGE_2]', 'B mesure 72 mm.', '72 mm.'),
('Comparer les longueurs','Les deux résultats sont déjà en millimètres.','On a $72>53$. B est plus long. L’écart est $72-53=19$ mm.', 'B est plus long de 19 mm.', 'B, de 19 mm.')
], 'Le repère d’arrivée ne donne la longueur que si le départ est au zéro.', 'easy')

ex(4816,'Entraînement - Échanger les unités avec les relations connues',
'Complète les échanges du guide en utilisant les relations entre unités. Explique comment tu comptes les petites unités.',
['Exprimer 6 cm en millimètres.', 'Exprimer 3 dm en centimètres.', 'Exprimer 4 m en centimètres, puis en millimètres.'],[
('Passer des centimètres aux millimètres','Utiliser dix millimètres pour chaque centimètre.',r'$1\text{ cm}=10\text{ mm}$. Pour six centimètres, $6\times10=60$. Donc $6\text{ cm}=60\text{ mm}$.', '6 cm valent 60 mm.', '60 mm.'),
('Passer des décimètres aux centimètres','Utiliser dix centimètres pour chaque décimètre.',r'$1\text{ dm}=10\text{ cm}$. Pour trois décimètres, $3\times10=30$. Donc $3\text{ dm}=30\text{ cm}$.', '3 dm valent 30 cm.', '30 cm.'),
('Échanger des mètres de deux façons','Utiliser cent centimètres ou mille millimètres pour un mètre.',r'$4\times100=400$, donc $4\text{ m}=400\text{ cm}$. Puis $4\times1\,000=4\,000$, donc $4\text{ m}=4\,000\text{ mm}$.'+'\n\n[IMAGE_2]', '4 m valent 400 cm ou 4 000 mm.', '400 cm ; 4 000 mm.')
], 'Passer à une unité plus petite augmente le nombre d’unités, pas la longueur de l’objet.')

ex(4817,'Problème - Comparer deux trajets',
'Un premier trajet mesure 7 km. Un second trajet mesure 3 km et 250 m. On cherche l’écart entre ces deux distances. Le schéma représente les distances connues.',
['Exprimer la longueur du premier trajet en mètres.', 'Exprimer celle du second trajet en mètres.', 'Quel trajet est le plus long et de combien de mètres ?'],[
('Convertir le premier trajet','Utiliser mille mètres pour un kilomètre.',r'$7\text{ km}=7\,000\text{ m}$, car $7\times1\,000=7\,000$.', 'Le premier trajet mesure 7 000 m.', '7 000 m.'),
('Convertir la mesure composée','Échanger les kilomètres, puis ajouter les mètres.',r'$3\text{ km}=3\,000\text{ m}$. On ajoute les 250 m : $3\,000+250=3\,250$. Le second trajet mesure donc 3 250 m.'+'\n\n[IMAGE_2]', 'Le second trajet mesure 3 250 m.', '3 250 m.'),
('Comparer et calculer l’écart','Utiliser les deux distances dans la même unité.','On a $7\,000>3\,250$. Le premier trajet est plus long. La différence est $7\,000-3\,250=3\,750$ m.', 'Le premier trajet est plus long de 3 750 m.', 'Le premier, de 3 750 m.')
], 'Les 250 m s’ajoutent aux kilomètres déjà transformés en mètres.')

ex(4818,'Entraînement - Regrouper 248 centimètres',
'Une bande mesure 248 cm. On veut décrire cette même longueur avec des mètres, puis avec des mètres, des décimètres et des centimètres.',
['Regrouper les centimètres par centaines pour écrire la longueur en mètres et centimètres.', 'Regrouper ensuite les centimètres restants par dizaines et donner une nouvelle écriture.', 'Vérifier les deux écritures en retrouvant 248 cm.'],[
('Former des mètres','Chaque groupe de cent centimètres donne un mètre.',r'$248=200+48$ et $200\text{ cm}=2\text{ m}$. La longueur est donc de 2 m et 48 cm.', '248 cm correspondent à 2 m et 48 cm.', '2 m et 48 cm.'),
('Former des décimètres','Regrouper les dizaines des centimètres restants.',r'$48=40+8$ et $40\text{ cm}=4\text{ dm}$. On garde les deux mètres et on écrit 2 m, 4 dm et 8 cm.'+'\n\n[IMAGE_2]', 'La longueur est aussi de 2 m, 4 dm et 8 cm.', '2 m, 4 dm et 8 cm.'),
('Retrouver les centimètres','Échanger chaque grande unité contre des centimètres.',r'Pour la première écriture, $200+48=248$. Pour la seconde, $200+40+8=248$. Les deux décompositions redonnent 248 cm.', 'Les deux écritures désignent la même longueur.', '200 + 48 = 248 ; 200 + 40 + 8 = 248.')
], 'Le reste des centimètres ne disparaît pas quand on forme les mètres.')

ex(4819,'Entraînement - Comparer après un échange d’unités',
'Pour chaque paire, choisir une unité commune et justifier le signe de comparaison.',
['Comparer 8 cm et 5 mm à 84 mm.', 'Comparer 2 m à 195 cm.', 'Comparer 4 km à 4 050 m.'],[
('Comparer en millimètres','Échanger les centimètres contre des millimètres.',r'$8\text{ cm}+5\text{ mm}=80\text{ mm}+5\text{ mm}=85\text{ mm}$. Comme $85>84$, la première longueur est plus grande.', '8 cm et 5 mm sont plus longs que 84 mm.',r'$85\text{ mm}>84\text{ mm}$.'),
('Comparer en centimètres','Échanger les mètres contre des centimètres.',r'$2\text{ m}=200\text{ cm}$. Comme $200>195$, deux mètres sont plus longs que 195 cm.', '2 m sont plus longs que 195 cm.',r'$200\text{ cm}>195\text{ cm}$.'),
('Comparer en mètres','Échanger les kilomètres contre des mètres.',r'$4\text{ km}=4\,000\text{ m}$. Comme $4\,000<4\,050$, quatre kilomètres sont plus courts que 4 050 m.'+'\n\n[IMAGE_2]', '4 km sont plus courts que 4 050 m.',r'$4\,000\text{ m}<4\,050\text{ m}$.')
], 'On compare des longueurs, pas les nombres isolés de leurs unités.')

ex(4820,'Entraînement - Tracer deux segments puis vérifier',
'Sur ta feuille, utilise une vraie règle. Il faut tracer un segment A de 5 cm et 7 mm, puis un segment B de 68 mm. Les règles du guide ne sont pas des gabarits à mesurer sur l’écran.',
['Exprimer la longueur demandée pour A en millimètres.', 'Tracer A et B depuis le zéro de la règle, puis vérifier leurs deux extrémités.', 'Quel segment est le plus long ? De combien de millimètres ?'],[
('Préparer la première longueur','Transformer les centimètres en millimètres.',r'$5\text{ cm}=50\text{ mm}$. Donc $5\text{ cm}+7\text{ mm}=57\text{ mm}$.', 'A doit mesurer 57 mm.', '57 mm.'),
('Réaliser les deux tracés','Marquer le début au zéro et repérer la fin avant de tracer.','Pour A, on marque la fin à 5 cm et 7 mm. Pour B, on marque la fin à 6 cm et 8 mm, car $68\text{ mm}=60\text{ mm}+8\text{ mm}$. On joint les points et on vérifie les départs au zéro.'+'\n\n[IMAGE_2]', 'Les segments mesurent 57 mm et 68 mm.', 'A : 57 mm ; B : 68 mm.'),
('Contrôler l’écart','Comparer les deux longueurs en millimètres.','On a $68>57$. B est plus long de $68-57=11$ mm.', 'B dépasse A de 11 mm.', 'B, de 11 mm.')
], 'Le bord de la règle peut être avant zéro : on commence au trait zéro.')

ex(4821,'Problème - Le ruban découpé en deux fois',
'Un ruban mesure 1 m. On coupe un morceau de 35 cm, puis un autre de 28 cm dans ce qui reste. On cherche la longueur restante.',
['Exprimer la longueur du ruban entier en centimètres.', 'Calculer le reste après la première coupe, puis après la seconde.', 'Vérifier en réunissant les deux morceaux coupés et le reste.'],[
('Choisir une unité commune','Utiliser les centimètres des deux morceaux coupés.',r'$1\text{ m}=100\text{ cm}$. On commence donc avec 100 cm de ruban.', 'Le ruban entier mesure 100 cm.', '100 cm.'),
('Effectuer les deux coupes','Retirer la seconde longueur au premier reste.','Après la première coupe, $100-35=65$ cm. Après la seconde, $65-28=37$ cm.'+'\n\n[IMAGE_2]', 'Il reste 37 cm de ruban.', '65 cm, puis 37 cm.'),
('Retrouver le ruban entier','Ajouter les deux morceaux coupés et ce qui reste.','On retrouve $35+28+37=100$ cm. Les trois morceaux réunis ont la longueur initiale.', 'La vérification retrouve 100 cm, soit 1 m.', '35 + 28 + 37 = 100 cm.')
], 'La deuxième coupe part du premier reste, pas d’un nouveau ruban entier.')

ex(4822,'Problème - Choisir une unité puis estimer',
'Le guide présente une pièce, un grand cahier et une règle de classe de 30 cm. Les dessins ne sont pas à l’échelle. Pour la dernière question, observer une vraie table.',
['Pour l’épaisseur d’une pièce, choisir la valeur plausible : 2 mm, 2 cm ou 2 m. Expliquer.', 'Pour la longueur d’un grand cahier, choisir la valeur plausible : 30 mm, 30 cm ou 30 m. Expliquer.', 'Utiliser la règle de 30 cm comme référence pour estimer la longueur d’une table. Donner son estimation, puis mesurer pour vérifier.'],[
('Estimer une petite épaisseur','Comparer à une graduation de millimètre.','Une pièce est très mince. Deux centimètres feraient une grosse épaisseur ; deux mètres seraient beaucoup trop grands. Parmi les choix, 2 mm est plausible.', 'On choisit 2 mm.', '2 mm.'),
('Estimer la longueur d’un cahier','Comparer à une règle de classe.','Un grand cahier a une longueur proche d’une règle de 30 cm. Trente millimètres ne font que 3 cm : c’est trop petit. Trente mètres sont beaucoup trop grands.', 'On choisit 30 cm.', '30 cm.'),
('Utiliser une longueur de référence','Comparer visuellement la table à plusieurs longueurs de règle, puis mesurer.','La réponse dépend de la table choisie. Par exemple, si elle paraît aussi longue que quatre règles, on estime $4\\times30=120$ cm, soit environ 1 m et 20 cm. On mesure ensuite avec un mètre et on compare la mesure à son estimation. Le schéma corrigé illustre seulement cet exemple.'+'\n\n[IMAGE_2]', 'Une estimation cohérente, avec une unité, puis une mesure de contrôle sont attendues.', 'Réponse variable ; exemple : environ 120 cm pour quatre longueurs de règle.')
], 'Une estimation est approximative. Le dessin d’une table à l’écran ne donne pas la longueur de la vraie table.')

ex(4823,'Synthèse - Corriger une confusion entre centimètres et millimètres',
'Lina dit que 5 cm et 4 mm font 9 mm, parce qu’elle ajoute 5 et 4. On veut corriger sa réponse, puis tracer la bonne longueur sur papier.',
['Expliquer l’erreur de Lina en nommant les unités.', 'Trouver la bonne longueur en millimètres et justifier l’échange.', 'Tracer cette longueur sur ta feuille, puis indiquer ce qu’il faut contrôler sur la règle.'],[
('Repérer les deux tailles d’unité','Lire l’unité qui accompagne chaque nombre.','Les 5 sont des centimètres ; les 4 sont des millimètres. Un centimètre est plus long qu’un millimètre. On ne peut donc pas les compter directement comme neuf millimètres.', 'Lina a additionné des nombres exprimés dans des unités différentes.', 'Il faut d’abord utiliser la même unité.'),
('Tout exprimer en millimètres','Échanger chaque centimètre contre dix millimètres.',r'$5\text{ cm}=50\text{ mm}$. On ajoute les quatre millimètres : $50+4=54$. La bonne longueur est 54 mm.', '5 cm et 4 mm font 54 mm.', '54 mm.'),
('Tracer et vérifier','Placer une extrémité au zéro et l’autre à cinq centimètres puis quatre millimètres.','Sur la feuille, on marque les deux extrémités, puis on trace le segment. On vérifie le départ au zéro, la fin au quatrième millimètre après 5 cm et l’unité lue.'+'\n\n[IMAGE_2]', 'Le segment doit mesurer 54 mm.', '54 mm ; départ au zéro et fin à 5 cm et 4 mm.')
], 'On n’ajoute les nombres qu’après avoir exprimé toutes les longueurs dans la même unité.', 'hard')

write('exercices.txt','\n'.join(EX))
write('exercices_retires.txt','')
print('356 : cours, fiche, neuf exercices et 27 questions rédigés.')
