"""Rédaction initiale unique ; les fichiers finaux relus font ensuite foi."""
from pathlib import Path
D=Path(__file__).resolve().parent
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_359.txt',r'''Titre: Comparer des masses : g, kg et t

<!-- optitab:1 -->
::: objectifs
- Lire une balance et comparer des masses.
- Utiliser les grammes, kilogrammes et tonnes.
- Échanger et décomposer des unités pour comparer ou calculer.
- Choisir une unité et estimer la masse d’un objet.
:::

## I. Comparer avec une balance

Une balance permet de comparer des masses. Sur une balance à deux plateaux, le côté qui descend porte la plus grande masse. À l’équilibre, les deux côtés ont la même masse.

[IMAGE_1]

::: attention La taille ne suffit pas
Un gros objet peut être plus léger qu’un petit objet. On utilise une balance ou des masses connues ; on ne décide pas seulement d’après le dessin ou le volume de l’objet.
:::

## II. Déterminer une masse à l’équilibre

On place un objet d’un côté et des masses marquées de l’autre. La balance s’équilibre avec 500 g, 100 g et 50 g.

::: methode Réunir les masses marquées
L’objet a la même masse que toutes les masses de l’autre plateau réunies.
$$500+100+50=650.$$
La masse de l’objet est donc de 650 g.
:::

[IMAGE_2]

## III. Relier les unités

Le gramme, noté g, sert pour de petites masses. Le kilogramme, noté kg, convient par exemple à un paquet de farine ou à une personne. La tonne, notée t, est utile pour de grandes masses, comme celle d’un camion.

::: propriete Les relations à connaître
$$1\text{ kg}=1\,000\text{ g}.$$
$$1\text{ t}=1\,000\text{ kg}.$$
:::

[IMAGE_3]

::: methode Échanger puis réunir
Pour écrire 2 kg et 350 g en grammes :
$$2\text{ kg}=2\,000\text{ g}.$$
$$2\,000+350=2\,350.$$
La masse est donc de 2 350 g. On peut faire le chemin inverse en regroupant les grammes par milliers.
:::

## IV. Comparer et ranger avec une unité commune

On compare 2 kg et 350 g à 2 305 g.

::: methode Tout exprimer en grammes
La première masse vaut 2 350 g. On compare $2\,350>2\,305$. La première masse est donc plus grande. L’écart vaut $2\,350-2\,305=45$ g.
:::

[IMAGE_4]

Pour ranger plusieurs masses, on peut d’abord les écrire toutes dans la même unité, puis ranger leurs nombres. Avec une balance, on peut aussi comparer les objets deux à deux.

::: attention Garder la même masse
Changer l’unité ne change pas l’objet. Un kilogramme et mille grammes désignent la même masse, même si les nombres sont différents.
:::

## V. Choisir une unité et estimer

[IMAGE_5]

::: retenir Des références à construire
Une feuille de papier a une petite masse, de quelques grammes. Un paquet marqué 1 kg sert de repère pour une masse d’un kilogramme. Un véhicule peut avoir une masse de plusieurs tonnes. Les masses exactes dépendent des objets.
:::

::: methode Estimer puis vérifier
Prendre un objet de masse connue comme référence. Comparer l’objet étudié à cette référence et proposer une masse approximative avec une unité. Peser ensuite pour vérifier. Pour un dictionnaire, on peut se servir d’un paquet marqué 1 kg ; tous les dictionnaires n’ont pas la même masse.
:::

::: retenir Pour réussir
Lire la balance. Choisir g, kg ou t selon l’objet. Utiliser les relations connues pour échanger les unités. Comparer ou calculer dans une unité commune. Ne pas confondre estimation et pesée précise.
:::
''')
write('fiche_297.txt',r'''Titre: Comparer des masses : g, kg et t

<!-- optitab:1 -->
::: retenir Lire une balance
Le plateau le plus bas porte la plus grande masse. À l’équilibre, les deux côtés ont la même masse. Pour déterminer une masse inconnue, réunir les masses marquées qui l’équilibrent.
:::

[IMAGE_1]

::: propriete
$$1\text{ kg}=1\,000\text{ g}.$$
$$1\text{ t}=1\,000\text{ kg}.$$
:::

::: methode Comparer ou calculer
Exprimer les masses dans la même unité à l’aide de ces relations. Par exemple, 2 kg et 350 g donnent 2 350 g. Pour revenir aux kilogrammes et grammes, regrouper les grammes par milliers.
:::

::: retenir Choisir et estimer
g : petite masse, comme une feuille. kg : paquet de farine ou personne. t : grande masse, comme un camion. Utiliser une masse connue comme référence, proposer une estimation, puis peser pour vérifier.
:::

