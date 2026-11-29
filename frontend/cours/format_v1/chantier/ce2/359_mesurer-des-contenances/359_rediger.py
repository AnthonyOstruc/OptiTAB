"""Rédaction initiale unique ; les fichiers finaux relus font foi."""
from pathlib import Path
D=Path(__file__).resolve().parent
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_360.txt',r'''Titre: Mesurer des contenances

<!-- optitab:1 -->
::: objectifs
- Comparer ce que des récipients peuvent contenir.
- Mesurer avec un récipient gradué ou un même verre étalon.
- Utiliser les litres, décilitres et centilitres.
- Estimer une contenance et vérifier par une mesure.
:::

## I. Ce qu’un récipient peut contenir

La contenance indique la quantité maximale de liquide qu’un récipient peut contenir. Un grand arrosoir peut contenir beaucoup plus d’eau qu’un petit verre.

[IMAGE_1]

::: attention Ne pas confondre
La quantité d’eau présente peut être plus petite que la contenance du récipient. Une bouteille à moitié remplie peut encore recevoir du liquide.
:::

Deux formes proches peuvent être trompeuses : le récipient le plus haut n’a pas toujours la plus grande contenance. Pour vérifier, on peut transvaser ou mesurer.

## II. Les unités et leurs relations

Le litre est noté L. On utilise aussi le décilitre, noté dL, et le centilitre, noté cL.

::: propriete
$$1\text{ L}=10\text{ dL}.$$
$$1\text{ L}=100\text{ cL}.$$
$$1\text{ dL}=10\text{ cL}.$$
:::

[IMAGE_2]

::: methode Échanger puis réunir
Pour exprimer 2 L et 35 cL en centilitres :
$$2\text{ L}=200\text{ cL}.$$
$$200+35=235.$$
Cela donne 235 cL. Pour faire le chemin inverse, on regroupe les centilitres par centaines.
:::

## III. Lire un récipient gradué

On place le récipient sur une surface horizontale. On lit le niveau du liquide en regardant les graduations à sa hauteur. Ici, les repères augmentent de 20 cL en 20 cL.

[IMAGE_3]

::: methode Compter les intervalles
Depuis zéro, on compte quatre intervalles de 20 cL jusqu’au niveau de l’eau :
$$20+20+20+20=80.$$
Le récipient contient 80 cL d’eau.
:::

[IMAGE_4]

::: retenir Lire ce qui est mesuré
Le niveau indique la quantité d’eau présente. Si le récipient n’est pas plein, cette quantité ne donne pas sa contenance maximale.
:::

## IV. Mesurer avec un même verre étalon

Un verre dont on connaît la contenance peut servir d’étalon. On le remplit toujours jusqu’au même repère, puis on compte les versements.

[IMAGE_5]

::: exemple Cinq verres de 20 cL
Une bouteille est remplie exactement avec cinq verres de 20 cL. Sa contenance est donc :
$$5\times20=100.$$
Cela fait 100 cL, soit 1 L.
:::

::: attention Garder le même étalon
On ne mélange pas des verres de tailles différentes. On les remplit de la même façon à chaque versement et on compte chaque verre une seule fois.
:::

## V. Comparer par transvasement

On remplit un premier récipient jusqu’à sa limite de remplissage, puis on verse toute l’eau dans un second récipient vide. S’il reste de la place dans le second, sa contenance est plus grande. Si l’eau déborde, elle est plus petite. Si le second est rempli exactement, les contenances sont égales.

[IMAGE_6]

::: retenir Observer l’expérience
Dans le premier test, A pleine ne remplit pas C : C peut contenir davantage que A. Dans le second, C pleine ne remplit pas B : B peut contenir davantage que C. On peut donc ranger les contenances de A, C puis B.
:::

## VI. Estimer puis vérifier

Pour estimer une contenance, on prend un repère connu, par exemple un verre de 20 cL ou une bouteille de 1 L. On propose une valeur approximative avec une unité. On mesure ensuite avec un récipient gradué ou en comptant des verres étalons pour vérifier.

