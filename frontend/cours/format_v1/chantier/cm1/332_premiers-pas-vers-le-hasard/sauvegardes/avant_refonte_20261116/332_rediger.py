from pathlib import Path
D=Path(__file__).resolve().parent
def doc(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf8')
doc('cours_333.txt',r'''
Titre: Premiers pas vers le hasard

<!-- optitab:1 -->
::: objectifs
- Reconnaître une expérience aléatoire et lister ses issues.
- Employer impossible, possible, certain, probable et peu probable.
- Reconnaître une chance sur deux et comparer des chances.
- Comprendre que deux résultats possibles n'ont pas toujours les mêmes chances.
:::

## I. Connaître les possibilités sans prévoir le résultat

Quatre cartes identiques au dos portent les lettres A, B, C et D. On les mélange, puis on en tire une sans regarder. On connaît les quatre lettres possibles, mais pas celle qui sera tirée.

::: definition Expérience aléatoire et issue
Une **expérience aléatoire** a un résultat qu'on ne peut pas prévoir avec certitude avant de la réaliser. Une **issue** est un résultat possible de l'expérience. Pour les cartes, si l'on annonce la lettre tirée, les issues sont A, B, C et D.
:::

[IMAGE_1]

::: methode Lister sans oubli ni doublon
Préciser ce qu'on observe : le numéro, la lettre ou la couleur, par exemple. Écrire toutes les issues possibles une seule fois. Si l'on annonce la couleur de six jetons dont deux sont jaunes et quatre violets, les issues de couleur sont jaune et violet ; cela ne rend pas ces deux couleurs aussi probables.
:::

## II. Dire ce qui peut arriver

::: definition Évènement
Un évènement décrit une condition sur le résultat. « Tirer une voyelle » est un évènement pour les quatre cartes : seule A convient. Il est **possible, mais pas certain**. « Tirer Z » est **impossible** : aucune carte ne convient. « Tirer A, B, C ou D » est **certain** : toutes les cartes conviennent.
:::

::: attention Probable n'est pas certain
Un évènement probable a de bonnes chances de se produire ; un imprévu peut pourtant l'empêcher. Si tu as classe mardi, voir ton enseignant ce jour-là est probable, mais une absence reste possible. « Certain » ne laisse aucune autre possibilité dans la situation étudiée.
:::

## III. Comparer quand les possibilités ont la même chance

::: definition Même chance
Un dé non truqué et équilibré donne la même chance à chacune de ses faces. Des jetons identiques au toucher, bien mélangés et tirés sans regarder, donnent la même chance à chacun des jetons. On parle d'**équiprobabilité**. Des résultats qui regroupent plusieurs jetons ou plusieurs faces n'ont pas forcément les mêmes chances.
:::

::: exemple Deux couleurs différentes
Un sac contient deux jetons jaunes et quatre violets, identiques au toucher. Tirer violet est plus probable que tirer jaune : quatre jetons donnent violet et deux donnent jaune. Les deux couleurs sont possibles, mais elles n'ont pas la même chance.
:::

[IMAGE_2]

::: methode Une chance sur deux
Un évènement a une chance sur deux quand il a autant de chances de se produire que de ne pas se produire. Avec des possibilités de même chance, il faut deux groupes de même taille. Dans un sac de huit jetons, quatre blancs et quatre noirs, tirer blanc a une chance sur deux : autant de blancs que de non-blancs.
:::

## IV. Se repérer entre impossible et certain

::: methode Un segment pour comparer
À gauche : impossible. À droite : certain. Au milieu : une chance sur deux. Pour un évènement possible, à gauche du milieu signifie moins d'une chance sur deux ; à droite du milieu signifie plus d'une chance sur deux. Une position plus à droite représente davantage de chances. On ne demande pas ici de calculer une probabilité en fraction ou en pourcentage.
:::

[IMAGE_3]

::: exemple Comparer au complément
Avec deux jetons jaunes et quatre violets, tirer jaune est peu probable : il y a moins de jaunes que de non-jaunes. Tirer violet est probable : il y a plus de violets que de non-violets. Aucun des deux n'est certain. Un évènement impossible reste tout à gauche et un certain tout à droite.
:::

## V. Deux résultats ne donnent pas toujours une chance sur deux

::: exemple Des secteurs inégaux
Une roue tourne sans favoriser une direction. Un petit secteur orange occupe moins de la moitié du disque ; le reste est bleu. Les résultats de couleur sont orange et bleu, mais le bleu est plus probable parce que sa zone est plus grande.
:::

[IMAGE_4]

::: attention Les résultats précédents ne garantissent pas le suivant
Même après plusieurs résultats identiques, le prochain lancer d'une pièce équilibrée reste imprévisible. Ni « ce résultat doit continuer », ni « l'autre doit enfin arriver » n'est une certitude. Il faut garder toutes les issues possibles.
:::

::: retenir
Préciser l'expérience et le résultat observé. Lister les issues, puis vérifier les conditions de même chance avant de compter. Comparer les groupes, distinguer possible et certain, et justifier avec la situation. Deux mots, comme gagner ou perdre, ne suffisent pas à prouver une chance sur deux.
:::
''')
doc('fiche_271.txt',r'''
Titre: Premiers pas vers le hasard

<!-- optitab:1 -->
::: definition Les mots justes
- Aléatoire : résultat non prévisible avec certitude.
- Issue : un résultat possible ; la liste ne contient ni oubli ni doublon.
- Impossible : aucune issue ne réalise l'évènement.
- Certain : toutes les issues le réalisent.
- Possible, mais pas certain : il peut arriver ou ne pas arriver.
:::

[IMAGE_1]

::: methode Comparer les chances
Vérifier si les possibilités ont la même chance. Comparer celles qui réalisent l'évènement à celles qui ne le réalisent pas. Deux groupes égaux : une chance sur deux. Moins de possibilités favorables : moins d'une chance sur deux. Davantage : plus d'une chance sur deux, sans garantie.
:::

::: attention
Deux résultats possibles ne signifient pas deux chances égales. Regarder le nombre de jetons, l'équilibre de l'objet et la taille des zones d'une roue. Une série de résultats ne rend pas le prochain certain.
:::
''')
EX=[]
def ex(oid,title,diff,statement,questions,answers,warning):
 steps=[]
 for j,(head,method,body,result) in enumerate(questions,1):steps.append(f'## Question {j} : {head}\n\n::: methode\n{method}\n:::\n\n::: etape Raisonnement\n{body}\n:::\n\n::: resultat\n{result}\n:::')
 EX.append(f'=== {title}\nId: {oid}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{statement.strip()}\n\nÉtapes:\n<!-- optitab:1 -->\n'+ '\n\n'.join(steps)+f'\n\n::: attention Erreur fréquente\n{warning}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {t}' for j,t in enumerate(answers,1)))
