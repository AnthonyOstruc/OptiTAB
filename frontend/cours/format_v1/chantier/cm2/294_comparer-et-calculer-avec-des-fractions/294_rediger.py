# -*- coding: utf-8 -*-
from pathlib import Path
import json
D=Path(__file__).resolve().parent
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_295.txt',r'''
Titre: Comparer et calculer avec des fractions

<!-- optitab:1 -->
::: objectifs
- Reconnaître des fractions égales et expliquer le changement de partage.
- Comparer et ranger des fractions en choisissant une méthode adaptée.
- Additionner et soustraire des fractions de même dénominateur, ou lorsque l'un des dénominateurs est un multiple de l'autre.
- Résoudre un problème et vérifier que la réponse a du sens.
:::

## I. Une quantité, plusieurs écritures

Une bande est partagée en $3$ parts égales. On en colorie $2$. Si l'on coupe chaque tiers en deux, la quantité coloriée change-t-elle ?

[IMAGE_1]

::: propriete Changer le partage sans changer la quantité
Chaque tiers devient **deux sixièmes**. Les deux tiers colorés deviennent donc quatre sixièmes. La longueur coloriée reste la même :
$$\frac23=\frac46$$
Pour obtenir une fraction égale, on peut multiplier le numérateur **et** le dénominateur par le **même entier non nul**. Le dessin explique pourquoi : les parts sont plus nombreuses, mais plus petites.
:::

::: exemple Agrandir ou regrouper les parts
Chaque quart contient trois douzièmes : $\frac34=\frac9{12}$. On peut revenir en arrière : neuf douzièmes regroupés trois par trois font trois quarts.

Dans $\frac{10}{15}=\frac23$, on regroupe les quinzièmes cinq par cinq : cinq quinzièmes font un tiers, dix quinzièmes font deux tiers.
:::

::: attention La même unité, les deux nombres
Les bandes doivent représenter **la même unité**. Multiplier seulement le numérateur change la quantité. Ajouter le même nombre en haut et en bas ne donne pas, en général, une fraction égale.
:::

## II. Choisir une comparaison simple

::: methode Même dénominateur : compter les parts
Les parts ont la même taille. La fraction qui compte le plus de parts est la plus grande : $\frac4{10}<\frac7{10}$ car $4<7$.
:::

::: methode Même numérateur : regarder la taille des parts
Pour une même unité, un quart est plus grand qu'un sixième. Pour un même nombre positif de parts, les plus grandes parts donnent la plus grande quantité : $\frac34>\frac36$.
:::

[IMAGE_2]

::: methode Le repère $1$
Une unité contient autant de parts que l'indique le dénominateur : $\frac88=1$. Ainsi $\frac78<1$ et $\frac98>1$, donc $\frac78<\frac98$.

Le repère $1$ ne suffit pas toujours : deux fractions peuvent être toutes les deux inférieures à $1$. On choisit alors une autre méthode.
:::

## III. Comparer avec un partage commun

::: methode Des parts de même taille
1. Chercher dans les tables un **multiple commun** des deux dénominateurs. Pour les comparaisons de CM2, on travaille avec un partage commun d'au plus $60$ parts.
2. Expliquer comment les anciennes parts sont découpées en nouvelles parts.
3. Écrire les fractions égales, puis comparer leurs numérateurs.
:::

::: exemple Comparer $\frac23$ et $\frac34$
$12$ est dans la table de $3$ et dans celle de $4$. Chaque tiers contient quatre douzièmes ; chaque quart contient trois douzièmes.

$$\frac23=\frac8{12}\qquad\frac34=\frac9{12}$$

[IMAGE_3]

Comme $8<9$, on obtient $\frac23<\frac34$.
:::

::: attention Ne comparer ni seulement le haut, ni seulement le bas
Dans $\frac23$ et $\frac34$, le nombre de parts et leur taille changent tous les deux. Il faut les rendre comparables, ou s'appuyer sur une autre explication correcte.
:::

