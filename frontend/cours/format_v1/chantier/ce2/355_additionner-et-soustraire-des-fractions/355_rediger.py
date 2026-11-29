"""Rédaction initiale unique ; les fichiers finaux relus font ensuite foi."""
from pathlib import Path
D=Path(__file__).resolve().parent
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_356.txt',r'''Titre: Additionner et soustraire des fractions

<!-- optitab:1 -->
::: objectifs
- Réunir ou retirer des parts de même taille.
- Recouper les parts quand un dénominateur est un multiple de l’autre.
- Trouver ce qui manque pour obtenir une unité entière.
- Résoudre un problème de fractions et vérifier sa réponse.
:::

## I. Réunir des parts d’une même unité

On pose une moitié de bande et un quart de bande, bout à bout, sans les superposer. Les deux morceaux viennent de bandes unités de même longueur. Quelle portion de l’unité obtient-on ?

[IMAGE_1]

::: methode Donner la même taille aux parts
On coupe la moitié en deux quarts : $\dfrac{1}{2}=\dfrac{2}{4}$. Deux quarts et un quart donnent trois quarts :
$$\dfrac{1}{2}+\dfrac{1}{4}=\dfrac{2}{4}+\dfrac{1}{4}=\dfrac{3}{4}.$$
:::

[IMAGE_2]

::: retenir Le dénominateur donne la taille des parts
Quand on réunit des quarts, on obtient encore des quarts. On compte les parts réunies ; on ne change pas leur taille.
:::

## II. Additionner ou soustraire avec les mêmes parts

::: exemple Ajouter des huitièmes
Cinq huitièmes et deux huitièmes forment sept huitièmes :
$$\dfrac{5}{8}+\dfrac{2}{8}=\dfrac{7}{8}.$$
Le dénominateur reste 8, car on compte toujours des huitièmes.
:::

[IMAGE_3]

::: exemple Retirer des dixièmes
On possède sept dixièmes ; on en retire deux. Il en reste cinq :
$$\dfrac{7}{10}-\dfrac{2}{10}=\dfrac{5}{10}.$$
Cinq dixièmes représentent aussi une moitié : $\dfrac{5}{10}=\dfrac{1}{2}$.
:::

[IMAGE_4]

::: attention Même unité, mêmes parts
Pour réunir ou comparer des portions dessinées, les bandes entières doivent avoir la même longueur. On ne mélange pas des parts de tailles différentes sans les recouper.
:::

## III. Recouper avant de calculer

On veut retirer une moitié à trois quarts de la même unité. Une moitié vaut deux quarts.

::: methode Utiliser des quarts
On garde les trois quarts et on réécrit seulement la moitié :
$$\dfrac{3}{4}-\dfrac{1}{2}=\dfrac{3}{4}-\dfrac{2}{4}=\dfrac{1}{4}.$$
:::

[IMAGE_5]

::: retenir Garder la quantité en changeant le partage
Une moitié devient deux quarts, pas un quart. On recoupe chaque part et on recompte les petites parts obtenues. Le dessin permet de vérifier que la quantité n’a pas changé.
:::

## IV. Compléter jusqu’à l’unité et vérifier

Une unité partagée en six parts égales s’écrit $\dfrac{6}{6}=1$. Si cinq sixièmes sont déjà pris, il manque un sixième.

$$\dfrac{5}{6}+\dfrac{1}{6}=\dfrac{6}{6}=1.$$

[IMAGE_6]

::: methode Vérifier une soustraction
On peut réunir ce qui reste et ce qui a été retiré. On doit retrouver la quantité de départ. Par exemple, cinq dixièmes et deux dixièmes redonnent sept dixièmes :
$$\dfrac{5}{10}+\dfrac{2}{10}=\dfrac{7}{10}.$$
:::

::: attention Erreur fréquente
On n’ajoute pas les dénominateurs : leur rôle est de nommer la taille des parts. Une moitié et un quart ne deviennent pas des sixièmes. Il faut d’abord obtenir des parts de même taille.
:::

::: retenir Dans un problème
Repérer l’unité entière. Dessiner les portions connues. Chercher ce qui est réuni, retiré ou manquant. Calculer avec les mêmes parts, puis répondre avec une phrase et vérifier sur le dessin.
:::
''')
write('fiche_294.txt',r'''Titre: Additionner et soustraire des fractions

<!-- optitab:1 -->
::: methode Même dénominateur
Les parts ont la même taille. Additionner les nombres de parts prises pour les réunir ; les soustraire pour en retirer. Le dénominateur reste le même.
:::

