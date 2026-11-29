# -*- coding: utf-8 -*-
"""Rédaction locale de la notion 295, sans accès à la base."""
from pathlib import Path
import json,re
D=Path(__file__).resolve().parent
def write(n,s):
    # Une unité s'applique à toute la mesure mixte, pas seulement à la fraction.
    s=re.sub(r'\$(\d+\+\\dfrac(?:\{\d+\}|\d)(?:\{\d+\}|\d))\$ m',r'$(\1)$ m',s)
    (D/n).write_text(s.strip()+'\n',encoding='utf8')
write('cours_296.txt',r'''
Titre: Prendre une fraction d’une quantité

<!-- optitab:1 -->
::: objectifs
- Prendre une fraction d'une quantité ou d'une grandeur.
- Calculer le produit d'un entier et d'une fraction par répétition.
- Trouver une partie restante ou retrouver un tout dans des cas simples.
- Identifier le tout, garder les unités et vérifier le résultat.
:::

## I. Partager le tout, puis prendre des parts

Pour un jeu, Amir prend **trois cinquièmes de $40$ jetons**. Le tout est la collection de $40$ jetons. Comment savoir combien il en prend ?

[IMAGE_1]

::: methode Deux actions
1. Partager le tout en **cinq groupes égaux** : un groupe représente un cinquième du tout.
2. Prendre **trois groupes**.
:::

::: exemple
$40\div5=8$ : un cinquième de la collection contient $8$ jetons.

$8\times3=24$ : trois cinquièmes de la collection contiennent $24$ jetons.

On peut noter ce calcul :
$$\dfrac35\times40=24$$
:::

::: retenir Le rôle de la fraction
Le **dénominateur** indique le nombre de parts égales dans le tout ; le **numérateur** indique combien de ces parts on prend. Une fraction peut ainsi servir à calculer une partie d'une quantité : on dit qu'elle agit sur cette quantité.
:::

::: attention Une fraction n'est pas un nombre d'objets
$\dfrac35$ de $40$ jetons ne signifie pas « trois jetons » ni « cinq jetons ». Il faut partager les $40$ jetons. Pour une collection d'objets qu'on garde entiers, le partage demandé doit permettre de faire des groupes entiers.
:::

## II. Prendre une fraction d'une grandeur

Le même raisonnement sert avec une longueur, une masse, une durée ou une somme d'argent. On nomme toujours **le tout et son unité**.

::: exemple Trois quarts d'une longueur
Un trajet mesure $60$ m. Un quart du trajet mesure $60\div4=15$ m. Trois quarts mesurent $15\times3=45$ m.

$$\dfrac34\times60=45$$
La réponse à la question de longueur est donc **$45$ m**.
:::

::: methode Vérifier la cohérence
- Une fraction inférieure à $1$ d'une quantité positive donne moins que le tout.
- Prendre toutes les parts, comme $\dfrac44$, donne le tout.
- Une fraction supérieure à $1$, comme $\dfrac54$, peut donner plus que le tout de référence.
:::

::: exemple Un tout de référence que l'on peut dépasser
Pour $\dfrac54$ de $20$ m : un quart mesure $20\div4=5$ m, puis cinq quarts mesurent $5\times5=25$ m. On prend l'équivalent d'une longueur entière et encore un quart, en disposant de longueur supplémentaire.
:::

::: attention Même fraction, tout différent
La moitié de $12$ m mesure $6$ m ; la moitié de $30$ m mesure $15$ m. Dire seulement « une moitié » ne donne pas une longueur : il faut connaître le tout.
:::

## III. Multiplier une fraction par un entier

Léa met bout à bout **trois rubans de $\dfrac25$ m**, sans perte. Ici, on répète trois fois la même longueur.

[IMAGE_2]

::: definition Une addition répétée
Multiplier une fraction par un entier, c'est additionner cette fraction autant de fois que l'indique l'entier.

$$3\times\dfrac25=\dfrac25+\dfrac25+\dfrac25$$
Chaque ruban contient deux cinquièmes de mètre : $3\times2=6$ cinquièmes au total.

$$3\times\dfrac25=\dfrac65=1+\dfrac15$$
:::

::: methode Garder la taille de la part
Pour multiplier une fraction par un entier, on multiplie son **numérateur** par cet entier et on garde son **dénominateur**. On compte davantage de parts de la même taille.
:::

::: exemple Une fraction supérieure à un répétée
Deux longueurs de $\dfrac74$ m font $2\times7=14$ quarts de mètre :

$$2\times\dfrac74=\dfrac{14}{4}=3+\dfrac24$$
:::

::: attention Ne pas agrandir le dénominateur
Trois fois deux cinquièmes ne devient pas six quinzièmes : les morceaux restent des **cinquièmes de mètre**. C'est leur nombre qui augmente.
:::

## IV. Des relations utiles à connaître

::: propriete Moitiés et quarts
Deux quarts font une moitié ; trois quarts font une moitié et un quart ; quatre quarts font une unité.

$$\dfrac24=\dfrac12$$
$$\dfrac34=\dfrac12+\dfrac14$$

De même, $\dfrac36=\dfrac12$ : trois des six parts égales forment la moitié.
:::

::: exemple Calcul mental
La moitié de $80$ est $40$ ; son quart est la moitié de $40$, donc $20$. Ses trois quarts valent $40+20=60$.
:::

### La moitié d'un nombre impair

Une longueur de $9$ m peut être partagée en deux. On partage d'abord $8$ m : chacun reçoit $4$ m. Il reste $1$ m, dont chacun reçoit un demi-mètre. La moitié de $9$ m est donc $4+\dfrac12$ m.

[IMAGE_3]

::: retenir Moitiés à connaître
| Nombre | Sa moitié |
|---|---|
| $1$ | $\dfrac12$ |
| $3$ | $1+\dfrac12$ |
| $5$ | $2+\dfrac12$ |
| $7$ | $3+\dfrac12$ |
| $9$ | $4+\dfrac12$ |
| $11$ | $5+\dfrac12$ |
| $13$ | $6+\dfrac12$ |
| $15$ | $7+\dfrac12$ |

Pour vérifier, réunir les deux moitiés : deux demi-unités font une unité entière.
:::

## V. Une partie, un reste ou le tout ?

### Calculer un complément

::: exemple
Une caisse contient $35$ pommes. On en utilise les $\dfrac45$ : un cinquième contient $35\div5=7$ pommes ; quatre cinquièmes contiennent $7\times4=28$ pommes.

Il reste $35-28=7$ pommes. C'est aussi le cinquième non utilisé. Vérification : $28+7=35$.
:::

### Retrouver un tout

On sait que **deux septièmes** d'une réserve font $18$ L. Le total est inconnu.

[IMAGE_4]

::: methode Revenir à une seule part
1. Les deux parts connues valent $18$ L : une part vaut $18\div2=9$ L.
2. Le tout contient sept de ces parts : $9\times7=63$ L.
3. Vérifier : $63\div7=9$, puis $9\times2=18$ L.
:::

### Bien lire « du reste »

::: exemple Le tout change à la deuxième étape
On a $48$ feuilles. On utilise d'abord leur quart : $48\div4=12$ feuilles. Il en reste $48-12=36$.

On utilise ensuite **un tiers du reste**. Cette fois, le tout est **$36$ feuilles**, donc on en utilise $36\div3=12$. Il reste finalement $36-12=24$ feuilles.
:::

::: retenir Mes questions avant de calculer
- Quelle quantité est le tout de référence ? Quelle est son unité ?
- Combien vaut une part ? Combien de parts faut-il prendre ?
- Est-ce une répétition de la même longueur, une partie d'un tout, un reste ou un total à retrouver ?
- Ma réponse est-elle plausible ? Puis-je la vérifier en réunissant les parties ?
:::
''')
write('fiche_234.txt',r'''
Titre: Prendre une fraction d’une quantité

<!-- optitab:1 -->
::: methode Une fraction d'un tout connu
**Partager selon le dénominateur, puis prendre les parts du numérateur.**

Trois cinquièmes de $40$ jetons :
$40\div5=8$, puis $8\times3=24$ jetons.

Le tout est $40$ jetons ; un cinquième vaut $8$ jetons.
:::

::: methode Répéter une fraction
Trois longueurs de $\dfrac25$ m font $3\times2=6$ cinquièmes de mètre.

$$3\times\dfrac25=\dfrac65=1+\dfrac15$$
On garde le dénominateur : la taille des parts ne change pas.
:::

::: retenir Calcul mental
$\dfrac24=\dfrac12$ ; $\dfrac34=\dfrac12+\dfrac14$.

Un quart est la moitié de la moitié. Pour un impair, partager l'entier précédent puis ajouter un demi : la moitié de $9$ est $4+\dfrac12$.
:::

::: methode Reconstituer ou compléter
- Si deux septièmes valent $18$ L : une part vaut $18\div2=9$ L ; le tout vaut $9\times7=63$ L.
- Reste = tout de départ − partie utilisée. Vérifier en réunissant les parties.
:::

::: attention Mes vérifications
Je nomme le tout et l'unité. Une fraction inférieure à $1$ d'une quantité positive donne moins que le tout. « Un tiers du reste » se calcule sur **le reste**, pas sur le total initial.
:::
''')