## IV. Ajouter et retirer des parts

::: propriete Quand les parts ont la même taille
On additionne ou on soustrait le **nombre de parts** et on garde le dénominateur.

$$\frac2{10}+\frac3{10}=\frac5{10}$$
$$\frac9{10}-\frac4{10}=\frac5{10}$$
Deux dixièmes et trois dixièmes font cinq dixièmes. Neuf dixièmes moins quatre dixièmes font cinq dixièmes. Le partage reste en dixièmes.
:::

::: methode Quand un dénominateur est multiple de l'autre
Utiliser le plus grand des deux dénominateurs comme partage commun. **Expliquer le découpage**, puis compter les parts de même taille. Ici les changements de partage se font avec les tables de multiplication.
:::

::: exemple Des quarts et des huitièmes
Pour $\frac14+\frac38$, chaque quart est partagé en deux huitièmes : $\frac14=\frac28$.

$$\frac28+\frac38=\frac58$$

[IMAGE_4]

:::

::: exemple Soustraire et retrouver une écriture simple
Dans $\frac78-\frac14$, un quart devient deux huitièmes.

$$\frac78-\frac28=\frac58$$

On peut aussi rencontrer $\frac68=\frac34$ : regrouper les huitièmes deux par deux donne des quarts. Une réponse n'a pas besoin d'être transformée si ce n'est pas demandé, mais une écriture plus simple peut aider à la comprendre.
:::

::: retenir Mes contrôles
- Je garde la même unité et j'explique les changements de partage.
- Pour comparer, je choisis d'abord la méthode la plus simple : mêmes parts, même nombre de parts, repère $1$, ou partage commun.
- Pour ajouter ou retirer, je compte des parts de même taille.
- Une somme de quantités positives augmente la quantité de départ ; un retrait la diminue. Je vérifie les unités et le sens de ma réponse.
:::
''')
write('fiche_233.txt',r'''
Titre: Comparer et calculer avec des fractions

<!-- optitab:1 -->
::: retenir Des écritures égales
Chaque tiers coupé en deux donne deux sixièmes : $\frac23=\frac46$. On change le partage et le nombre de parts **ensemble**, sans changer la quantité.

[IMAGE_1]
:::

::: methode Comparer
- **Même dénominateur** : comparer les numérateurs.
- **Même numérateur positif** : pour la même unité, le plus petit dénominateur donne les plus grandes parts.
- **Repère $1$** : $\frac78<1<\frac98$.
- Sinon, chercher un partage commun, au plus $60$ parts dans nos comparaisons. Expliquer le découpage : $\frac23=\frac8{12}$ et $\frac34=\frac9{12}$, donc $\frac23<\frac34$.
:::

::: methode Additionner ou soustraire
Compter des parts de **même taille**. Garder leur dénominateur.

$$\frac2{10}+\frac3{10}=\frac5{10}$$
Si un dénominateur est multiple de l'autre, changer d'abord le partage avec les tables. Un quart fait deux huitièmes :

$$\frac14+\frac38=\frac28+\frac38=\frac58$$
:::

