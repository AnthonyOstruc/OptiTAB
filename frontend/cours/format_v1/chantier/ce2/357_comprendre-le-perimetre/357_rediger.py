"""Rédaction initiale unique ; ne pas relancer après relecture."""
from pathlib import Path
D=Path(__file__).resolve().parent
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_358.txt',r'''Titre: Comprendre le périmètre

<!-- optitab:1 -->
::: objectifs
- Reconnaître le périmètre comme la longueur de tout le contour.
- Déterminer un périmètre en réunissant les longueurs des côtés.
- Utiliser les côtés égaux d’un rectangle ou d’un carré.
- Comparer des contours au compas et résoudre un problème de clôture.
:::

## I. Faire un tour complet

Imagine une ficelle posée tout autour d’une figure, sans trou ni chevauchement. Sa longueur est le périmètre de la figure. Pour un polygone, le contour est constitué de segments : ses côtés.

[IMAGE_1]

::: methode Suivre le contour
On choisit un point de départ. On suit tous les côtés dans l’ordre, puis on revient au départ. Chaque côté est compté une seule fois. Pour le rectangle représenté, on rencontre 4 cm, puis 2 cm, puis encore 4 cm et 2 cm.
$$4+2+4+2=12.$$
Son périmètre est donc de 12 cm.
:::

[IMAGE_2]

::: attention Le contour, pas l’intérieur
Le périmètre est une longueur autour de la figure. On ne compte pas les carreaux à l’intérieur. On garde une unité de longueur : cm, mm ou m.
:::

## II. Mesurer les côtés utiles

Sur une figure tracée sur papier, on mesure chaque côté avec une règle. Puis on réunit toutes les longueurs dans la même unité. À l’écran, on utilise les longueurs indiquées : la taille affichée peut varier.

::: retenir Rectangle et carré
Dans un rectangle, les côtés opposés ont la même longueur : mesurer deux côtés voisins suffit. Dans un carré, les quatre côtés sont égaux : mesurer un seul côté suffit. Cela évite de répéter des mesures, mais il faut toujours compter tous les côtés.
:::

Un carré de côté 5 cm a quatre côtés de 5 cm :
$$5+5+5+5=20.$$
Son périmètre est de 20 cm.

[IMAGE_3]

## III. Comparer sans lire de nombres

On peut comparer deux périmètres avec un compas et une règle non graduée. Le compas permet de transporter une longueur sans la modifier.

::: methode Reporter les côtés bout à bout
1. Tracer deux demi-droites et choisir une origine sur chacune.
2. Ouvrir le compas de la longueur d’un premier côté.
3. Reporter cette longueur depuis l’origine, puis reporter les côtés suivants à la suite.
4. Faire de même pour l’autre polygone.
5. Comparer les longueurs totales, en plaçant les origines au même niveau.
:::

[IMAGE_4]

::: retenir Comparer les reports
Le report qui va le plus loin correspond au plus grand périmètre. Si les deux reports aboutissent au même niveau, les périmètres sont égaux. Les figures peuvent pourtant avoir des formes différentes.
:::

## IV. Garder la même unité

Un rectangle a deux côtés de 5 cm et deux côtés de 20 mm. On commence par échanger les centimètres contre des millimètres.

$$5\text{ cm}=50\text{ mm}.$$
$$50+20+50+20=140.$$

Le périmètre vaut 140 mm.

[IMAGE_5]

::: attention Ne pas oublier de côté
On ne réunit pas seulement deux côtés voisins du rectangle. Il reste encore deux côtés pour revenir au point de départ.
:::

## V. Résoudre une situation concrète

Pour entourer complètement un jardin, on cherche d’abord son périmètre. Si une partie reste ouverte pour un passage, on retire ensuite la longueur de cette ouverture. On vérifie que clôture et ouverture redonnent ensemble tout le contour.