EX=[]
def q(n,t,m,etapes,res):
    s=f'## Question {n} : {t}\n\n::: methode\n{m}\n:::\n\n'
    for title,txt in etapes:s+=f'::: etape {title}\n{txt}\n:::\n\n'
    return s+f'::: resultat\n{res}\n:::\n'
def ex(i,t,d,eno,qs,att,sol):EX.append(f'=== {t}\nId: {i}\nDifficulté: {d}\n\nÉnoncé:\n<!-- optitab:1 -->\n{eno.strip()}\n\nÉtapes:\n<!-- optitab:1 -->\n'+'\n'.join(qs)+f'\n::: attention À vérifier\n{att}\n:::\n\nSolution:\n<!-- optitab:1 -->\n{sol.strip()}\n\n===')

ex(3927,'Découverte - Partager une collection de jetons','easy',r'''
Un sac contient $24$ jetons. Nora veut en prendre les $\dfrac23$.

[IMAGE_1]

1. Quel est le tout ? En combien de groupes égaux faut-il partager la collection ? Combien de jetons y aura-t-il dans un groupe ?
2. Combien de jetons Nora prend-elle ? Recopier la collection et entourer les groupes pris.
3. Combien de jetons restent dans le sac ? Vérifier en réunissant les deux parties.
''',[
q(1,'Partager le tout','Le dénominateur indique combien de groupes égaux on prépare.', [('Identifier et partager',r'Le tout est la collection de $24$ jetons. Le dénominateur est $3$, donc on prépare trois groupes. $24\div3=8$ : chaque groupe contient $8$ jetons.')],r'Tout : $24$ jetons ; trois groupes de $8$ jetons.'),
q(2,'Prendre deux groupes','Le numérateur indique combien des groupes préparés on prend.', [('Compter les jetons pris',r'On prend deux groupes de $8$ jetons : $8\times2=16$.'),('Les groupes pris en vert',r'[IMAGE_2]')],r'Nora prend $16$ jetons.'),
q(3,'Compter le reste','On retire les jetons pris au total, puis on vérifie la réunion.', [('Retirer et réunir',r'$24-16=8$ jetons restent. Vérification : $16+8=24$.')],r'Il reste $8$ jetons.')],r'Le $2$ de la fraction compte des groupes, pas deux jetons. Un groupe représente ici un tiers des $24$ jetons.',r'''
1. $24$ jetons ; trois groupes de $8$.
2. $16$ jetons.
3. $8$ jetons ; $16+8=24$.
''')