::: exemple Réunir des huitièmes
$$\dfrac{5}{8}+\dfrac{2}{8}=\dfrac{7}{8}.$$
:::

[IMAGE_1]

::: methode Dénominateurs différents
Si un partage est plus fin que l’autre, recouper les grandes parts et recompter. Une moitié vaut deux quarts :
$$\dfrac{3}{4}-\dfrac{1}{2}=\dfrac{3}{4}-\dfrac{2}{4}=\dfrac{1}{4}.$$
:::

::: retenir L’unité entière
Toutes les parts prises donnent l’unité : $\dfrac{8}{8}=1$. Pour compléter cinq huitièmes jusqu’à l’unité, il manque trois huitièmes.
:::

::: attention Vérifier
Garder la même unité. Compter des parts de même taille. Ne pas additionner les dénominateurs. Après un retrait, réunir le reste et la portion retirée pour retrouver le départ.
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

ex(4806,'Découverte - Réunir des douzièmes',
r'On réunit deux morceaux de longueurs $\dfrac{3}{12}u$ et $\dfrac{5}{12}u$, sans les superposer. Les bandes entières représentent la même unité.',
['Nommer la taille des petites parts et dire combien on en réunit dans chaque morceau.', 'Calculer la longueur réunie en douzièmes d’unité.', 'Regrouper les douzièmes par paquets de quatre pour donner une autre écriture du résultat.'],[
('Nommer les parts','Lire le dénominateur avant de compter.',r'Chaque unité est partagée en douze parts égales. Une petite part est un douzième. Le premier morceau en contient trois ; le second en contient cinq.', 'On réunit trois douzièmes et cinq douzièmes.', 'Des douzièmes : trois parts et cinq parts.'),
('Réunir les morceaux','Compter des parts qui ont la même longueur.',r'On réunit 3 + 5 = 8 petites parts. Elles restent des douzièmes : $\dfrac{3}{12}+\dfrac{5}{12}=\dfrac{8}{12}$.'+'\n\n[IMAGE_2]',r'La longueur réunie est $\dfrac{8}{12}u$.',r'$\dfrac{8}{12}u$.'),
('Regrouper les parts','Faire des paquets de quatre douzièmes.',r'Dans l’unité, les douze petites parts forment trois paquets de quatre. Un paquet représente un tiers. Huit douzièmes donnent deux paquets, donc $\dfrac{8}{12}=\dfrac{2}{3}$.',r'La longueur est aussi $\dfrac{2}{3}u$.',r'$\dfrac{8}{12}=\dfrac{2}{3}$.')
], 'Réunir les morceaux ne change pas la taille de chaque douzième.', 'easy')

ex(4807,'Entraînement - Retirer puis vérifier en réunissant',
r'Une bande mesure $\dfrac{9}{10}u$. On coupe un morceau de $\dfrac{4}{10}u$. Les deux bandes du guide utilisent la même unité.',
['Calculer la longueur qui reste en dixièmes d’unité.', 'Vérifier le résultat en réunissant le reste et le morceau coupé.', 'Donner une autre écriture du reste avec une moitié.'],[
('Retirer des dixièmes','Enlever quatre parts parmi les neuf disponibles.',r'Il reste 9 − 4 = 5 parts. On garde des dixièmes : $\dfrac{9}{10}-\dfrac{4}{10}=\dfrac{5}{10}$.'+'\n\n[IMAGE_2]',r'Il reste $\dfrac{5}{10}u$.',r'$\dfrac{5}{10}u$.'),
('Retrouver le départ','Remettre le morceau retiré avec le reste.',r'Cinq dixièmes et quatre dixièmes redonnent neuf dixièmes : $\dfrac{5}{10}+\dfrac{4}{10}=\dfrac{9}{10}$. On retrouve bien la longueur initiale.', 'La vérification redonne neuf dixièmes d’unité.',r'$\dfrac{5}{10}+\dfrac{4}{10}=\dfrac{9}{10}$.'),
('Reconnaître la moitié','Partager les dix parts de l’unité en deux groupes égaux.',r'Chaque moitié contient cinq dixièmes : $\dfrac{5}{10}=\dfrac{1}{2}$.',r'Le reste mesure une demi-unité.',r'$\dfrac{1}{2}u$.')
], 'On retire des parts, sans transformer les dixièmes en une autre taille de parts.')