::: retenir Pour réussir
Repérer tous les côtés. Mesurer ceux dont on a besoin ou lire les longueurs données. Les exprimer dans la même unité. Les réunir une seule fois chacun. Répondre avec une unité de longueur, puis vérifier le tour complet.
:::
''')
write('fiche_296.txt',r'''Titre: Comprendre le périmètre

<!-- optitab:1 -->
::: definition
Le périmètre est la longueur du contour d’une figure. Pour un polygone, on réunit les longueurs de tous les côtés.
:::

[IMAGE_1]

::: methode Calculer
Choisir un départ. Faire un tour complet. Compter chaque côté une seule fois, avec la même unité. Pour le rectangle illustré : $4+2+4+2=12$. Son périmètre est de 12 cm.
:::

::: retenir Utiliser les côtés égaux
Rectangle : les côtés opposés sont égaux. Carré : les quatre côtés sont égaux. On peut éviter certaines mesures, mais on ne peut pas oublier de côtés.
:::

::: methode Comparer au compas
Reporter les côtés de chaque polygone bout à bout sur une demi-droite. Comparer les deux reports en alignant leurs origines. Le plus long donne le plus grand périmètre.
:::

::: attention
Ne pas compter l’intérieur. Ne pas mélanger cm et mm. Pour une clôture avec une ouverture, calculer le contour entier, puis retirer l’ouverture. Une figure à l’écran se lit avec ses cotes ; les mesures réelles se font sur papier.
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

ex(4824,'Découverte - Faire tout le tour d’un rectangle',
'Le dessin représente un rectangle. Deux côtés voisins mesurent 6 cm et 3 cm. Les longueurs écrites sont à lire ; on ne mesure pas l’écran.',
['Donner les longueurs des deux autres côtés en expliquant la propriété utilisée.', 'Déterminer le périmètre en suivant les quatre côtés dans l’ordre.', 'Sur ta feuille, tracer ce rectangle avec une règle et une équerre. Mesurer ses côtés pour vérifier le périmètre.'],[
('Compléter les côtés opposés','Utiliser les propriétés du rectangle.','Le côté opposé à celui de 6 cm mesure aussi 6 cm. Le côté opposé à celui de 3 cm mesure aussi 3 cm.', 'Les deux autres côtés mesurent 6 cm et 3 cm.', '6 cm et 3 cm.'),
('Réunir les quatre longueurs','Partir d’un sommet et revenir à ce sommet.','On parcourt 6 cm, 3 cm, 6 cm puis 3 cm. On calcule $6+3+6+3=18$.'+'\n\n[IMAGE_2]', 'Le périmètre est de 18 cm.', '18 cm.'),
('Contrôler sur papier','Vérifier les angles droits et mesurer le contour tracé.','On trace deux côtés voisins de 6 cm et 3 cm, puis on complète le rectangle avec l’équerre. Les mesures doivent redonner deux côtés de 6 cm et deux de 3 cm. Leur somme doit être proche de 18 cm ; si l’écart est important, on vérifie le tracé et le placement du zéro.', 'Le rectangle correctement construit a un périmètre de 18 cm.', 'Vérifier 6 cm, 3 cm, 6 cm et 3 cm : 18 cm.')
], 'Deux mesures suffisent à connaître les côtés du rectangle, mais quatre côtés sont à compter.', 'easy')

ex(4825,'Entraînement - Parcourir un triangle',
'Un triangle a trois côtés de 4 cm, 5 cm et 6 cm. Une petite voiture en suit le contour.',
['Indiquer les longueurs parcourues pour faire un tour complet, sans en oublier.', 'Calculer la longueur d’un tour.', 'Quelle longueur la voiture parcourt-elle en faisant deux tours complets ?'],[
('Repérer les trois côtés','Suivre le contour jusqu’au retour au départ.','Un tour passe par les trois côtés : 4 cm, 5 cm et 6 cm. Le trajet ne traverse pas l’intérieur du triangle.', 'Il faut compter les trois côtés une fois chacun.', '4 cm, 5 cm et 6 cm.'),
('Calculer un tour','Réunir les longueurs qui forment le contour.','Les longueurs sont en centimètres. On calcule $4+5+6=15$.'+'\n\n[IMAGE_2]', 'Le périmètre du triangle est de 15 cm.', '15 cm.'),
('Parcourir deux tours','Ajouter deux fois la longueur d’un tour.','Un tour mesure 15 cm. Deux tours donnent $15+15=30$ cm.', 'La voiture parcourt 30 cm en deux tours.', '30 cm.')
], 'Un côté ne peut pas être remplacé par un raccourci à l’intérieur de la figure.')