::: retenir Pour réussir
Préciser si l’on cherche l’eau présente ou la contenance maximale. Choisir L, dL ou cL. Utiliser un même étalon, des graduations ou un transvasement. Pour comparer ou calculer, exprimer les quantités dans la même unité.
:::
''')
write('fiche_298.txt',r'''Titre: Mesurer des contenances

<!-- optitab:1 -->
::: definition
La contenance est la quantité maximale de liquide qu’un récipient peut contenir. L’eau présente ne remplit pas forcément tout le récipient.
:::

[IMAGE_1]

::: propriete
$$1\text{ L}=10\text{ dL}.$$
$$1\text{ L}=100\text{ cL}.$$
$$1\text{ dL}=10\text{ cL}.$$
:::

::: methode Mesurer
Avec un récipient gradué : lire le niveau et l’unité. Avec un verre étalon : utiliser toujours le même verre, rempli au même repère, et compter les versements.
:::

::: methode Comparer par transvasement
Verser tout le contenu d’un récipient plein dans un autre vide. De la place reste : le second peut contenir davantage. Il déborde : sa contenance est plus petite. Il se remplit exactement : les contenances sont égales.
:::

::: retenir Estimer
Utiliser un repère connu, proposer une valeur approximative, puis mesurer pour vérifier. Avant de calculer ou de comparer des valeurs, choisir une unité commune.
:::

::: attention
La hauteur seule ne suffit pas. Ne pas confondre quantité d’eau présente et contenance maximale. Garder les mêmes repères de remplissage pendant une expérience.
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

ex(4842,'Découverte - Reconstituer un litre avec des petits verres',
'Un petit verre étalon contient 10 cL lorsqu’il est rempli jusqu’à son repère. On cherche combien de ces verres donnent 1 L.',
['Déterminer le nombre de verres de 10 cL nécessaires pour obtenir 1 L.', 'Exprimer 4 L en centilitres.', 'Exprimer 6 dL en centilitres, puis 2 L en décilitres.'],[
('Reconstituer le litre','Utiliser cent centilitres pour un litre.',r'$1\text{ L}=100\text{ cL}$. Dix verres de 10 cL donnent $10\times10=100$ cL.'+'\n\n[IMAGE_2]', 'Il faut dix verres étalons.', '10 verres de 10 cL.'),
('Échanger des litres','Compter cent centilitres pour chaque litre.',r'$4\times100=400$, donc $4\text{ L}=400\text{ cL}$.', '4 L valent 400 cL.', '400 cL.'),
('Utiliser les décilitres','Distinguer les deux relations connues.',r'$1\text{ dL}=10\text{ cL}$, donc $6\text{ dL}=60\text{ cL}$. Puis $1\text{ L}=10\text{ dL}$, donc $2\text{ L}=20\text{ dL}$.', '6 dL valent 60 cL ; 2 L valent 20 dL.', '60 cL ; 20 dL.')
], 'Chaque verre doit être rempli jusqu’au même repère.', 'easy')

ex(4843,'Entraînement - Lire l’eau présente dans deux récipients',
'Les deux récipients sont gradués en centilitres. Les repères augmentent de 20 cL à chaque intervalle. On lit les niveaux du dessin, sans mesurer l’écran.',
['Lire la quantité d’eau présente dans A.', 'Lire la quantité d’eau présente dans B.', 'Ces deux lectures donnent-elles la contenance maximale de chaque récipient ? Justifier avec le dessin.'],[
('Lire le niveau de A','Repérer le trait atteint par l’eau.',r'Le niveau de A atteint le repère 100. On peut aussi compter cinq intervalles de 20 cL : $5\times20=100$ cL.', 'A contient 100 cL d’eau.', '100 cL.'),
('Lire le niveau de B','Utiliser la même unité et le même pas de graduation.',r'Le niveau de B atteint le repère 60. Trois intervalles de 20 cL donnent $3\times20=60$ cL.'+'\n\n[IMAGE_2]', 'B contient 60 cL d’eau.', '60 cL.'),
('Distinguer quantité et contenance','Observer l’espace qui reste au-dessus du liquide.','A et B ne sont pas remplis jusqu’en haut. Les lectures donnent l’eau présente, pas la quantité maximale qu’ils peuvent contenir.', 'Non : les deux récipients pourraient encore recevoir de l’eau.', 'Non ; on a lu les quantités d’eau présentes.')
], 'Une graduation atteinte par l’eau n’est pas forcément la contenance maximale du récipient.')