ex(3928,'Découverte - Des fractions de mètres et de minutes','easy',r'''
1. Une allée mesure $100$ m. Lina en a parcouru les $\dfrac34$. Quelle est la longueur parcourue ? Indiquer d'abord la valeur d'un quart.

[IMAGE_1]

2. Un atelier dure une heure, soit $60$ minutes. Les $\dfrac34$ de cette heure sont consacrés à la fabrication. Combien de minutes dure la fabrication ?
3. Le rangement dure $\dfrac16$ d'heure. Exprimer cette durée en minutes. Un élève répond « $6$ minutes » : expliquer son erreur.
''',[
q(1,'Les trois quarts de l’allée','On partage les cent mètres en quatre longueurs égales.', [('Un quart, puis trois quarts',r'$100\div4=25$ m pour un quart. Puis $25\times3=75$ m pour trois quarts.'),('L’allée mesurée',r'[IMAGE_2]')],r'Lina a parcouru $75$ m, moins que les $100$ m du tout.'),
q(2,'La fabrication','Le tout est une heure, que l’on exprime d’abord en minutes.', [('Partager soixante minutes',r'$60\div4=15$ minutes pour un quart d’heure. Trois quarts durent $15\times3=45$ minutes.')],r'La fabrication dure $45$ minutes.'),
q(3,'Le rangement','Un sixième d’heure est une des six parts égales de soixante minutes.', [('Partager, puis expliquer',r'$60\div6=10$ minutes. Le $6$ indique le nombre de parts dans l’heure : ce n’est pas la durée d’une part.')],r'Le rangement dure $10$ minutes ; la réponse « $6$ minutes » est fausse.')],r'Une même fraction agit sur des touts différents. Trois quarts de $100$ m donnent $75$ m ; trois quarts de $60$ minutes donnent $45$ minutes.',r'''
1. Un quart : $25$ m ; trois quarts : $75$ m.
2. $45$ minutes.
3. $10$ minutes.
''')