::: attention
La taille d’un objet ne donne pas sa masse. Ne pas comparer les nombres sans regarder les unités. Dans 1 kg et 8 g, les 8 g s’ajoutent à mille grammes.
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

ex(4833,'Découverte - Échanger un kilogramme contre des petites masses',
'On veut remplacer une masse de 1 kg par des masses identiques de 100 g. Le guide laisse le nombre de petites masses à chercher.',
['Combien de masses de 100 g faut-il pour obtenir 1 kg ? Expliquer.', 'Exprimer 3 kg en grammes en utilisant la relation connue.', 'Exprimer 5 t en kilogrammes et expliquer l’échange.'],[
('Reconstituer un kilogramme','Chercher combien de centaines de grammes font mille grammes.',r'$1\text{ kg}=1\,000\text{ g}$. Dix masses de 100 g donnent $10\times100=1\,000$ g.'+'\n\n[IMAGE_2]', 'Il faut dix masses de 100 g.', '10 masses de 100 g.'),
('Échanger trois kilogrammes','Compter mille grammes pour chaque kilogramme.',r'$3\times1\,000=3\,000$, donc $3\text{ kg}=3\,000\text{ g}$.', '3 kg valent 3 000 g.', '3 000 g.'),
('Échanger cinq tonnes','Compter mille kilogrammes pour chaque tonne.',r'$1\text{ t}=1\,000\text{ kg}$. Alors $5\times1\,000=5\,000$ et $5\text{ t}=5\,000\text{ kg}$.', '5 t valent 5 000 kg.', '5 000 kg.')
], 'Le nombre de petites masses augmente, mais leur masse totale doit rester la même.', 'easy')

ex(4834,'Entraînement - Décomposer des masses et garder le reste',
'Deux masses sont données : 6 450 g et 3 080 kg. On veut les exprimer avec une grande unité et le reste.',
['Écrire 6 450 g en kilogrammes et grammes.', 'Écrire 3 080 kg en tonnes et kilogrammes.', 'Vérifier les deux réponses en revenant aux unités de départ.'],[
('Regrouper les grammes','Former des groupes de mille grammes.',r'$6\,450=6\,000+450$. Les 6 000 g donnent 6 kg ; les 450 g restent des grammes.', '6 450 g correspondent à 6 kg et 450 g.', '6 kg et 450 g.'),
('Regrouper les kilogrammes','Former des groupes de mille kilogrammes.',r'$3\,080=3\,000+80$. Les 3 000 kg donnent 3 t ; il reste 80 kg.'+'\n\n[IMAGE_2]', '3 080 kg correspondent à 3 t et 80 kg.', '3 t et 80 kg.'),
('Retrouver les données','Échanger chaque grande unité contre mille petites unités.',r'On retrouve $6\,000+450=6\,450$ g, puis $3\,000+80=3\,080$ kg. Les restes n’ont pas été oubliés.', 'Les deux décompositions gardent la masse de départ.', '6 000 + 450 = 6 450 g ; 3 000 + 80 = 3 080 kg.')
], 'Le zéro de 3 080 est utile : il reste 80 kg, pas 800 kg.')

ex(4835,'Entraînement - Comparer deux chargements',
'On compare d’abord 2 kg et 75 g à 2 750 g. Puis on compare un chargement de 4 t à un autre de 3 980 kg.',
['Exprimer 2 kg et 75 g en grammes.', 'Comparer les deux premières masses avec le signe adapté.', 'Comparer les deux chargements en kilogrammes et déterminer l’écart entre eux.'],[
('Préparer la première masse','Transformer seulement les kilogrammes, puis ajouter les grammes.',r'$2\text{ kg}=2\,000\text{ g}$. On réunit $2\,000+75=2\,075$ g.', '2 kg et 75 g correspondent à 2 075 g.', '2 075 g.'),
('Comparer en grammes','Utiliser les deux nombres dans la même unité.',r'$2\,075<2\,750$. Donc 2 kg et 75 g sont plus légers que 2 750 g.', 'La première masse est plus petite.',r'$2\,075\text{ g}<2\,750\text{ g}$.'),
('Comparer en kilogrammes','Transformer les tonnes en kilogrammes.',r'$4\text{ t}=4\,000\text{ kg}$. On a $4\,000>3\,980$. L’écart vaut $4\,000-3\,980=20$ kg.'+'\n\n[IMAGE_2]', 'Le chargement de 4 t est plus lourd de 20 kg.', '4 t sont plus lourdes, de 20 kg.')
], 'Dans 2 kg et 75 g, il faut ajouter 75 à 2 000, pas déplacer les chiffres de 75.')