ex(4808,'Entraînement - Transformer les tiers en sixièmes',
r'On veut calculer $\dfrac{1}{3}+\dfrac{1}{6}$, puis $\dfrac{5}{6}-\dfrac{1}{3}$. Chaque bande représente la même unité.',
['Expliquer comment écrire un tiers avec des sixièmes.', 'Calculer l’addition et donner aussi le résultat sous forme d’une moitié.', 'Calculer la soustraction avec le même partage et comparer les deux résultats.'],[
('Recouper le tiers','Partager chaque tiers en deux parts égales.',r'Un tiers contient deux sixièmes : $\dfrac{1}{3}=\dfrac{2}{6}$. Le morceau conserve la même longueur.',r'Un tiers devient deux sixièmes.',r'$\dfrac{1}{3}=\dfrac{2}{6}$.'),
('Réunir des sixièmes','Remplacer le tiers par deux sixièmes.',r'$\dfrac{1}{3}+\dfrac{1}{6}=\dfrac{2}{6}+\dfrac{1}{6}=\dfrac{3}{6}$. Trois sixièmes forment une moitié : $\dfrac{3}{6}=\dfrac{1}{2}$.',r'La somme est $\dfrac{1}{2}$.',r'$\dfrac{3}{6}=\dfrac{1}{2}$.'),
('Retirer des sixièmes','Retirer deux sixièmes aux cinq sixièmes.',r'$\dfrac{5}{6}-\dfrac{1}{3}=\dfrac{5}{6}-\dfrac{2}{6}=\dfrac{3}{6}=\dfrac{1}{2}$. Les deux calculs ont le même résultat.'+'\n\n[IMAGE_2]',r'La différence est aussi $\dfrac{1}{2}$.',r'$\dfrac{5}{6}-\dfrac{1}{3}=\dfrac{1}{2}$.')
], 'Quand on recoupe un tiers en sixièmes, il faut recompter les deux petites parts obtenues.')

ex(4809,'Entraînement - Trouver le morceau manquant',
r'Les bandes ont la même unité. Cherche les fractions manquantes : $\dfrac{1}{2}+\ldots=\dfrac{5}{8}$ et $\dfrac{3}{4}-\ldots=\dfrac{5}{8}$.',
['Écrire la moitié et les trois quarts avec des huitièmes.', 'Trouver la fraction à ajouter à la moitié pour obtenir cinq huitièmes.', 'Trouver la fraction à retirer aux trois quarts pour obtenir cinq huitièmes, puis vérifier.'],[
('Choisir le partage commun','Couper les moitiés et les quarts en huitièmes.',r'Une moitié couvre quatre huitièmes : $\dfrac{1}{2}=\dfrac{4}{8}$. Trois quarts couvrent six huitièmes : $\dfrac{3}{4}=\dfrac{6}{8}$.', 'On utilise quatre huitièmes et six huitièmes.',r'$\dfrac{1}{2}=\dfrac{4}{8}$ ; $\dfrac{3}{4}=\dfrac{6}{8}$.'),
('Chercher ce qui manque','Aller de quatre huitièmes à cinq huitièmes.',r'Il manque une petite part : $\dfrac{4}{8}+\dfrac{1}{8}=\dfrac{5}{8}$. On ajoute donc un huitième.',r'La première fraction manquante est $\dfrac{1}{8}$.',r'$\dfrac{1}{8}$.'),
('Chercher ce qui est retiré','Passer de six huitièmes à cinq huitièmes.',r'On retire une petite part : $\dfrac{6}{8}-\dfrac{1}{8}=\dfrac{5}{8}$. En remettant ce huitième, on retrouve $\dfrac{5}{8}+\dfrac{1}{8}=\dfrac{6}{8}$, soit trois quarts.'+'\n\n[IMAGE_2]',r'La seconde fraction manquante est aussi $\dfrac{1}{8}$.',r'$\dfrac{1}{8}$ dans les deux calculs.')
], 'Le morceau manquant n’est pas la quantité de départ ni la quantité d’arrivée : c’est ce qu’il faut ajouter ou retirer.')