ex(4844,'Entraînement - Regrouper 780 centilitres',
'Une quantité d’eau est de 780 cL. On veut la décrire avec des litres puis des décilitres, sans changer la quantité.',
['Exprimer 780 cL en litres et centilitres.', 'Exprimer les centilitres restants en décilitres pour donner une autre écriture.', 'Vérifier en revenant aux centilitres.'],[
('Former des litres','Regrouper les centilitres par centaines.',r'$780=700+80$. Comme $700\text{ cL}=7\text{ L}$, on obtient 7 L et 80 cL.', '780 cL correspondent à 7 L et 80 cL.', '7 L et 80 cL.'),
('Former des décilitres','Regrouper le reste par groupes de dix centilitres.',r'$80\text{ cL}=8\text{ dL}$. On peut donc aussi écrire 7 L et 8 dL.'+'\n\n[IMAGE_2]', 'La quantité est aussi de 7 L et 8 dL.', '7 L et 8 dL.'),
('Retrouver les centilitres','Échanger les grandes unités contre des centilitres.',r'$7\text{ L}=700\text{ cL}$ et $8\text{ dL}=80\text{ cL}$. On retrouve $700+80=780$ cL.', 'La vérification redonne 780 cL.', '700 + 80 = 780 cL.')
], 'Les 80 cL restants ne sont pas 80 dL : dix centilitres forment un décilitre.')

ex(4845,'Entraînement - Comparer des contenances avec une unité commune',
'Les étiquettes indiquent des contenances maximales. Pour chaque paire, choisir une unité commune puis comparer.',
['Comparer 1 L à 90 cL.', 'Comparer 3 dL à 35 cL.', 'Comparer 2 L et 5 cL à 250 cL.'],[
('Comparer en centilitres','Échanger le litre contre cent centilitres.',r'$1\text{ L}=100\text{ cL}$. Comme $100>90$, un litre est une contenance plus grande.', '1 L est plus grand que 90 cL.',r'$100\text{ cL}>90\text{ cL}$.'),
('Transformer les décilitres','Utiliser dix centilitres pour un décilitre.',r'$3\text{ dL}=30\text{ cL}$. Comme $30<35$, trois décilitres sont une contenance plus petite.', '3 dL sont plus petits que 35 cL.',r'$30\text{ cL}<35\text{ cL}$.'),
('Transformer la quantité composée','Échanger les litres, puis ajouter les centilitres.',r'$2\text{ L}=200\text{ cL}$, puis $200+5=205$ cL. Comme $205<250$, 2 L et 5 cL sont plus petits que 250 cL.'+'\n\n[IMAGE_2]', '2 L et 5 cL sont plus petits que 250 cL.',r'$205\text{ cL}<250\text{ cL}$.')
], 'On compare les contenances, pas les nombres isolés de leurs unités.')