ex(4836,'Entraînement - Ranger quatre boîtes sans se fier à leur taille',
'Les étiquettes donnent les masses : A, 1 250 g ; B, 2 kg ; C, 950 g ; D, 1 kg et 50 g. Les dessins montrent des boîtes de tailles différentes.',
['Exprimer les quatre masses en grammes.', 'Ranger les boîtes de la plus légère à la plus lourde.', 'La plus grosse boîte dessinée est-elle forcément la plus lourde ? Justifier avec les données.'],[
('Choisir les grammes','Échanger les kilogrammes, en gardant les grammes ajoutés.',r'A vaut 1 250 g ; $2\text{ kg}=2\,000\text{ g}$ pour B ; C vaut 950 g. Pour D, $1\,000+50=1\,050$ g.', 'Les masses sont 1 250 g, 2 000 g, 950 g et 1 050 g.', 'A : 1 250 g ; B : 2 000 g ; C : 950 g ; D : 1 050 g.'),
('Ranger les nombres','Comparer toutes les masses dans la même unité.',r'On a $950<1\,050<1\,250<2\,000$.'+'\n\n[IMAGE_2]', 'L’ordre du plus léger au plus lourd est C, D, A, B.', 'C, D, A, B.'),
('Distinguer taille et masse','Lire les masses au lieu de juger seulement l’apparence.','La boîte C est dessinée plus grosse que les autres, mais sa masse n’est que de 950 g : c’est la plus légère. La taille seule ne permet donc pas de connaître la masse.', 'Non : la boîte C est la plus grosse sur le dessin, mais la plus légère.', 'Non ; il faut utiliser les masses ou une balance.')
], 'Le rangement se fait avec la masse, pas avec la hauteur ou la largeur des boîtes.')

ex(4837,'Problème - Choisir des unités et estimer un objet réel',
'On dispose d’une feuille de papier, d’un paquet marqué 1 kg et d’un dictionnaire. Les dessins sont des repères, pas des pesées. Pour la dernière question, utiliser un vrai dictionnaire.',
['Choisir une unité adaptée pour la masse d’une feuille de papier et pour celle d’un adulte : g, kg ou t. Expliquer.', 'Un petit camion peut-il avoir une masse de 3 g, de 3 kg ou de 3 t ? Choisir la valeur plausible.', 'Utiliser le paquet de 1 kg comme référence pour estimer la masse du dictionnaire, puis le peser pour vérifier.'],[
('Choisir selon l’objet','Utiliser une petite unité pour une petite masse.','Une feuille a une masse de quelques grammes : g est adapté. Pour un adulte, kg est adapté. La tonne serait une unité beaucoup trop grande pour ces deux objets.', 'On choisit g pour la feuille et kg pour l’adulte.', 'Feuille : g ; adulte : kg.'),
('Estimer une grande masse','Comparer avec des objets familiers.','Trois grammes sont une masse très petite ; trois kilogrammes correspondent seulement à quelques paquets de 1 kg. Pour un camion, parmi les trois valeurs proposées, 3 t est plausible.', 'On choisit 3 t.', '3 t.'),
('Faire une estimation puis une pesée','Prendre le paquet marqué 1 kg comme référence.','La réponse dépend du dictionnaire. S’il semble avoir une masse proche de celle du paquet, on peut estimer environ 1 kg. Il peut aussi être plus léger ou plus lourd. On le pèse ensuite et on compare avec son estimation. Le corrigé illustre seulement un exemple.'+'\n\n[IMAGE_2]', 'Une estimation cohérente avec une unité, puis une pesée de contrôle sont attendues.', 'Réponse variable ; exemple : environ 1 kg pour un dictionnaire proche du paquet de référence.')
], 'On ne donne pas une masse exacte à tous les dictionnaires à partir d’un simple dessin.')

ex(4838,'Entraînement - Lire une balance en équilibre',
'La balance est en équilibre. Un objet est seul à gauche. À droite, on a des masses marquées de 500 g, 200 g et 50 g.',
['Que permet d’affirmer l’équilibre de la balance ?', 'Déterminer la masse de l’objet en grammes.', 'Quelle masse faudrait-il ajouter à cet objet pour obtenir une masse totale de 1 kg ? Vérifier.'],[
('Lire l’équilibre','Comparer les deux plateaux.','Les plateaux sont au même niveau. La masse de l’objet est égale à la masse de toutes les masses marquées du plateau droit réunies.', 'Les deux plateaux portent la même masse.', 'Masse de l’objet = masse totale des trois masses marquées.'),
('Réunir les masses connues','Ajouter les masses exprimées en grammes.','On calcule $500+200+50=750$ g.'+'\n\n[IMAGE_2]', 'L’objet a une masse de 750 g.', '750 g.'),
('Compléter jusqu’au kilogramme','Utiliser mille grammes pour un kilogramme.',r'$1\text{ kg}=1\,000\text{ g}$. Il manque $1\,000-750=250$ g. La vérification donne $750+250=1\,000$ g.', 'Il faut ajouter une masse de 250 g.', '250 g.')
], 'L’équilibre porte sur la masse totale du plateau, pas sur le nombre d’objets posés.')