ex(4587,'Découverte - Reconnaître le hasard avec un dé','easy',r'''
On lance un dé équilibré à six faces numérotées de 1 à 6 et on annonce le numéro obtenu. On compare ce geste à poser ce même dé sur la table en choisissant volontairement la face 4 au-dessus.

[IMAGE_1]

1. Dans quelle expérience le numéro est-il aléatoire ? Pourquoi ?
2. Lister toutes les issues du lancer. Tom écrit « 1, 2, 3, 3, 4, 5, 6, 7 » : corriger sa liste.
3. Classer « obtenir 7 », « obtenir 4 » et « obtenir un numéro de 1 à 6 » : impossible, possible mais pas certain, ou certain.
''',[
('Distinguer lancer et choix','Se demander si le résultat exact est fixé avant le geste.','Lors du lancer, on ne connaît pas à l’avance le numéro : c’est aléatoire. Quand on choisit volontairement la face 4 et qu’on la pose au-dessus, le numéro est fixé par le choix : cette seconde expérience ne tire pas son numéro au hasard.','Le lancer du dé est aléatoire.'),
('Écrire une liste complète','Chaque numéro existant apparaît une seule fois.','Les issues sont 1, 2, 3, 4, 5 et 6. Dans la liste de Tom, 3 apparaît deux fois et 7 ne correspond à aucune face. Retirer le deuxième 3 et le 7 ; les six numéros sont alors présents.','Six issues : 1, 2, 3, 4, 5, 6.'),
('Comparer à toutes les issues','Aucune issue ne convient : impossible ; toutes conviennent : certain.','7 est absent des faces : impossible. 4 est présent, mais d’autres numéros peuvent sortir : possible, pas certain. Tous les numéros possibles sont de 1 à 6 : cet évènement est certain.'+'\n\n[IMAGE_2]','7 impossible ; 4 possible mais pas certain ; de 1 à 6 certain.')],['Le lancer est aléatoire ; le numéro choisi ne l’est pas.','1, 2, 3, 4, 5, 6 ; enlever le doublon et 7.','Impossible ; possible mais pas certain ; certain.'],'La liste contient les issues possibles, pas seulement des résultats qu’on a déjà observés.')
ex(4589,'Découverte - Justifier une chance sur deux','easy',r'''
On lance une pièce équilibrée. On tire aussi une carte au hasard d'un jeu de 32 cartes bien mélangé : 8 cœurs et 8 carreaux rouges, 8 trèfles et 8 piques noirs. On étudie ces deux expériences séparément.

[IMAGE_1]

1. Lister les issues de la pièce et expliquer pourquoi pile a une chance sur deux.
2. Combien de cartes sont rouges et combien sont noires ? Tirer rouge a-t-il une chance sur deux ?
3. Comparer « tirer un cœur » et « tirer une carte rouge ». Lequel est le plus probable ? Expliquer avec les cartes.
''',[
('Lire les conditions de la pièce','Équilibrée signifie ici que pile et face ont la même chance.','Les issues sont pile et face. Il y a une issue pour pile et une pour ne pas faire pile : face. Ces issues ont la même chance, donc pile a une chance sur deux.','Pile et face ; pile a une chance sur deux.'),
('Réunir les familles de cartes','Une couleur rassemble deux familles de huit cartes.',r'Rouges : $8+8=16$ ; noires : $8+8=16$. Les 32 cartes ont la même chance d’être tirées au hasard. Il y a autant de rouges que de non-rouges : tirer rouge a une chance sur deux.'+'\n\n[IMAGE_2]','16 rouges et 16 noires ; une chance sur deux de tirer rouge.'),
('Comparer deux évènements','Tous les cœurs sont rouges, et les carreaux ajoutent d’autres cartes rouges.','Un cœur convient dans huit cas ; une rouge dans seize cas. Les cartes ont la même chance, donc tirer rouge est plus probable que tirer un cœur.','Tirer une carte rouge est plus probable.')],['Pile, face ; une chance sur deux pour pile.','16 et 16 ; oui.','Une carte rouge : 16 cartes contre 8 cœurs.'],'La pièce et le tirage de carte sont deux expériences séparées : on ne les combine pas.')
ex(4588,'Découverte - Deux couleurs avec des chances différentes','easy',r'''
Un sac contient 1 jeton rouge et 3 bleus, identiques au toucher. On les mélange et on en tire un seul sans regarder. On annonce sa couleur.

[IMAGE_1]

1. Quelles sont les issues de couleur ? Combien de jetons peuvent donner chacune ?
2. Le rouge et le bleu ont-ils la même chance ? Situer « tirer rouge » par rapport à une chance sur deux et le qualifier.
3. Sans enlever de jeton, combien de rouges faut-il ajouter pour que les deux couleurs aient la même chance ? Vérifier les nouveaux effectifs.
''',[
('Distinguer couleur et jeton','Deux couleurs observées peuvent regrouper des nombres différents de jetons.','Les issues de couleur sont rouge et bleu. Un jeton donne rouge, trois donnent bleu ; il y a quatre jetons en tout. Chaque jeton a la même chance, mais pas chaque couleur.','Rouge : 1 jeton ; bleu : 3 ; deux issues de couleur.'),
('Comparer les groupes','Compter les rouges et les non-rouges.','Il y a moins de rouges que de bleus : rouge est moins probable que bleu. Comme un seul jeton est rouge et trois ne le sont pas, tirer rouge a moins d’une chance sur deux ; c’est possible et peu probable.','Rouge est peu probable ; pas d’égalité des chances.'),
('Égaliser les deux effectifs','Le nombre de bleus reste trois.',r'Il faut passer d’un rouge à trois rouges : $3-1=2$ rouges à ajouter. Le sac contient alors trois rouges et trois bleus : chaque groupe a la même taille, donc chaque couleur a une chance sur deux.'+'\n\n[IMAGE_2]','Ajouter 2 rouges : 3 rouges et 3 bleus.')],['Rouge et bleu ; 1 jeton contre 3.','Rouge peu probable, moins d’une chance sur deux.','Ajouter 2 rouges.'],'Les deux mots « rouge ou bleu » ne rendent pas les deux couleurs aussi probables.')
ex(4590,'Entraînement - Compter les secteurs d’une roue','medium',r'''
Une roue équilibrée a huit secteurs de même taille : quatre portent P pour « perdu », trois B pour « bonbon » et un L pour « peluche ». Chaque secteur a la même chance d'être désigné par la flèche après rotation.

[IMAGE_1]

1. Quels sont les trois résultats annoncés au joueur ? Ont-ils tous la même chance ? Justifier.
2. Combien de secteurs donnent un lot ? Gagner un lot a-t-il moins, autant ou plus d'une chance sur deux ?
3. Quel lot est le plus probable entre bonbon et peluche ? La peluche est-elle impossible ?
''',[
('Compter avant de comparer','Les secteurs ont la même chance, les inscriptions regroupent des nombres différents de secteurs.','Les résultats annoncés sont perdu, bonbon, peluche. Quatre secteurs donnent perdu, trois bonbon et un peluche. Les trois résultats n’ont donc pas la même chance, même si les huit secteurs l’ont.','Trois résultats, avec des chances différentes.'),
('Réunir les secteurs gagnants','Bonbon et peluche sont deux façons de gagner un lot.',r'$3+1=4$ secteurs donnent un lot et quatre donnent perdu. Les deux groupes égaux donnent une chance sur deux de gagner.'+'\n\n[IMAGE_2]','4 secteurs gagnants ; une chance sur deux.'),
('Distinguer rare et impossible','Un secteur existant laisse une possibilité.','Bonbon a trois secteurs contre un pour peluche : bonbon est plus probable. La peluche reste possible, mais peu probable, puisqu’un secteur permet de l’obtenir.','Bonbon plus probable ; peluche possible, peu probable.')],['Perdu, bonbon, peluche ; chances différentes.','4 ; une chance sur deux.','Bonbon ; peluche possible et peu probable.'],'Ne pas confondre « huit secteurs de même chance » avec « trois inscriptions de même chance ».')
ex(4591,'Entraînement - Examiner gagner ou perdre','medium',r'''
Une tombola compte 500 billets, dont 10 gagnants. Les billets ont la même forme, sont bien mélangés et un seul est tiré au hasard.

[IMAGE_1]

1. Combien de billets sont perdants ? Quels sont les deux résultats si l'on annonce seulement gagner ou perdre ?
2. « Deux résultats, donc une chance sur deux », dit Jules. Corriger en comparant gagnants et perdants.
3. Classer « gagner », « perdre » et « tirer un billet gagnant ou perdant » : peu probable, probable ou certain. Gagner est-il impossible ?
''',[
('Séparer les deux groupes','Tous les billets sont gagnants ou perdants.',r'$500-10=490$ billets sont perdants. Les deux résultats annoncés sont gagner et perdre.','490 perdants ; gagner ou perdre.'),
('Vérifier les chances réelles','Les billets ont la même chance, mais les groupes n’ont pas la même taille.','Dix billets donnent gagner et quatre cent quatre-vingt-dix perdre. Il y a beaucoup moins de gagnants que de perdants : gagner a moins d’une chance sur deux. Jules compte les mots au lieu de compter les billets.'+'\n\n[IMAGE_2]','Pas une chance sur deux : gagner est beaucoup moins probable.'),
('Utiliser les mots justes','Un petit nombre de gagnants n’est pas zéro gagnant.','Gagner est peu probable mais possible. Perdre est probable sans être certain. Tirer un billet gagnant ou perdant est certain, car cela couvre tous les billets.','Gagner peu probable ; perdre probable ; l’un ou l’autre certain.')],['490 ; gagner ou perdre.','Non, 10 gagnants contre 490 perdants.','Peu probable ; probable ; certain. Gagner est possible.'],'Un évènement très peu probable reste possible si un billet permet de le réaliser.')
ex(4592,'Entraînement - Ranger quatre évènements sur un segment','medium',r'''
On lance un dé équilibré à six faces. On considère A : « obtenir 7 » ; B : « obtenir 6 » ; C : « obtenir un nombre pair » ; D : « obtenir un nombre de 1 à 6 ».

[IMAGE_1]

1. Lister les numéros qui réalisent chacun des quatre évènements.
2. Ranger ces évènements du moins probable au plus probable, puis placer leurs lettres sur le segment.
3. Pourquoi C se place-t-il au milieu et B à gauche du milieu, sans être tout à gauche ?
''',[
('Revenir aux six numéros','Une condition peut correspondre à aucune, une ou plusieurs faces.','A : aucun numéro. B : 6 seulement. C : 2, 4 et 6. D : 1, 2, 3, 4, 5 et 6. Les six faces ont la même chance.','Nombres de faces : A 0 ; B 1 ; C 3 ; D 6.'),
('Comparer les nombres de faces','Plus de faces favorables signifie plus de chances, car les faces sont de même chance.','Les groupes de zéro, une, trois et six faces se rangent dans cet ordre : A, B, C, D. A est impossible, D certain, C a une chance sur deux et B moins d’une chance sur deux.'+'\n\n[IMAGE_2]','Ordre A, B, C, D ; A à gauche, C au milieu, D à droite.'),
('Justifier les positions','Comparer les faces favorables à celles qui ne conviennent pas.','C a trois faces paires et trois impaires : une chance sur deux. B a une face favorable et cinq défavorables : moins d’une chance sur deux. B n’est pas impossible puisqu’obtenir 6 reste possible.','C au milieu ; B possible et peu probable, avant le milieu.')],['A aucun ; B 6 ; C 2,4,6 ; D 1 à 6.','A, B, C, D.','C : 3 contre 3 ; B : 1 contre 5.'],'L’extrémité gauche correspond à impossible, pas à tout évènement peu probable.')
ex(4593,'Problème - Construire un sac pour une chance donnée','hard',r'''
On dispose de six jetons identiques au toucher, encore sans couleur. Chacun doit devenir rouge ou vert. On les mélangera avant d'en tirer un sans regarder. La croix du segment indique la chance souhaitée pour « tirer vert ».

[IMAGE_1]

1. Que signifie la position de la croix ? Combien faut-il de jetons verts et rouges ?
2. Colorier les six jetons pour respecter cette chance et justifier avec les deux groupes. Plusieurs dispositions sont-elles possibles ?
3. On remplace ensuite un vert par un rouge. Tirer vert a-t-il encore une chance sur deux ? Situer la nouvelle chance par rapport au milieu.
''',[
('Lire la chance demandée','La croix est au milieu : autant de chances de tirer vert que de ne pas tirer vert.',r'Les non-verts sont les rouges. Les deux groupes doivent avoir le même nombre de jetons : $6\div2=3$. Il faut trois verts et trois rouges.','3 verts et 3 rouges.'),
('Produire une configuration','Le nombre de jetons de chaque couleur compte, pas leur ordre.','Colorier trois jetons en vert et les trois autres en rouge. Après mélange, chaque jeton a la même chance : trois donnent vert et trois non-vert, donc une chance sur deux. Toute disposition de ces trois verts et trois rouges convient.'+'\n\n[IMAGE_2]','Toute disposition avec 3 verts et 3 rouges convient.'),
('Modifier les effectifs','Un vert de moins donne un rouge de plus.',r'$3-1=2$ verts et $3+1=4$ rouges. Deux est inférieur à quatre : la chance de vert est maintenant à gauche du milieu, tout en restant possible.','2 verts, 4 rouges ; moins d’une chance sur deux pour vert.')],['Croix au milieu : 3 verts et 3 rouges.','Toute disposition de ces deux groupes convient.','2 verts et 4 rouges ; chance inférieure à une chance sur deux.'],'La position des jetons dans le dessin ne doit pas être utilisée pour choisir : le tirage se fait après mélange, sans regarder.')
ex(4595,'Problème - Observer une roue aux zones inégales','hard',r'''
Cette roue tourne sans favoriser une direction. Elle porte une grande zone bleue et une petite zone orange. La flèche désigne la couleur où elle s'arrête. On n'utilise aucune mesure d'angle.

[IMAGE_1]

1. Quelles sont les deux issues de couleur ? Les deux zones ont-elles la même taille ?
2. Quelle couleur est la plus probable ? La chance de bleu est-elle inférieure, égale ou supérieure à une chance sur deux ?
3. Nina dit : « Deux couleurs, donc autant de chances. » Que lui répondre ? Quelle modification de la roue rendrait les deux couleurs aussi probables ?
''',[
('Identifier les possibilités','Les deux couleurs sont possibles, mais la zone occupée compte.','Les issues de couleur sont bleu et orange. Le bleu occupe la grande partie du disque, l’orange la petite partie : les zones sont de tailles différentes.','Bleu et orange ; zones inégales.'),
('Comparer à la moitié de la roue','Une plus grande zone est plus souvent désignée quand la rotation ne favorise pas une direction.','Le bleu occupe plus de la moitié de la roue et l’orange moins de la moitié. Bleu est donc plus probable et a plus d’une chance sur deux, sans être certain.'+'\n\n[IMAGE_2]','Bleu plus probable ; plus d’une chance sur deux.'),
('Corriger le raisonnement','Deux résultats doivent aussi avoir des chances égales pour donner une chance sur deux chacun.','Nina compte les couleurs, sans comparer leurs zones. Pour une chance sur deux pour chaque couleur, partager la roue en deux demi-disques égaux, l’un bleu, l’autre orange, en gardant une rotation qui ne favorise pas une direction.','Deux zones de même taille, chacune une moitié de roue.')],['Bleu et orange ; zones inégales.','Bleu ; plus d’une chance sur deux.','Deux couleurs ne suffisent pas ; deux demi-disques égaux conviendraient.'],'On compare les tailles des zones : il ne suffit pas de compter leurs noms.')
ex(4594,'Problème - Distinguer possibilité et certitude','hard',r'''
Trois situations sont annoncées : demain, il pleuvra ou il ne pleuvra pas ; une pièce truquée favorise face tout en laissant pile possible ; une pièce équilibrée vient de donner pile trois fois de suite.

[IMAGE_1]

1. « Il pleuvra ou non : donc une chance sur deux », affirme Éva. Peut-on le déduire de ces seuls mots ?
2. Pour la pièce truquée, face est-il plus probable que pile ? Face est-il certain ? Que sait-on des deux issues ?
3. Avec la pièce équilibrée, Léo annonce que pile va forcément continuer ; Inès annonce que face doit forcément arriver. Peut-on garantir l'une de leurs prédictions ?
''',[
('Séparer deux issues et deux chances','Deux résultats possibles ne disent pas si leurs chances sont égales.','Non. Les mots « il pleuvra ou non » couvrent les deux possibilités mais ne donnent pas la météo ni leurs chances. On ne peut pas affirmer une chance sur deux avec ces seuls mots.','On ne peut pas le déduire.'),
('Lire exactement le renseignement donné','« Favorise » signifie plus probable ; « reste possible » empêche une certitude.','La pièce truquée favorise face, donc face est plus probable que pile. Mais pile reste possible : face n’est pas certain. Les deux issues n’ont pas la même chance ; aucun nombre exact n’est fourni.','Face plus probable mais pas certain ; pile reste possible.'),
('Conserver l’incertitude du lancer','Les trois résultats passés ne fixent pas le prochain.','Les deux prédictions sont injustifiées. Pour la pièce équilibrée, pile et face restent possibles et ont autant de chances au prochain lancer. Ni continuer la série ni la terminer n’est garanti.'+'\n\n[IMAGE_2]','Aucune prédiction certaine ; pile et face restent possibles.')],['Non, deux résultats ne prouvent pas l’égalité des chances.','Face plus probable, pas certain ; pile possible.','Aucune des deux certitudes n’est justifiée.'],'On peut connaître les issues d’une expérience sans pouvoir annoncer son résultat à l’avance.')
ex(4601,'Synthèse - Comparer quatre évènements d’un tirage','hard',r'''
Un sac contient 2 jetons rouges, 3 verts et 5 noirs, identiques au toucher. On mélange puis on tire un seul jeton sans regarder. On considère A : « rouge » ; B : « vert » ; C : « noir » ; D : « rouge, vert ou noir ».

[IMAGE_1]

1. Lister les issues de couleur, compter tous les jetons, puis indiquer combien de jetons réalisent chacun des quatre évènements.
2. Ranger A, B, C et D du moins probable au plus probable et les placer sur le segment. Lequel est certain ? Lequel a une chance sur deux ?
3. L'évènement « ne pas tirer noir » a-t-il la même chance que « tirer noir » ? Justifier. Le prochain tirage sera-t-il obligatoirement noir parce que cette couleur est la plus nombreuse ?
''',[
('Lister les couleurs et compter les groupes','Les issues observées sont les couleurs ; les dix jetons ont chacun la même chance.',r'Couleurs : rouge, vert, noir. $2+3+5=10$ jetons. A est réalisé par 2 jetons, B par 3, C par 5 et D par les 10 jetons.','Trois issues de couleur ; 10 jetons ; groupes 2, 3, 5, 10.'),
('Comparer dans un même sac','Les groupes favorables se comparent parce que chaque jeton a la même chance.','Deux, trois, cinq puis dix jetons donnent l’ordre A, B, C, D. D est certain car toutes les couleurs conviennent. C a une chance sur deux : cinq noirs et cinq non-noirs. A et B sont possibles mais avant le milieu.'+'\n\n[IMAGE_2]','Ordre A, B, C, D ; C au milieu ; D certain à droite.'),
('Regrouper le complément','Non-noir réunit rouge et vert.',r'$2+3=5$ non-noirs, autant que les cinq noirs : les deux évènements ont la même chance. Le noir est la couleur la plus nombreuse, mais rouge et vert restent possibles. Le prochain jeton n’est donc pas obligatoirement noir.','Même chance, une chance sur deux chacun ; noir non garanti.')],['Rouge, vert, noir ; 10 jetons ; 2, 3, 5, 10.','A, B, C, D ; D certain ; C une chance sur deux.','Oui : 5 non-noirs et 5 noirs ; prochain résultat non garanti.'],'Comparer une couleur à chaque autre couleur ne suffit pas pour conclure qu’elle dépasse toutes les autres couleurs réunies.')
doc('exercices.txt','\n\n===\n\n'.join(EX)+'\n\n===')
doc('exercices_retires.txt','''4596 — Variante numérique de tombola, regroupée dans 4591.
4597 — Troisième variante de dé, couverte par 4587 et 4592.
4598 — Variante de sac, remplacée par les travaux distincts 4588, 4593 et la synthèse 4601.
4599 — Variante de famille de cartes, regroupée dans 4589.
4600 — Variante de roue, regroupée dans 4590 ; les zones inégales sont travaillées dans 4595.
''')
s=(D.parent/'331_organiser-et-lire-des-donnees/331_capturer.mjs').read_text(encoding='utf8').replace("['4576', '4586']","['4587', '4601']")
(D/'332_capturer.mjs').write_text(s,encoding='utf8')