ex(4826,'Entraînement - Utiliser les quatre côtés égaux d’un carré',
'Un carré a un côté de 7 cm. Une seule longueur est écrite sur le dessin.',
['Donner la longueur de chacun des trois autres côtés.', 'Déterminer le périmètre avec une somme qui raconte le tour complet.', 'Expliquer pourquoi une seule mesure suffit pour connaître ce périmètre.'],[
('Compléter les côtés','Un carré possède quatre côtés de même longueur.','Le côté connu mesure 7 cm. Chacun des trois autres mesure donc aussi 7 cm.', 'Les quatre côtés mesurent 7 cm chacun.', '7 cm pour chacun des trois autres côtés.'),
('Faire un tour complet','Compter les quatre côtés égaux.','On réunit $7+7+7+7=28$ cm.'+'\n\n[IMAGE_2]', 'Le périmètre du carré est de 28 cm.', '28 cm.'),
('Expliquer l’économie de mesures','Distinguer mesurer un côté et compter les côtés.','Comme les quatre côtés sont égaux, la mesure de l’un donne la mesure des trois autres. On n’a pas besoin de les mesurer à nouveau ; on doit tout de même compter les quatre longueurs.', 'Une mesure suffit, mais quatre côtés forment le contour.', 'Tous les côtés sont égaux ; il faut les compter tous les quatre.')
], 'Une seule mesure utile ne signifie pas qu’un seul côté forme le périmètre.')

ex(4827,'Entraînement - Comparer deux contours au compas',
'Reproduis les deux polygones sur du papier quadrillé, avec des carreaux de 1 cm de côté. Le triangle A occupe un rectangle de quatre carreaux sur trois ; le carré B a trois carreaux de côté. On veut comparer leurs périmètres sans lire de mesure sur une règle graduée.',
['Reproduire les deux figures et préparer deux demi-droites avec des origines alignées.', 'Avec un compas, reporter bout à bout tous les côtés de A, puis tous les côtés de B sur l’autre demi-droite.', 'Comparer les deux reports. Que peut-on conclure sur les périmètres ?'],[
('Préparer les figures et les origines','Respecter les carreaux et utiliser une règle non graduée pour les traits.','On place les sommets sur les intersections du quadrillage comme sur le modèle. On trace les deux demi-droites, avec leurs origines au même niveau, pour pouvoir comparer les longueurs reportées.', 'Les deux reports partiront au même niveau.', 'Reproduire les figures ; aligner les origines.'),
('Transporter les côtés','Conserver l’ouverture du compas pendant chaque report.','Pour A, on prend successivement les trois longueurs de côtés et on les reporte à la suite. Pour B, on reporte les quatre côtés, sans trou ni chevauchement. Les arcs du corrigé montrent les arrivées successives.'+'\n\n[IMAGE_2]', 'Chaque report représente la longueur de tout un contour.', 'Trois reports pour A et quatre pour B.'),
('Comparer les arrivées','Comparer les longueurs depuis les mêmes origines.','Les deux reports aboutissent au même niveau. Les longueurs de contour sont donc égales, même si le triangle et le carré n’ont pas la même forme.', 'A et B ont le même périmètre.', 'Les périmètres sont égaux.')
], 'Il faut comparer les reports depuis leurs origines, et non depuis des points de départ décalés.')