ex(4839,'Problème - Retirer du riz puis vérifier le reste',
'Un sac contient 2 kg de riz. On retire 650 g de riz. On cherche la masse de riz restante.',
['Exprimer les 2 kg de riz en grammes.', 'Calculer la masse de riz qui reste en grammes.', 'Écrire le reste en kilogrammes et grammes, puis vérifier en remettant le riz retiré.'],[
('Choisir une unité commune','Échanger les kilogrammes contre des grammes.',r'$2\text{ kg}=2\,000\text{ g}$.', 'Au départ, le sac contient 2 000 g de riz.', '2 000 g.'),
('Retirer la masse sortie','Soustraire les 650 g aux 2 000 g de départ.',r'$2\,000-650=1\,350$ g.'+'\n\n[IMAGE_2]', 'Il reste 1 350 g de riz.', '1 350 g.'),
('Regrouper et contrôler','Former un kilogramme, puis remettre la masse retirée.',r'$1\,350=1\,000+350$, donc il reste 1 kg et 350 g. On vérifie : $1\,350+650=2\,000$ g. On retrouve la masse initiale.', 'Il reste 1 kg et 350 g ; la vérification retrouve 2 kg.', '1 kg et 350 g ; 1 350 + 650 = 2 000 g.')
], 'On retire des grammes à une masse d’abord exprimée dans la même unité.')

ex(4840,'Problème - Réunir trois cartons identiques',
'Trois cartons ont chacun une masse de 750 g. On cherche leur masse totale.',
['Expliquer comment calculer la masse totale sans oublier de carton.', 'Calculer cette masse en grammes.', 'Exprimer le total en kilogrammes et grammes.'],[
('Choisir une procédure','Compter trois fois la même masse.','On peut additionner trois fois 750 g ou multiplier 750 par 3. Les trois cartons doivent être comptés une seule fois chacun.', 'On réunit trois masses de 750 g.', '750 + 750 + 750, ou trois fois 750.'),
('Calculer le total','Effectuer la multiplication ou l’addition répétée.',r'$3\times750=2\,250$ g. On peut vérifier avec $750+750+750=2\,250$ g.'+'\n\n[IMAGE_2]', 'Les trois cartons ont une masse totale de 2 250 g.', '2 250 g.'),
('Regrouper les grammes','Former les groupes de mille grammes.',r'$2\,250=2\,000+250$. Les 2 000 g forment 2 kg, avec un reste de 250 g.', 'La masse totale est de 2 kg et 250 g.', '2 kg et 250 g.')
], '750 g est la masse d’un seul carton, pas celle du groupe entier.')

ex(4841,'Synthèse - Comprendre la place des zéros dans une masse',
'Lina affirme que 1 kg et 8 g font 1 800 g. On veut corriger sa réponse et comprendre ce qui change avec 1 kg et 800 g.',
['Exprimer un kilogramme en grammes.', 'Donner la bonne masse en grammes pour 1 kg et 8 g, puis expliquer l’erreur de Lina.', 'Exprimer 1 kg et 800 g en grammes. Comparer les deux masses et calculer leur écart.'],[
('Échanger le kilogramme','Utiliser la relation connue.',r'$1\text{ kg}=1\,000\text{ g}$.', 'Un kilogramme vaut 1 000 g.', '1 000 g.'),
('Ajouter seulement huit grammes','Garder la valeur des unités de chaque nombre.',r'$1\,000+8=1\,008$ g. Les 8 g restent huit grammes ; ils ne deviennent pas huit cents grammes. Lina a donné à ces grammes une valeur trop grande.', '1 kg et 8 g correspondent à 1 008 g.', '1 008 g.'),
('Comparer les deux écritures composées','Exprimer les deux masses en grammes avant de comparer.',r'$1\,000+800=1\,800$ g. On a $1\,008<1\,800$. L’écart est $1\,800-1\,008=792$ g.'+'\n\n[IMAGE_2]', '1 kg et 800 g sont plus lourds de 792 g que 1 kg et 8 g.', '1 800 g ; écart de 792 g.')
], 'Les zéros conservent la place des chiffres : huit grammes ne valent pas huit cents grammes.', 'hard')

write('exercices.txt','\n'.join(EX))
write('exercices_retires.txt','')
print('358 : cours, fiche, neuf exercices et 27 questions rédigés.')