::: attention Avant de valider
Je n'additionne pas les dénominateurs. Je transforme les deux nombres d'une fraction ensemble. Je vérifie la même unité et si le résultat est plausible.
:::
''')
EX=[]
def ex(eid,title,diff,intro,qs,cor,sol,attention):
    b=f'=== {title}\nId: {eid}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{intro}\n\n'
    b+='\n'.join(f'{i}. {q}' for i,q in enumerate(qs,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
    for i,(titre,meth,etapes,result) in enumerate(cor,1):
        b+=f'\n## Question {i} : {titre}\n\n::: methode\n{meth}\n:::\n'
        for t,c in etapes:b+=f'\n::: etape {t}\n{c}\n:::\n'
        b+=f'\n::: resultat\n{result}\n:::\n'
    b+=f'\n::: attention Erreur fréquente\n{attention}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
    b+='\n'.join(f'{i}. {q}' for i,q in enumerate(sol,1));EX.append(b)
def nl(s):return s.replace(r'\n','\n')

ex(3909,'Découverte - Changer des quarts en huitièmes','easy',nl(r'Les deux bandes représentent la même unité. La première montre $\frac34$ de cette unité.\n\n[IMAGE_1]'),[
r'Reproduire et colorier la même longueur sur la bande en huitièmes. Compléter $\frac34=\frac{\square}{8}$ et expliquer.',r'Compléter $\frac{15}{\square}=\frac34$ en justifiant le nouveau partage.',r'Adam multiplie seulement le numérateur par $2$ et obtient $\frac64$. A-t-il conservé la quantité ?'],[
('Couper les quarts en deux','Chaque quart devient deux huitièmes.',[('Compter les nouvelles parts',nl(r'Le partage passe de $4$ à $8$ parts : $4\times2=8$. Les $3$ parts coloriées en donnent $3\times2=6$. La longueur coloriée reste identique.\n\n[IMAGE_2]'))],r'On colorie **$6$ huitièmes** : $\frac34=\frac68$.'),
('Trouver le partage manquant','Chercher combien de nouvelles parts remplacent chaque quart.',[('Utiliser la table de $3$',r'$3\times5=15$ : chaque quart devient cinq petites parts. L’unité en contient donc $4\times5=20$.')],r'Le dénominateur est **$20$** : $\frac{15}{20}=\frac34$.'),
('Examiner la proposition','Comparer le nombre de quarts avant et après.',[('Garder la taille des parts',r'$\frac64$ représente six quarts au lieu de trois. Les parts gardent la même taille ; on en prend deux fois plus. De plus $\frac34<1$ alors que $\frac64>1$.')],r'**Non.** Adam a doublé la quantité ; il fallait aussi changer le dénominateur.')],
[r'$\frac34=\frac68$ ; chaque quart donne deux huitièmes.',r'$20$.',r'Non, $\frac64$ est deux fois plus grand que $\frac34$.'],r'Changer seulement le numérateur change la quantité représentée.')

ex(3906,'Découverte - Des huitièmes de même taille','easy',nl(r'Chaque bande représente la même unité, partagée en huit parts égales.\n\n[IMAGE_1]'),[
r'Reproduire les bandes : colorier $\frac38$ sur la première et $\frac58$ sur la seconde. Comparer les deux fractions.',r'Quelle est la différence entre la plus grande et la plus petite ? Donner aussi une écriture en quarts.'],[
('Comparer des parts identiques','Les parts ont la même taille ; comparer leur nombre.',[('Colorier et compter',nl(r'On colorie $3$ parts sur la première et $5$ sur la seconde. Comme $3<5$, la seconde longueur est plus grande.\n\n[IMAGE_2]'))],r'**$\frac38<\frac58$.**'),
('Calculer l’écart','Retirer trois huitièmes de cinq huitièmes.',[('Soustraire puis regrouper',r'$5-3=2$ : l’écart est $\frac28$. Deux huitièmes réunis font un quart, car chaque quart contient deux huitièmes.')],r'La différence est **$\frac28=\frac14$**.')],
[r'$\frac38<\frac58$.',r'$\frac28=\frac14$.'],r'Les dénominateurs identiques décrivent la taille des parts : on les garde dans la soustraction.')

ex(3907,'Découverte - Même nombre de parts','easy',nl(r'Les bandes ont la même longueur unité. La première est partagée en cinquièmes, la seconde en huitièmes.\n\n[IMAGE_1]'),[
r'Reproduire et colorier trois parts dans chaque bande. Comparer $\frac35$ et $\frac38$ en parlant de la taille des parts.',r'Comparer $\frac76$ et $\frac7{12}$ sans changer de dénominateur. Expliquer.'],[
('Comparer trois parts','À nombre de parts égal, comparer la taille d’une part.',[('Observer le partage',nl(r'Un cinquième est plus grand qu’un huitième de la même unité. Trois cinquièmes forment donc une longueur plus grande que trois huitièmes.\n\n[IMAGE_2]'))],r'**$\frac35>\frac38$.**'),
('Comparer sept parts','Un sixième contient deux douzièmes de la même unité.',[('Comparer les tailles',r'On prend sept parts dans chaque cas. Les sixièmes sont deux fois plus grands que les douzièmes. On peut aussi vérifier : $7>6$, donc $\frac76>1$ ; $7<12$, donc $\frac7{12}<1$.')],r'**$\frac76>\frac7{12}$.**')],
[r'$\frac35>\frac38$.',r'$\frac76>\frac7{12}$.'],r'Un dénominateur plus grand signifie des parts plus petites pour une même unité. Le nombre de parts doit aussi être pris en compte.')

ex(3910,'Entraînement - Choisir un partage commun','medium',r'Comparer les fractions suivantes avec un partage commun adapté.',[
r'Comparer $\frac74$ et $\frac{17}{10}$ avec des vingtièmes. Expliquer chaque transformation.',r'Comparer $\frac{13}{15}$ et $\frac{17}{20}$ avec des soixantièmes. Expliquer chaque transformation.'],[
('Utiliser des vingtièmes','Chaque quart fait cinq vingtièmes ; chaque dixième fait deux vingtièmes.',[('Transformer chaque fraction',r'$4\times5=20$ et $7\times5=35$ : $\frac74=\frac{35}{20}$. $10\times2=20$ et $17\times2=34$ : $\frac{17}{10}=\frac{34}{20}$.'),('Comparer les parts',r'Les parts sont maintenant de même taille. $35>34$ : trente-cinq vingtièmes sont plus grands que trente-quatre vingtièmes.')],r'**$\frac74>\frac{17}{10}$.**'),
('Utiliser des soixantièmes','Chaque quinzième contient quatre soixantièmes ; chaque vingtième en contient trois.',[('Effectuer les changements de partage',r'$15\times4=60$, $13\times4=52$ : $\frac{13}{15}=\frac{52}{60}$. $20\times3=60$, $17\times3=51$ : $\frac{17}{20}=\frac{51}{60}$.'),('Comparer les numérateurs',r'$52>51$ : à partage égal, cinquante-deux parts sont plus grandes que cinquante et une.')],r'**$\frac{13}{15}>\frac{17}{20}$.**')],
[r'$\frac74>\frac{17}{10}$.',r'$\frac{13}{15}>\frac{17}{20}$.'],r'On choisit un partage commun, puis on transforme aussi le nombre de parts. Modifier seulement le dénominateur fausserait la comparaison.')

ex(3912,'Entraînement - Ajouter et retirer des parts','medium',nl(r'Les calculs portent sur des parts d’une même unité. La bande en quarts peut servir à vérifier la dernière question.\n\n[IMAGE_1]'),[
r'Calculer $\frac38+\frac28$.',r'Calculer $\frac{11}{8}-\frac78$ et donner une écriture plus simple.',r'Mehdi écrit : « $\frac14+\frac14=\frac28$ ». Expliquer son erreur et corriger avec la bande.'],[
('Additionner des huitièmes','Réunir les parts en gardant leur taille.',[('Compter',r'$3+2=5$. On a cinq parts d’un partage en huit, donc cinq huitièmes.')],r'**$\frac38+\frac28=\frac58$.**'),
('Retirer des huitièmes','Soustraire les nombres de parts, puis regrouper si possible.',[('Calculer puis reconnaître la moitié',r'$11-7=4$, donc $\frac{11}{8}-\frac78=\frac48$. Quatre des huit parts égales couvrent la moitié de l’unité.')],r'**$\frac{11}{8}-\frac78=\frac48=\frac12$.**'),
('Corriger Mehdi','Revenir à la taille des parts : ce sont toujours des quarts.',[('Réunir deux quarts',nl(r'Un quart et un quart font deux quarts. On ne redécoupe pas l’unité en huit : le dénominateur reste $4$.\n\n[IMAGE_2]'))],r'**$\frac14+\frac14=\frac24=\frac12$.** Mehdi a additionné les dénominateurs à tort.')],
[r'$\frac58$.',r'$\frac48=\frac12$.',r'$\frac24=\frac12$, pas $\frac28$.'],r'Additionner les numérateurs ne signifie pas additionner les dénominateurs : les parts gardent leur taille.')

ex(3919,'Entraînement - Changer de parts avant le calcul','medium',nl(r'Calculer en expliquant chaque changement de partage. Le support gradué en huitièmes permet de représenter la première somme.\n\n[IMAGE_1]'),[
r'$\frac32+\frac78$. Donner aussi une écriture avec un entier et une fraction inférieure à $1$.',r'$\frac56-\frac1{12}$. Donner aussi une écriture en quarts.',r'$\frac{11}{40}-\frac18$.'],[
('Additionner en huitièmes','Chaque demi contient quatre huitièmes.',[('Transformer les trois demis',r'$2\times4=8$ et $3\times4=12$ : $\frac32=\frac{12}{8}$.'),('Additionner et regrouper',nl(r'$12+7=19$, donc $\frac{12}{8}+\frac78=\frac{19}{8}$. Seize huitièmes font deux unités, et il reste trois huitièmes : $19=16+3$.\n\n[IMAGE_2]'))],r'**$\frac32+\frac78=\frac{19}{8}=2+\frac38$.**'),
('Soustraire en douzièmes','Chaque sixième contient deux douzièmes.',[('Transformer puis retirer',r'$6\times2=12$, $5\times2=10$ : $\frac56=\frac{10}{12}$. On retire un douzième : $10-1=9$, donc il reste $\frac9{12}$.'),('Regrouper en quarts',r'Un quart contient trois douzièmes. Les neuf douzièmes font donc trois quarts.')],r'**$\frac56-\frac1{12}=\frac9{12}=\frac34$.**'),
('Soustraire en quarantièmes','Chaque huitième contient cinq quarantièmes.',[('Transformer puis compter',r'$8\times5=40$ : $\frac18=\frac5{40}$. Il reste $11-5=6$ quarantièmes.')],r'**$\frac{11}{40}-\frac18=\frac6{40}$.**')],
[r'$\frac{19}{8}=2+\frac38$.',r'$\frac9{12}=\frac34$.',r'$\frac6{40}$.'],r'On explique comment une ancienne part devient plusieurs nouvelles parts, puis on effectue le calcul. Une somme peut dépasser une unité.')

ex(3921,'Problème - Le ruban de l’atelier','medium',nl(r'Un atelier possède un ruban de $\frac78$ de mètre. On coupe un morceau de $\frac14$ de mètre pour décorer une carte. Le schéma représente un mètre partagé en huitièmes.\n\n[IMAGE_1]'),[
r'Quelle longueur de ruban reste-t-il ? Justifier le changement de partage.',r'Le ruban restant suffit-il pour une décoration de $\frac12$ mètre ? Quelle longueur resterait-il après cette seconde coupe ?'],[
('Retirer le premier morceau','Exprimer les quarts en huitièmes pour retirer des parts de même taille.',[('Convertir puis soustraire',nl(r'Chaque quart fait deux huitièmes : $\frac14=\frac28$. On retire deux des sept huitièmes : $7-2=5$.\n\n[IMAGE_2]'))],r'Il reste **$\frac58$ de mètre**.'),
('Prévoir la seconde coupe','Comparer le reste à un demi, puis soustraire.',[('Exprimer le demi',r'Un demi fait quatre huitièmes : $\frac12=\frac48$. Cinq huitièmes sont plus grands que quatre : la coupe est possible.'),('Calculer le nouveau reste',r'$\frac58-\frac48=\frac18$. On vérifie que les deux morceaux et le reste font le ruban initial : $2+4+1=7$ huitièmes.')],r'**Oui.** Après la seconde coupe, il reste **$\frac18$ de mètre**.')],
[r'$\frac58$ de mètre.',r'Oui ; il restera $\frac18$ de mètre.'],r'On retire la longueur coupée de la longueur disponible, en gardant le mètre comme unité.')

ex(3922,'Problème - Choisir la bouteille pour la gourde','medium',nl(r'Une gourde vide peut contenir exactement $1$ litre. On veut y verser toute l’eau d’une seule des deux bouteilles : A contient $\frac{11}{12}$ de litre, B contient $\frac76$ de litre. Les schémas indiquent seulement les partages à utiliser.\n\n[IMAGE_1]'),[
r'Quelle bouteille peut-on vider entièrement dans la gourde sans déborder ? Justifier en comparant à $1$.',r'Avec la bouteille qui convient, quelle quantité manque-t-il pour remplir la gourde ?',r'Pour l’autre bouteille, quelle quantité resterait-il dans la bouteille après avoir rempli la gourde ?'],[
('Choisir sans calcul compliqué','Comparer chaque quantité à la capacité d’un litre.',[('Utiliser une unité complète',nl(r'Un litre vaut $\frac{12}{12}$ de litre : $11<12$, donc A contient moins d’un litre. Un litre vaut $\frac66$ de litre : $7>6$, donc B en contient plus.\n\n[IMAGE_2]'))],r'**La bouteille A convient.** $\frac{11}{12}<1<\frac76$.'),
('Calculer ce qui manque','Retirer l’eau versée de la capacité entière.',[('Compter les douzièmes',r'$1=\frac{12}{12}$ et $12-11=1$. Donc $1-\frac{11}{12}=\frac1{12}$.')],r'Il manque **$\frac1{12}$ de litre**.'),
('Calculer l’eau en trop','Retirer un litre de la quantité de B.',[('Compter les sixièmes',r'$1=\frac66$ et $7-6=1$. Donc $\frac76-1=\frac16$.')],r'Il resterait **$\frac16$ de litre dans B**.')],
[r'A ; $\frac{11}{12}<1<\frac76$.',r'$\frac1{12}$ de litre.',r'$\frac16$ de litre.'],r'Le plus grand numérateur ne suffit pas à désigner la plus grande fraction. Ici le repère d’un litre permet de décider directement.')

ex(3924,'Problème - Préparer le club de lecture','medium',nl(r'Ana, Bilal et Chloé lisent le même livre. Ana en a lu $\frac35$, Bilal $\frac7{10}$ et Chloé $\frac34$. Pour animer la discussion, il faut avoir lu au moins $\frac23$ du livre. Les bandes représentent chacune le livre entier.\n\n[IMAGE_1]'),[
r'Qui est le plus avancé ? Ranger les trois avancées par ordre croissant en utilisant des vingtièmes.',r'Quels élèves peuvent animer la discussion ? Justifier pour chacun la comparaison avec $\frac23$.'],[
('Comparer les avancées','Exprimer les trois quantités en vingtièmes du même livre.',[('Changer les partages',r'Chaque cinquième fait quatre vingtièmes : $\frac35=\frac{12}{20}$. Chaque dixième fait deux vingtièmes : $\frac7{10}=\frac{14}{20}$. Chaque quart fait cinq vingtièmes : $\frac34=\frac{15}{20}$.'),('Ranger les nombres de parts',nl(r'$12<14<15$ : Ana est derrière Bilal, lui-même derrière Chloé.\n\n[IMAGE_2]'))],r'**$\frac35<\frac7{10}<\frac34$. Chloé est la plus avancée.**'),
('Vérifier le seuil pour chacun','Choisir un partage commun simple avec deux tiers.',[('Pour Ana et Bilal : des trentièmes',r'Chaque cinquième fait six trentièmes : $\frac35=\frac{18}{30}$. Chaque tiers fait dix trentièmes : $\frac23=\frac{20}{30}$. Ana n’atteint pas le seuil. Chaque dixième fait trois trentièmes : $\frac7{10}=\frac{21}{30}$ ; Bilal dépasse le seuil.'),('Pour Chloé : des douzièmes',r'Chaque quart fait trois douzièmes : $\frac34=\frac9{12}$. Chaque tiers fait quatre douzièmes : $\frac23=\frac8{12}$. Comme $9>8$, Chloé dépasse le seuil.')],r'**Bilal et Chloé** peuvent animer ; **Ana** doit encore lire.')],
[r'$\frac35<\frac7{10}<\frac34$ ; Chloé.',r'Bilal et Chloé.'],r'Les fractions portent ici sur le même livre. « Au moins » comprend l’égalité, même si aucun des trois élèves n’est exactement au seuil.')

ex(3926,'Synthèse - Une promenade à terminer','hard',nl(r'Une promenade mesure $\frac54$ de kilomètre. Une classe parcourt d’abord $\frac38$ de kilomètre, puis encore $\frac12$ kilomètre. Une autre classe a déjà parcouru $\frac{11}{12}$ de kilomètre sur le même trajet.\n\n[IMAGE_1]'),[
r'Quelle distance la première classe a-t-elle parcourue en tout ? Expliquer le changement de partage.',r'Quelle distance lui reste-t-il pour terminer la promenade ? Vérifier avec la distance totale.',r'Quelle classe est la plus avancée ? Comparer avec des vingt-quatrièmes.'],[
('Réunir les deux étapes','Exprimer le demi-kilomètre en huitièmes de kilomètre.',[('Transformer puis ajouter',r'Chaque demi contient quatre huitièmes : $\frac12=\frac48$. Les deux étapes font $3+4=7$ huitièmes de kilomètre.')],r'La première classe a parcouru **$\frac78$ de kilomètre**.'),
('Calculer la distance restante','Exprimer la promenade entière en huitièmes, puis retirer la distance parcourue.',[('Changer les quarts en huitièmes',r'Chaque quart fait deux huitièmes : $\frac54=\frac{10}{8}$.'),('Soustraire et vérifier',nl(r'$10-7=3$ : il reste $\frac38$ de kilomètre. Vérification : $\frac78+\frac38=\frac{10}{8}=\frac54$.\n\n[IMAGE_2]'))],r'Il reste **$\frac38$ de kilomètre** à parcourir.'),
('Comparer les deux classes','Utiliser des vingt-quatrièmes de kilomètre pour les deux distances parcourues.',[('Transformer les huitièmes et les douzièmes',r'Chaque huitième contient trois vingt-quatrièmes : $\frac78=\frac{21}{24}$. Chaque douzième en contient deux : $\frac{11}{12}=\frac{22}{24}$.'),('Comparer les numérateurs',r'$21<22$ : la première classe a parcouru une plus petite distance que l’autre.')],r'**La deuxième classe est plus avancée** : $\frac78<\frac{11}{12}$.')],
[r'$\frac78$ de kilomètre.',r'$\frac38$ de kilomètre.',r'La deuxième classe ; $\frac{21}{24}<\frac{22}{24}$.'],r'Les fractions données sont des distances en kilomètres, et non des fractions de la promenade. Le trajet entier mesure plus d’un kilomètre.')

write('exercices.txt','\n\n===\n\n'.join(EX))
gardes={3909,3906,3907,3910,3912,3919,3921,3922,3924,3926}
meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
write('exercices_retires.txt','\n'.join(f"{e['id']} # {e['titre']} — entraînement de même compétence repris dans les dix tâches distinctes conservées." for e in meta['exercices'] if e['id'] not in gardes))
print('294 : cours, fiche, dix exercices rédigés.')