ex(3931,'Découverte - Répéter une longueur fractionnaire','easy',r'''
Trois bandes mesurent chacune $\dfrac54$ m. On les met bout à bout, sans perte. L'unité de longueur est **un mètre** ; chaque petite portion mesure un quart de mètre.

[IMAGE_1]

1. Écrire la longueur totale comme une addition répétée, puis comme un produit. Combien de quarts de mètre cela représente-t-il ?
2. Donner cette longueur sous la forme d'une fraction de mètre, puis d'un entier et d'une fraction de mètre.
3. On assemble maintenant quatre morceaux de $\dfrac23$ m. Calculer leur longueur totale, en expliquant ce qui se répète et ce qui reste inchangé.
''',[
q(1,'Compter les quarts répétés','Chaque bande apporte cinq quarts de mètre ; on a trois bandes.', [('Écrire la répétition',r'On additionne $\dfrac54+\dfrac54+\dfrac54$, soit $3\times\dfrac54$. Cela fait $5+5+5=15$ quarts de mètre.')],r'$3\times\dfrac54$ m : $15$ quarts de mètre au total.'),
q(2,'Regrouper les quarts en mètres','Quatre quarts de mètre forment un mètre.', [('Les mètres complets et le reste',r'$3\times4=12$ quarts font $3$ m. Sur les $15$ quarts, il reste $15-12=3$ quarts.'),('Le total représenté',r'[IMAGE_2]')],r'$3\times\dfrac54=\dfrac{15}{4}=3+\dfrac34$ ; longueur $3+\dfrac34$ m.'),
q(3,'Répéter des tiers','On compte quatre fois deux tiers, en gardant le tiers de mètre comme part.', [('Compter puis regrouper',r'$4\times2=8$ tiers de mètre. Six tiers font $2$ m, car $2\times3=6$ ; il reste $8-6=2$ tiers.')],r'''$4\times\dfrac23=\dfrac83=2+\dfrac23$.

Longueur : $2+\dfrac23$ m.''')],r'Le dénominateur reste $4$ pour les premières bandes : les parts restent des quarts de mètre. On multiplie le nombre de parts, pas leur dénominateur.',r'''
1. $\dfrac54+\dfrac54+\dfrac54$ ; $3\times\dfrac54$ ; $15$ quarts.
2. $\dfrac{15}{4}$ m, soit $3+\dfrac34$ m.
3. $\dfrac83$ m, soit $2+\dfrac23$ m.
''')

ex(3937,'Entraînement - Des fractions et des touts différents','medium',r'''
Malo possède $18$ cartes et prend la moitié de ses cartes. Aya possède $36$ cartes et prend le tiers des siennes.

[IMAGE_1]

1. Calculer combien de cartes chacun prend. Qui en prend le plus ?
2. Malo affirme : « Une moitié est plus grande qu'un tiers, donc je prends forcément plus de cartes. » Expliquer ce qui manque dans son raisonnement.
3. Deux autres élèves prennent chacun les $\dfrac34$ de leur lot. Sam possède $24$ cartes ; Inès en possède $32$. Combien chacun en prend-il ? Ont-ils pris le même nombre de cartes ?
''',[
q(1,'Calculer deux parties','On applique chaque fraction à son propre tout.', [('Les cartes de Malo',r'La moitié de $18$ cartes vaut $18\div2=9$ cartes.'),('Les cartes d’Aya',r'Le tiers de $36$ cartes vaut $36\div3=12$ cartes. Comme $12>9$, Aya en prend davantage.'),('Les parties choisies',r'[IMAGE_2]')],r'Malo prend $9$ cartes ; Aya en prend $12$. Aya en prend le plus.'),
q(2,'Examiner le raisonnement','Une comparaison de fractions ne suffit pas quand les touts diffèrent.', [('Identifier les deux touts',r'La moitié porte sur $18$ cartes, le tiers sur $36$ cartes. Comparer une moitié et un tiers permettrait de comparer les nombres de cartes si les deux lots avaient le même effectif.')],r'Malo oublie que les touts sont différents : $18$ cartes et $36$ cartes.'),
q(3,'La même fraction de deux lots','On partage séparément chaque lot en quatre groupes égaux, puis on en prend trois.', [('Sam',r'$24\div4=6$, puis $6\times3=18$ cartes.'),('Inès',r'$32\div4=8$, puis $8\times3=24$ cartes. $18\ne24$ : les deux prélèvements sont différents.')],r'Sam : $18$ cartes ; Inès : $24$ cartes. Même fraction, quantités différentes.')],r'On nomme toujours le tout : une fraction de cartes n’est pas un nombre fixe de cartes.',r'''
1. Malo : $9$ ; Aya : $12$ ; Aya en prend davantage.
2. Leurs lots n'ont pas le même nombre de cartes.
3. Sam : $18$ ; Inès : $24$ ; nombres différents.
''')