ex(4846,'Entraînement - Ranger quatre récipients par contenance',
'Les contenances maximales sont indiquées sur les étiquettes : A, 75 cL ; B, 1 L ; C, 8 dL ; D, 2 L. Les étiquettes ne montrent pas les formes des récipients.',
['Exprimer les quatre contenances en centilitres.', 'Ranger les récipients de la plus petite à la plus grande contenance.', 'Les contenances de A et C sont-elles égales ? Calculer l’écart pour vérifier leur place dans le rangement.'],[
('Choisir les centilitres','Utiliser les relations avec le litre et le décilitre.',r'A vaut 75 cL. Pour B, $1\text{ L}=100\text{ cL}$. Pour C, $8\text{ dL}=80\text{ cL}$. Pour D, $2\text{ L}=200\text{ cL}$.', 'Les contenances sont 75 cL, 100 cL, 80 cL et 200 cL.', 'A : 75 cL ; B : 100 cL ; C : 80 cL ; D : 200 cL.'),
('Ranger les valeurs','Comparer les quatre nombres dans la même unité.',r'$75<80<100<200$.'+'\n\n[IMAGE_2]', 'L’ordre est A, C, B, D.', 'A, C, B, D.'),
('Vérifier les deux premières places','Comparer 75 cL et 80 cL.','Ces deux contenances ne sont pas égales. Leur écart est $80-75=5$ cL. C peut contenir 5 cL de plus que A.', 'A précède C, avec un écart de 5 cL.', 'Non ; C peut contenir 5 cL de plus.')
], 'Huit décilitres ne valent pas huit centilitres : il faut échanger l’unité avant de ranger.')

ex(4847,'Entraînement - Remplir des verres de vingt-cinq centilitres',
'On dispose de 1 L d’eau et de verres étalons de 25 cL. Chaque verre est rempli jusqu’au même repère.',
['Exprimer la quantité disponible en centilitres.', 'Combien de verres de 25 cL peut-on remplir exactement ? Expliquer.', 'Si l’on ne remplit que trois verres, quelle quantité d’eau reste-t-il ? Vérifier.'],[
('Préparer une unité commune','Échanger le litre contre cent centilitres.',r'$1\text{ L}=100\text{ cL}$.', 'On dispose de 100 cL d’eau.', '100 cL.'),
('Chercher le nombre de groupes','Compter des groupes de 25 cL.','Deux verres donnent $25+25=50$ cL. Quatre verres donnent $25+25+25+25=100$ cL. Toute l’eau est utilisée.'+'\n\n[IMAGE_2]', 'On peut remplir exactement quatre verres.', '4 verres.'),
('Chercher le reste après trois verres','Calculer la quantité versée, puis la retirer.','Trois verres contiennent $3\\times25=75$ cL. Il reste $100-75=25$ cL. On vérifie : $75+25=100$ cL.', 'Il reste 25 cL d’eau, soit un verre étalon.', '25 cL.')
], 'On ne compte un verre que lorsqu’il est rempli jusqu’au repère prévu.')

ex(4848,'Problème - Utiliser l’eau d’un arrosoir',
'Un arrosoir contient 3 L d’eau. On en utilise 125 cL pour arroser. On cherche la quantité d’eau restante.',
['Exprimer les 3 L d’eau en centilitres.', 'Calculer la quantité restante en centilitres.', 'Exprimer ce reste en litres et centilitres, puis vérifier en remettant la quantité utilisée.'],[
('Choisir une unité commune','Utiliser cent centilitres pour chaque litre.',r'$3\text{ L}=300\text{ cL}$.', 'Au départ, l’arrosoir contient 300 cL d’eau.', '300 cL.'),
('Retirer l’eau utilisée','Soustraire les centilitres utilisés aux centilitres de départ.','On calcule $300-125=175$ cL.'+'\n\n[IMAGE_2]', 'Il reste 175 cL d’eau.', '175 cL.'),
('Regrouper et vérifier','Former un litre, puis réunir le reste et l’eau utilisée.',r'$175=100+75$, donc 175 cL correspondent à 1 L et 75 cL. On vérifie : $175+125=300$ cL. On retrouve les 3 L de départ.', 'Il reste 1 L et 75 cL ; la vérification retrouve 3 L.', '1 L et 75 cL ; 175 + 125 = 300 cL.')
], 'On cherche l’eau qui reste, pas la quantité maximale que l’arrosoir pourrait contenir.')