ex(4828,'Entraînement - Réunir des côtés exprimés dans deux unités',
'Un rectangle a deux côtés de 8 cm et deux côtés de 25 mm. On demande son périmètre en millimètres.',
['Choisir l’unité commune et transformer les deux longueurs écrites en centimètres.', 'Calculer le périmètre en suivant les quatre côtés.', 'Donner aussi ce périmètre en centimètres, sans écrire de nombre à virgule.'],[
('Préparer les mêmes unités','Échanger chaque centimètre contre dix millimètres.',r'$8\text{ cm}=80\text{ mm}$. Les deux côtés de 8 cm mesurent chacun 80 mm. Les deux autres côtés restent à 25 mm.', 'On utilise deux longueurs de 80 mm et deux de 25 mm.', '80 mm, 25 mm, 80 mm et 25 mm.'),
('Réunir les quatre côtés','Ne pas oublier les côtés opposés.','On calcule $80+25+80+25=210$.'+'\n\n[IMAGE_2]', 'Le périmètre est de 210 mm.', '210 mm.'),
('Regrouper les millimètres','Dix millimètres forment un centimètre.',r'$210\text{ mm}=21\text{ cm}$, car 21 groupes de 10 mm donnent $21\times10=210$ mm.', 'Le périmètre est aussi de 21 cm.', '21 cm.')
], 'On ne peut pas additionner directement 8 et 25 comme si les unités étaient identiques.')

ex(4829,'Entraînement - Même périmètre et formes différentes',
'Un rectangle mesure 6 cm sur 4 cm. Un carré a des côtés de 5 cm. On cherche si leurs contours ont la même longueur.',
['Calculer le périmètre du rectangle en comptant les quatre côtés.', 'Calculer celui du carré.', 'Comparer les deux périmètres. Est-ce que cela rend les deux figures identiques ? Expliquer.'],[
('Suivre le rectangle','Utiliser les côtés opposés égaux.','Les quatre côtés mesurent 6 cm, 4 cm, 6 cm et 4 cm. On calcule $6+4+6+4=20$.', 'Le rectangle a un périmètre de 20 cm.', '20 cm.'),
('Suivre le carré','Compter les quatre côtés de 5 cm.','On calcule $5+5+5+5=20$.'+'\n\n[IMAGE_2]', 'Le carré a aussi un périmètre de 20 cm.', '20 cm.'),
('Interpréter l’égalité','Comparer les longueurs des contours et les formes.','Les périmètres sont égaux. Pourtant, le rectangle a des côtés de deux longueurs différentes, tandis que les quatre côtés du carré mesurent 5 cm. Une même longueur de contour ne fixe donc pas une seule forme.', 'Les périmètres sont égaux, mais les figures sont différentes.', 'Même périmètre de 20 cm ; figures différentes.')
], 'Deux contours de même longueur ne donnent pas forcément la même figure.')

ex(4830,'Problème - Clôturer un jardin avec une ouverture',
'Un jardin rectangulaire mesure 12 m sur 8 m. On laisse une ouverture de 2 m pour un passage. Le trait pointillé représente cette ouverture.',
['Déterminer la longueur du contour entier du jardin.', 'Calculer la longueur de clôture à installer.', 'Vérifier que la clôture et l’ouverture redonnent tout le contour.'],[
('Faire le tour complet','Compter les quatre côtés avant de tenir compte du passage.','Le contour mesure $12+8+12+8=40$ m.', 'Le périmètre du jardin est de 40 m.', '40 m.'),
('Retirer l’ouverture','Cette partie du contour ne reçoit pas de clôture.','On retire les 2 m de passage : $40-2=38$ m.'+'\n\n[IMAGE_2]', 'Il faut installer 38 m de clôture.', '38 m.'),
('Vérifier le partage du contour','Réunir la clôture et le passage.','La longueur de clôture et celle de l’ouverture donnent $38+2=40$ m. On retrouve le périmètre entier.', 'La vérification retrouve les 40 m du contour.', '38 + 2 = 40 m.')
], 'Le périmètre est celui du jardin entier ; la longueur de clôture est plus petite à cause de l’ouverture.')