ex(3935,'Entraînement - Moitiés et quarts sans calculatrice','medium',r'''
Les longueurs se partagent : on peut obtenir un demi-mètre. Aucune écriture à virgule n'est demandée.

Pour la longueur de $15$ m, on peut utiliser cette bande partagée en mètres. Elle ne montre pas encore le partage en deux.

[IMAGE_1]

1. Donner les moitiés de $1$ m, $3$ m, $5$ m et $7$ m. Écrire un entier et un demi-mètre si nécessaire.
2. Donner de même les moitiés de $9$ m, $11$ m, $13$ m et $15$ m. Vérifier la dernière réponse en réunissant deux moitiés.
3. Une recette utilise $600$ g de farine. Calculer mentalement la moitié, le quart et les trois quarts de cette masse. Expliquer comment utiliser la moitié pour trouver le quart, puis les trois quarts.
''',[
q(1,'Les premières moitiés d’impairs','On partage l’entier pair précédent, puis le mètre restant.', [('Un mètre',r'Partager $1$ m en deux donne $\dfrac12$ m.'),('Trois, cinq et sept mètres',r'$3=2+1$ : moitié $1+\dfrac12$ m. $5=4+1$ : moitié $2+\dfrac12$ m. $7=6+1$ : moitié $3+\dfrac12$ m.')],r'''
- Pour $1$ m : $\dfrac12$ m.
- Pour $3$ m : $1+\dfrac12$ m.
- Pour $5$ m : $2+\dfrac12$ m.
- Pour $7$ m : $3+\dfrac12$ m.
'''),
q(2,'Continuer et vérifier','La moitié de chaque nombre pair précédent est entière ; il reste un demi.', [('Neuf à quinze',r'$9=8+1$, $11=10+1$, $13=12+1$, $15=14+1$. Les moitiés des parties paires sont respectivement $4$, $5$, $6$ et $7$.'),('Vérifier pour quinze',r'Deux fois $7$ m font $14$ m. Les deux demi-mètres font $1$ m : $14+1=15$ m.'),('La vérification dessinée',r'[IMAGE_2]')],r'''
- Pour $9$ m : $4+\dfrac12$ m.
- Pour $11$ m : $5+\dfrac12$ m.
- Pour $13$ m : $6+\dfrac12$ m.
- Pour $15$ m : $7+\dfrac12$ m.
'''),
q(3,'Utiliser les relations usuelles','Un quart est la moitié de la moitié ; trois quarts sont une moitié et un quart.', [('Moitié et quart',r'$600\div2=300$ g. Puis $300\div2=150$ g : le quart de $600$ g vaut $150$ g.'),('Trois quarts',r'Deux quarts forment la moitié, donc trois quarts valent $300+150=450$ g.')],r'Moitié : $300$ g ; quart : $150$ g ; trois quarts : $450$ g.')],r'On ne jette pas le mètre restant quand on partage un nombre impair de mètres : chacun en reçoit un demi. Les objets indivisibles demanderaient une autre interprétation.',r'''
1. Moitiés de $1$, $3$, $5$ et $7$ mètres :
   - Pour $1$ m : $\dfrac12$ m.
   - Pour $3$ m : $1+\dfrac12$ m.
   - Pour $5$ m : $2+\dfrac12$ m.
   - Pour $7$ m : $3+\dfrac12$ m.
2. Moitiés de $9$, $11$, $13$ et $15$ mètres :
   - Pour $9$ m : $4+\dfrac12$ m.
   - Pour $11$ m : $5+\dfrac12$ m.
   - Pour $13$ m : $6+\dfrac12$ m.
   - Pour $15$ m : $7+\dfrac12$ m.
3. $300$ g ; $150$ g ; $450$ g.
''')