ex(4810,'Entraînement - Réunir trois portions avec un seul partage',
r'On réunit trois portions d’une même unité : $\dfrac{1}{12}$, $\dfrac{1}{3}$ et $\dfrac{1}{4}$. On cherche leur total.',
['Expliquer pourquoi les douzièmes permettent de représenter les trois portions, puis réécrire les deux dernières.', 'Calculer le total en réunissant les portions en deux étapes.', 'Regrouper le résultat pour l’exprimer avec des tiers.'],[
('Préparer des douzièmes','Partager chaque tiers en quatre et chaque quart en trois.',r'Un tiers donne quatre douzièmes : $\dfrac{1}{3}=\dfrac{4}{12}$. Un quart donne trois douzièmes : $\dfrac{1}{4}=\dfrac{3}{12}$. La première portion est déjà en douzièmes.', 'Les trois portions utilisent maintenant les mêmes petites parts.',r'$\dfrac{1}{3}=\dfrac{4}{12}$ ; $\dfrac{1}{4}=\dfrac{3}{12}$.'),
('Réunir en deux étapes','Ajouter une portion après l’autre.',r'D’abord, $\dfrac{1}{12}+\dfrac{4}{12}=\dfrac{5}{12}$. Puis $\dfrac{5}{12}+\dfrac{3}{12}=\dfrac{8}{12}$.'+'\n\n[IMAGE_2]',r'Le total est $\dfrac{8}{12}$.',r'$\dfrac{8}{12}$.'),
('Relire avec des tiers','Former des paquets de quatre douzièmes.',r'Quatre douzièmes font un tiers. Huit douzièmes font deux de ces paquets : $\dfrac{8}{12}=\dfrac{2}{3}$. Le total reste plus petit qu’une unité.',r'Les trois portions représentent $\dfrac{2}{3}$ de l’unité.',r'$\dfrac{8}{12}=\dfrac{2}{3}$.')
], 'Il faut réunir les trois portions une seule fois chacune, sans en oublier ni en compter deux fois.')

ex(4811,'Entraînement - Compléter une bande en deux couleurs',
r'Les trois quarts d’une bande sont bleus. On colorie tout le reste en rouge. On veut décrire la partie rouge, d’abord en quarts, puis en douzièmes.',
['Écrire l’unité entière avec des quarts.', 'Trouver la fraction de la bande à colorier en rouge et vérifier que toute la bande est remplie.', 'Partager chaque quart en trois et donner la fraction rouge en douzièmes. Vérifier à nouveau le total.'],[
('Nommer le tout','Prendre les quatre quarts de la bande.',r'Les quatre parts de l’unité donnent $\dfrac{4}{4}=1$.',r'L’unité entière s’écrit $\dfrac{4}{4}$.',r'$\dfrac{4}{4}=1$.'),
('Compléter le bleu','Compter les quarts encore blancs.',r'Trois quarts sont bleus. Il reste un quart : $\dfrac{4}{4}-\dfrac{3}{4}=\dfrac{1}{4}$. La vérification donne $\dfrac{3}{4}+\dfrac{1}{4}=1$.',r'La partie rouge représente $\dfrac{1}{4}$ de la bande.',r'$\dfrac{1}{4}$.'),
('Recouper le tout','Chaque quart devient trois douzièmes.',r'Le quart rouge devient trois douzièmes : $\dfrac{1}{4}=\dfrac{3}{12}$. Les trois quarts bleus deviennent neuf douzièmes. On retrouve $\dfrac{9}{12}+\dfrac{3}{12}=\dfrac{12}{12}=1$.'+'\n\n[IMAGE_2]',r'La partie rouge représente aussi $\dfrac{3}{12}$ de la bande.',r'$\dfrac{1}{4}=\dfrac{3}{12}$.')
], 'Le changement de partage modifie le nombre de petites parts, pas la surface de la partie rouge.')

ex(4812,'Problème - Partager un gâteau puis compter le reste',
r'Lina mange $\dfrac{1}{4}$ d’un gâteau. Sami mange $\dfrac{3}{8}$ du même gâteau, dans ce qui reste. Le guide représente les deux portions avec la même unité.',
['Quelle fraction du gâteau ont-ils mangée à eux deux ? Justifier le calcul.', 'Quelle fraction du gâteau reste-t-il ?', 'Vérifier en réunissant les deux portions mangées et le reste.'],[
('Réunir les portions mangées','Donner la même taille aux parts.',r'Le quart de Lina vaut deux huitièmes : $\dfrac{1}{4}=\dfrac{2}{8}$. On réunit les portions : $\dfrac{2}{8}+\dfrac{3}{8}=\dfrac{5}{8}$.',r'Ils ont mangé $\dfrac{5}{8}$ du gâteau.',r'$\dfrac{5}{8}$.'),
('Chercher le reste','Retirer la portion mangée au gâteau entier.',r'Le gâteau entier vaut huit huitièmes. On retire cinq huitièmes : $\dfrac{8}{8}-\dfrac{5}{8}=\dfrac{3}{8}$.'+'\n\n[IMAGE_2]',r'Il reste $\dfrac{3}{8}$ du gâteau.',r'$\dfrac{3}{8}$.'),
('Retrouver le gâteau entier','Compter chaque portion une seule fois.',r'Les deux portions mangées et le reste donnent $\dfrac{2}{8}+\dfrac{3}{8}+\dfrac{3}{8}=\dfrac{8}{8}=1$. Toute l’unité est retrouvée.', 'La vérification retrouve exactement un gâteau.',r'$\dfrac{2}{8}+\dfrac{3}{8}+\dfrac{3}{8}=1$.')
], 'La fraction cherchée à la deuxième question est le reste, pas la portion déjà mangée.')