ex(4849,'Problème - Choisir une valeur puis estimer une bouteille',
'Le guide présente un petit verre et un grand arrosoir. Pour l’activité finale, on utilise une vraie bouteille vide et un verre étalon de 20 cL.',
['Lequel du verre ou de l’arrosoir a la plus grande contenance ? Choisir ensuite la valeur plausible pour le verre : 20 cL ou 20 L.', 'Choisir la valeur plausible pour l’arrosoir : 10 cL ou 10 L. Expliquer.', 'Estimer la contenance de la bouteille avec le verre de 20 cL comme référence, puis vérifier en comptant les verres nécessaires pour la remplir exactement.'],[
('Comparer des tailles très différentes','Observer le petit verre et le grand arrosoir.','L’arrosoir peut contenir beaucoup plus d’eau que le verre. Un verre courant ne peut pas contenir 20 L : parmi les deux valeurs proposées, 20 cL est plausible.', 'L’arrosoir a la plus grande contenance ; on choisit 20 cL pour le verre.', 'Arrosoir ; 20 cL pour le verre.'),
('Choisir l’unité adaptée','Comparer l’arrosoir au petit verre.','Dix centilitres ne représentent que la moitié du verre étalon de 20 cL. C’est trop peu pour le grand arrosoir dessiné. Parmi les deux valeurs, 10 L est plausible.', 'On choisit 10 L.', '10 L.'),
('Estimer puis mesurer','Utiliser le même verre étalon pour compter les versements.','La réponse dépend de la bouteille. On propose d’abord un nombre de verres et une contenance approximative. Puis on remplit la bouteille en comptant les verres pleins. Par exemple, si cinq verres de 20 cL la remplissent exactement, sa contenance est $5\\times20=100$ cL, soit 1 L. Le corrigé illustre seulement cet exemple.'+'\n\n[IMAGE_2]', 'Une estimation cohérente et une mesure de contrôle sont attendues.', 'Réponse variable ; exemple : 5 verres de 20 cL donnent 100 cL, soit 1 L.')
], 'Pour comparer les versements, le verre étalon doit toujours être rempli au même repère.')

ex(4850,'Synthèse - Vérifier une affirmation sur la hauteur des bouteilles',
'Noé pense que la bouteille A, la plus haute, a la plus grande contenance. On remplit A puis on verse toute son eau dans C vide : C n’est pas pleine. On remplit ensuite C puis on verse toute son eau dans B vide : B n’est pas pleine.',
['Expliquer pourquoi on utilise une bouteille source pleine et une bouteille qui reçoit l’eau vide.', 'Comparer les contenances de A et C, puis celles de C et B, en s’appuyant sur les deux tests.', 'Ranger les trois contenances de la plus petite à la plus grande, puis répondre à Noé.'],[
('Préparer une comparaison fiable','Comparer ce que chaque bouteille peut contenir au maximum.','La bouteille source pleine apporte toute la quantité correspondant à sa contenance. La bouteille qui reçoit l’eau est vide : on ne mélange pas cette eau avec une quantité déjà présente. On verse toute l’eau pour comparer correctement.', 'Chaque test utilise une source pleine et un récipient vide.', 'Comparer toute la contenance de la source, sans eau déjà présente dans le récipient qui reçoit.'),
('Lire les deux observations','Observer l’espace restant après chaque transvasement.','L’eau de A pleine ne remplit pas C : C peut donc contenir plus que A. L’eau de C pleine ne remplit pas B : B peut donc contenir plus que C.'+'\n\n[IMAGE_2]', 'C a une plus grande contenance que A ; B a une plus grande contenance que C.', 'A est plus petite que C ; C est plus petite que B.'),
('Ranger et corriger l’affirmation','Relier les deux comparaisons.','De la plus petite à la plus grande contenance, l’ordre est A, C, B. A est la plus haute, mais c’est elle qui a la plus petite contenance dans ces tests. Noé ne peut donc pas décider seulement avec la hauteur.', 'La plus grande contenance est celle de B. L’affirmation de Noé est fausse.', 'A, C, B ; Noé a tort.')
], 'La hauteur seule ne donne pas la contenance : la forme et la largeur interviennent aussi.', 'hard')

write('exercices.txt','\n'.join(EX))
write('exercices_retires.txt','')
print('359 : cours, fiche, neuf exercices et 27 questions rédigés.')