ex(3939,'Entraînement - Retrouver la quantité entière','medium',r'''
Les $\dfrac35$ des cartes d'une boîte représentent $27$ cartes. Les cinq parts contiennent le même nombre de cartes. Le nombre total de cartes est inconnu.

[IMAGE_1]

1. Combien de cartes contient un cinquième de la boîte ?
2. Combien de cartes la boîte contient-elle en tout ? Vérifier en recalculant les trois cinquièmes de ce total.
3. Dans un autre sac, un quart des billes représente $7$ billes. Quel est le nombre total de billes ?
''',[
q(1,'Revenir à une part','Les vingt-sept cartes correspondent à trois parts, et non aux cinq parts.', [('Partager la partie connue',r'$27\div3=9$. Un cinquième de la boîte contient $9$ cartes.')],r'Un cinquième contient $9$ cartes.'),
q(2,'Reconstituer les cinq parts','Le tout contient cinq parts de même taille.', [('Réunir les parts',r'$9\times5=45$ cartes.'),('Vérifier',r'$45\div5=9$, puis $9\times3=27$ cartes : on retrouve la quantité connue.'),('Le tout reconstitué',r'[IMAGE_2]')],r'La boîte contient $45$ cartes.'),
q(3,'Un quart connu','On réunit quatre parts identiques à celle qui est connue.', [('Quatre groupes de sept',r'Un quart contient $7$ billes. Le sac entier contient $7\times4=28$ billes. Vérification : $28\div4=7$.')],r'Le sac contient $28$ billes.')],r'Quand trois cinquièmes valent $27$, on partage $27$ par $3$ pour trouver un cinquième. Diviser $27$ par $5$ partagerait la mauvaise quantité.',r'''
1. $9$ cartes.
2. $45$ cartes.
3. $28$ billes.
''')

ex(3942,'Problème - La réserve d’eau et son complément','medium',r'''
Une cuve peut contenir **$72$ L** lorsqu'elle est pleine. Elle est remplie aux $\dfrac7{12}$ de sa capacité.

[IMAGE_1]

1. Quel volume d'eau contient la cuve ? Indiquer d'abord combien vaut un douzième de sa capacité.
2. Quelle fraction de la capacité est encore vide ? Combien de litres faut-il ajouter pour remplir la cuve ?
3. Un arrosoir contient $6$ L. Combien d'arrosoirs pleins faut-il verser pour remplir exactement la cuve ? Vérifier le volume final.
''',[
q(1,'Calculer le volume présent','Le tout de référence est la capacité de soixante-douze litres.', [('Un douzième puis sept douzièmes',r'$72\div12=6$ L par part. Les sept parts pleines contiennent $6\times7=42$ L.')],r'La cuve contient $42$ L d’eau ; un douzième vaut $6$ L.'),
q(2,'Chercher ce qui manque','On complète les douze parts de la capacité.', [('La fraction vide',r'Il manque $12-7=5$ parts sur les $12$, donc $\dfrac5{12}$ de la capacité.'),('Le volume manquant',r'$72-42=30$ L. On peut aussi compter les cinq parts vides : $6\times5=30$ L.'),('Le complément représenté',r'[IMAGE_2]')],r'Il reste $\dfrac5{12}$ de la cuve à remplir, soit $30$ L.'),
q(3,'Compter les arrosoirs','Un arrosoir contient exactement le volume d’une part de la capacité.', [('Compter et contrôler',r'$30\div6=5$ arrosoirs. Ils apportent $5\times6=30$ L ; le volume final vaut $42+30=72$ L.')],r'Il faut $5$ arrosoirs pleins de $6$ L.')],r'Les $72$ L représentent la capacité entière, pas l’eau déjà présente. La fraction porte sur cette capacité.',r'''
1. Un douzième : $6$ L ; volume présent : $42$ L.
2. $\dfrac5{12}$ ; $30$ L à ajouter.
3. $5$ arrosoirs ; $42+30=72$ L.
''')