ex(4831,'Problème - Construire deux contours de seize centimètres',
'Sur du papier quadrillé à carreaux de 1 cm, on veut tracer un carré et un rectangle qui n’est pas un carré. Chaque figure doit avoir un périmètre de 16 cm. Utilise une règle et une équerre.',
['Chercher la longueur du côté du carré et vérifier le tour complet.', 'Proposer deux longueurs différentes pour les côtés voisins du rectangle. Vérifier le périmètre.', 'Tracer les deux figures sur ta feuille, puis mesurer leurs côtés pour contrôler les deux périmètres.'],[
('Partager le contour du carré','Répartir les 16 cm entre quatre côtés égaux.','Quatre côtés de 4 cm donnent $4+4+4+4=16$ cm. Le côté du carré mesure donc 4 cm.', 'Le carré a des côtés de 4 cm.', '4 cm.'),
('Chercher un rectangle différent du carré','Choisir deux côtés voisins, puis compter leurs côtés opposés.','On peut choisir 5 cm et 3 cm : $5+3+5+3=16$ cm. D’autres réponses sont possibles, par exemple 6 cm et 2 cm ou 7 cm et 1 cm. Les deux longueurs voisines doivent être différentes.', 'Un exemple convient avec 5 cm sur 3 cm.', 'Exemple : 5 cm et 3 cm.'),
('Construire et mesurer','Respecter les carreaux, les angles droits et les longueurs choisies.','On trace le carré de côté 4 cm et, par exemple, le rectangle de 5 cm sur 3 cm. On vérifie les angles avec l’équerre et on mesure les quatre côtés de chaque figure. Les deux sommes doivent redonner 16 cm ; sinon, on reprend les mesures et le tracé.'+'\n\n[IMAGE_2]', 'Les deux contours correctement construits mesurent chacun 16 cm.', 'Carré de 4 cm de côté et, par exemple, rectangle de 5 cm sur 3 cm.')
], 'Il faut vérifier tous les côtés ; choisir seulement deux nombres dont la somme vaut 16 ne suffit pas.')

ex(4832,'Synthèse - Réparer un tour de rectangle incomplet',
'Un rectangle mesure 5 cm sur 2 cm. Noé calcule 5 + 2 et annonce un périmètre de 7 cm. Les deux côtés qu’il a comptés sont épaissis sur le dessin.',
['Expliquer pourquoi son parcours ne fait pas tout le tour.', 'Corriger le calcul et donner le bon périmètre.', 'Recommencer depuis un autre sommet : le périmètre change-t-il ? Justifier.'],[
('Repérer les côtés oubliés','Suivre le chemin jusqu’au retour au départ.','Noé n’a compté que deux côtés voisins. Pour revenir au départ en suivant le contour, il manque encore les deux côtés opposés, de 5 cm et de 2 cm.', 'Il manque deux côtés au parcours de Noé.', 'Il a oublié un côté de 5 cm et un de 2 cm.'),
('Refaire le tour complet','Compter chacun des quatre côtés une seule fois.','Le bon calcul est $5+2+5+2=14$ cm.'+'\n\n[IMAGE_2]', 'Le périmètre est de 14 cm.', '14 cm.'),
('Changer le départ','Garder les mêmes côtés, simplement lus dans un autre ordre.','En partant du sommet voisin, on peut lire $2+5+2+5=14$ cm. On parcourt encore tout le contour une seule fois. Le choix du départ ne modifie pas la longueur totale.', 'Le périmètre reste de 14 cm.', 'Non : le tour complet mesure toujours 14 cm.')
], 'Le retour au point de départ est indispensable pour faire tout le contour.', 'hard')

write('exercices.txt','\n'.join(EX))
write('exercices_retires.txt','')
print('357 : cours, fiche, neuf exercices et 27 questions rédigés.')