ex(4813,'Problème - Couper un ruban de deux façons',
r'Un ruban mesure $1u$. On coupe d’abord un morceau de $\dfrac{1}{3}u$, puis un morceau de $\dfrac{1}{6}u$. On cherche la longueur restante.',
['Exprimer le premier morceau coupé avec des sixièmes d’unité.', 'Calculer ce qui reste après la première coupe, puis après la seconde.', 'Vérifier autrement : réunir d’abord les deux morceaux coupés, puis les retirer à l’unité entière.'],[
('Préparer le partage','Recouper le tiers en deux sixièmes.',r'$\dfrac{1}{3}=\dfrac{2}{6}$. Le premier morceau mesure donc deux sixièmes d’unité ; le second mesure déjà un sixième.',r'Le premier morceau mesure $\dfrac{2}{6}u$.',r'$\dfrac{1}{3}u=\dfrac{2}{6}u$.'),
('Effectuer les deux retraits','Commencer avec six sixièmes, qui forment l’unité.',r'Après la première coupe : $\dfrac{6}{6}-\dfrac{2}{6}=\dfrac{4}{6}$. Après la seconde : $\dfrac{4}{6}-\dfrac{1}{6}=\dfrac{3}{6}=\dfrac{1}{2}$.'+'\n\n[IMAGE_2]',r'Il reste une demi-unité de ruban.',r'$\dfrac{4}{6}u$, puis $\dfrac{1}{2}u$.'),
('Regrouper les morceaux coupés','Retirer en une fois la même quantité totale.',r'Les deux morceaux coupés donnent $\dfrac{2}{6}+\dfrac{1}{6}=\dfrac{3}{6}$. On retire ce total : $\dfrac{6}{6}-\dfrac{3}{6}=\dfrac{3}{6}=\dfrac{1}{2}$. Les deux méthodes donnent la même longueur.',r'La vérification confirme le reste de $\dfrac{1}{2}u$.',r'$\dfrac{1}{2}u$ avec les deux méthodes.')
], 'La seconde coupe se fait dans ce qui reste : on ne recommence pas avec un ruban entier.')

ex(4814,'Synthèse - Corriger une addition de tailles de parts',
r'Noé veut réunir une moitié et un quart de la même unité. Il propose deux sixièmes, car il additionne les nombres du haut et ceux du bas. On veut vérifier puis corriger son raisonnement.',
['Expliquer pourquoi on ne peut pas compter directement une moitié et un quart comme deux parts de même taille.', 'Trouver le bon résultat avec des quarts et expliquer chaque transformation.', 'Vérifier sur les bandes que le résultat dépasse une moitié et reste plus petit qu’une unité.'],[
('Repérer l’erreur','Regarder la taille des parts avant leur nombre.','Une moitié est plus grande qu’un quart de la même unité. Les deux morceaux n’ont donc pas la même taille. Additionner les dénominateurs ne fabrique pas un partage qui respecte leurs longueurs.', 'Il faut d’abord obtenir des parts de même taille.', 'Les moitiés et les quarts sont de tailles différentes.'),
('Corriger le calcul','Recouper la moitié en deux quarts.',r'$\dfrac{1}{2}=\dfrac{2}{4}$. On réunit deux quarts et un quart : $\dfrac{1}{2}+\dfrac{1}{4}=\dfrac{2}{4}+\dfrac{1}{4}=\dfrac{3}{4}$.'+'\n\n[IMAGE_2]',r'Le bon résultat est $\dfrac{3}{4}$.',r'$\dfrac{3}{4}$.'),
('Contrôler la grandeur du résultat','Comparer avec deux quarts et quatre quarts.',r'On a $\dfrac{2}{4}<\dfrac{3}{4}<\dfrac{4}{4}$. Donc $\dfrac{1}{2}<\dfrac{3}{4}<1$. La somme dépasse la moitié de départ, mais ne remplit pas toute l’unité.',r'Le résultat est cohérent avec les portions réunies.',r'$\dfrac{1}{2}<\dfrac{3}{4}<1$.')
], 'Le dénominateur nomme la taille des parts ; ce n’est pas un nombre de morceaux à additionner.', 'hard')

write('exercices.txt','\n'.join(EX))
write('exercices_retires.txt','')
print('355 : cours, fiche, 9 exercices et 27 questions rédigés.')