ex(3943,'Problème - Deux livraisons et un tout qui change','medium',r'''
Une association possède **$80$ livres**. Le matin, elle livre les $\dfrac38$ du stock initial. L'après-midi, elle livre les $\dfrac25$ des livres **restant après la livraison du matin**.

[IMAGE_1]

1. Combien de livres sont livrés le matin ? Combien restent à midi ?
2. Quel est le tout de référence pour la fraction de l'après-midi ? Combien de livres sont livrés l'après-midi ?
3. Combien de livres restent après les deux livraisons ? Vérifier en réunissant les deux livraisons et le stock final.
4. Yanis calcule $80\div5\times2=32$ pour la livraison de l'après-midi. Quel mot de l'énoncé a-t-il oublié ?
''',[
q(1,'La première livraison','Le matin, la fraction porte sur les quatre-vingts livres du départ.', [('Prendre trois huitièmes',r'$80\div8=10$ livres par part. On livre $10\times3=30$ livres.'),('Calculer le reste',r'$80-30=50$ livres restent à midi.')],r'Matin : $30$ livres livrés ; reste à midi : $50$ livres.'),
q(2,'La seconde livraison','Le nouveau tout est le stock restant à midi, soit cinquante livres.', [('Partager le nouveau tout',r'$50\div5=10$ livres par part. On prend deux de ces parts : $10\times2=20$ livres.')],r'Tout de l’après-midi : $50$ livres ; livraison : $20$ livres.'),
q(3,'Le stock final','On retire la seconde livraison du reste de midi.', [('Retirer puis vérifier',r'$50-20=30$ livres restent. Vérification : $30+20+30=80$ livres.'),('Les stocks successifs',r'[IMAGE_2]')],r'Il reste $30$ livres après les deux livraisons.'),
q(4,'L’erreur de Yanis','On cherche sur quelle quantité il a appliqué les deux cinquièmes.', [('Comparer les touts',r'Yanis a pris deux cinquièmes de $80$ livres, le stock initial. Son calcul donne bien $32$, mais la fraction devait porter sur les $50$ livres restants.')],r'Il a oublié « restant » : les deux cinquièmes portent sur $50$, pas sur $80$.')],r'Une fraction du reste ne porte pas sur le total initial. Écrire le tout au début de chaque étape évite de confondre les deux.',r'''
1. $30$ livres livrés ; $50$ restants.
2. Tout : $50$ livres ; livraison : $20$ livres.
3. $30$ livres ; $30+20+30=80$.
4. « Restant » : il a utilisé le mauvais tout.
''')

ex(3945,'Problème - Assembler sept rubans','medium',r'''
Pour une décoration, Éva met bout à bout **sept rubans de $\dfrac34$ m**, sans perte de longueur. Elle dispose d'une ficelle de $6$ m pour poser la décoration dessus.

[IMAGE_1]

1. Calculer la longueur totale des sept rubans. Donner une fraction de mètre, puis des mètres entiers et une fraction de mètre.
2. La ficelle de $6$ m est-elle assez longue ? Quelle longueur de ficelle ne sera pas recouverte ? Expliquer avec des quarts de mètre.
3. Éva dit : « J'ai sept rubans, donc ma décoration mesure forcément plus de $6$ m. » Expliquer pourquoi compter seulement les rubans ne suffit pas.
''',[
q(1,'Additionner sept fois la même longueur','Chaque ruban apporte trois quarts de mètre.', [('Compter les quarts',r'$7\times3=21$ quarts de mètre. La longueur totale est $7\times\dfrac34=\dfrac{21}{4}$ m.'),('Former les mètres entiers',r'$5\times4=20$ quarts font $5$ m. Il reste $21-20=1$ quart.')],r'''La décoration mesure $\dfrac{21}{4}$ m.

Cela fait $5+\dfrac14$ m.'''),
q(2,'Comparer à la ficelle','On exprime les six mètres de ficelle dans la même petite unité, le quart de mètre.', [('Comparer les nombres de quarts',r'$6\times4=24$ quarts pour la ficelle. Les rubans utilisent $21$ quarts, et $21<24$ : la ficelle suffit.'),('Compter le complément',r'$24-21=3$ quarts restent libres.'),('La décoration sur la ficelle',r'[IMAGE_2]')],r'Oui, la ficelle suffit ; $\dfrac34$ m ne sera pas recouvert.'),
q(3,'Justifier avec une mesure','Le nombre de rubans doit être accompagné de la longueur de chacun.', [('Examiner la longueur unitaire',r'Chaque ruban mesure moins de $1$ m. Sept rubans ne représentent donc pas sept mètres. Il faut calculer sept fois trois quarts de mètre.')],r'Le raisonnement est faux : sept rubans de $\dfrac34$ m mesurent $5+\dfrac14$ m, moins de $6$ m.')],r'La fraction $\dfrac34$ décrit la longueur de CHAQUE ruban. Le produit par $7$ répète cette longueur ; ce n’est pas trois quarts de la ficelle de $6$ m.',r'''
1. $\dfrac{21}{4}$ m, soit $5+\dfrac14$ m.
2. Oui ; $\dfrac34$ m libre.
3. Il faut tenir compte de la longueur de chaque ruban.
''')

ex(3947,'Synthèse - Réserver puis utiliser du matériel','medium',r'''
Une école possède **$120$ feuilles**. Elle en réserve les $\dfrac35$ pour un atelier. L'atelier utilise exactement $68$ feuilles de cette réserve. Réserver des feuilles ne les consomme pas.

[IMAGE_1]

1. Combien de feuilles sont réservées ? Combien ne le sont pas ?
2. La réserve suffit-elle pour l'atelier ? Combien de feuilles réservées resteront inutilisées ?
3. Combien de feuilles de l'école resteront après l'atelier ? Calculer directement, puis vérifier en réunissant les feuilles non réservées et celles de la réserve qui n'ont pas été utilisées.
4. Lors d'un autre atelier, les $\dfrac34$ d'un stock inconnu représentent $45$ feuilles. Retrouver ce stock, puis vérifier.
''',[
q(1,'Préparer la réserve','La fraction porte sur le stock initial de cent vingt feuilles.', [('Calculer trois cinquièmes',r'$120\div5=24$ feuilles par part ; $24\times3=72$ feuilles sont réservées.'),('Les feuilles non réservées',r'$120-72=48$ feuilles ne sont pas réservées.')],r'$72$ feuilles réservées ; $48$ non réservées.'),
q(2,'Comparer le besoin et la réserve','On compare les soixante-huit feuilles réellement utilisées aux soixante-douze disponibles dans la réserve.', [('Comparer et soustraire',r'$68<72$ : la réserve suffit. Il reste dans la réserve $72-68=4$ feuilles inutilisées.')],r'Oui, la réserve suffit ; $4$ feuilles réservées restent inutilisées.'),
q(3,'Calculer le stock final','On retire seulement les feuilles utilisées, puis on contrôle les deux parties restantes.', [('Calcul direct',r'Le stock initial est $120$ feuilles et l’atelier en utilise $68$ : $120-68=52$ feuilles restent.'),('Vérification par les parties',r'Les $48$ feuilles non réservées sont toujours là, ainsi que les $4$ de la réserve non utilisées : $48+4=52$.'),('Le stock final décomposé',r'[IMAGE_2]')],r'Il reste $52$ feuilles à l’école après l’atelier.'),
q(4,'Retrouver le second stock','Les quarante-cinq feuilles correspondent à trois parts sur quatre.', [('Une part puis quatre parts',r'$45\div3=15$ feuilles pour un quart. Le stock entier vaut $15\times4=60$ feuilles.'),('Contrôle',r'$60\div4=15$, puis $15\times3=45$ : les trois quarts redonnent les $45$ feuilles annoncées.')],r'Le second stock contenait $60$ feuilles.')],r'Une réserve n’est pas une consommation. Pour le stock final, retirer $72$ donnerait seulement le nombre de feuilles non réservées, sans compter les quatre feuilles encore disponibles dans la réserve.',r'''
1. $72$ réservées ; $48$ non réservées.
2. Oui ; $4$ réservées restent inutilisées.
3. $52$ feuilles ; $48+4=52$.
4. $60$ feuilles.
''')
write('exercices.txt','\n\n'.join(EX))
kept={3927,3928,3931,3937,3935,3939,3942,3943,3945,3947}
reasons={3933:'réserve et usage réel repris dans la synthèse 3947',3929:'complément repris dans 3942 et 3947',3932:'retour au tout repris et approfondi dans 3939',3930:'touts différents explicités dans 3937',3936:'complément de capacité repris dans 3942',3940:'comparaison réserve et besoin reprise dans 3947',3938:'répétition de fractions reprise dans 3931 et 3945',3934:'variante du partage déjà travaillé dans 3927',3941:'variante de fraction de collection déjà travaillée dans 3927 et 3947',3946:'reconstitution du tout reprise dans 3939 et 3947',3944:'comparaison de prélèvements reprise dans 3937'}
m=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'))
write('exercices_retires.txt','\n'.join(f"{e['id']} # {e['titre']} — {reasons[e['id']]}." for e in m['exercices'] if e['id'] not in kept))
print('Cours, fiche et 10 exercices (32 questions) rédigés.')
