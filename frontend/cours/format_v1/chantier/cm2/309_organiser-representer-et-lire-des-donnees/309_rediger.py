# -*- coding: utf-8 -*-
"""Rédaction originale CM2 : enquêtes, tableaux et graphiques, sans base de données."""
from pathlib import Path
import json,re
D=Path(__file__).resolve().parent
def save(n,t):
 t=t.strip()+'\n'
 t=re.sub(r'(\d|\$[^$\n]+\$) +(cm|mm|mL|°C)\b',lambda m:m[1]+'\u00a0'+m[2],t)
 (D/n).write_text(t,encoding='utf8')
save('cours_310.txt',r'''
Titre: Organiser, représenter et lire des données

<!-- optitab:1 -->
::: objectifs
- Recueillir des réponses et produire un tableau.
- Lire et construire des barres ou des points dans un repère.
- Lire une courbe et un diagramme circulaire avec leur légende.
- Choisir les bonnes informations pour résoudre un problème et vérifier un graphique.
:::

## I. D'une question à un tableau

La classe veut connaître le **moyen principal utilisé pour venir à l'école ce matin**. On pose la même question à chaque élève ; chacun donne une seule réponse : à pied, à vélo, en bus ou en voiture. On note les réponses au fur et à mesure, sans les compter deux fois.

::: definition Donnée et effectif
Une **donnée** est une information recueillie : une réponse à une enquête ou le résultat d'une mesure. L'**effectif** est le nombre de réponses d'une catégorie.
:::

::: methode Recueillir puis organiser
1. Préciser qui répond, la question posée et le moment du relevé.
2. Noter une réponse par personne ; si plusieurs moyens sont utilisés, choisir une règle commune, par exemple le trajet le plus long.
3. Trier les réponses et les compter dans un tableau.
4. Vérifier que la somme des effectifs retrouve le nombre de réponses.
:::

Voici un petit exemple fictif après le dépouillement.

[IMAGE_4]

::: exemple Contrôler le total
Six élèves sont à pied, quatre à vélo, deux en bus et quatre en voiture : $6+4+2+4=16$. Le tableau décrit **16 réponses**. « À pied » est la réponse la plus fréquente ; elle ne représente pourtant pas plus de la moitié des 16 réponses.
:::

::: conseil Une vraie enquête
En classe, on peut préparer une feuille avec les quatre catégories, poser la question puis faire un trait de comptage pour chaque réponse. On compare ensuite le total au nombre de personnes interrogées. Pour une mesure, on conserve la même unité et on note la date ou l'étape du relevé.
:::

## II. Croiser une ligne et une colonne

Un tableau à double entrée permet de classer deux informations à la fois.

| Classe | Musée | Forêt |
|---|---|---|
| CM2 A | 14 | 10 |
| CM2 B | 9 | 15 |

::: methode Lire la bonne case
Suivre la ligne de la classe et la colonne de la sortie. Leur croisement donne une valeur. Pour une question sur les deux classes, additionner les deux cases utiles.
:::

::: exemple Case ou total ?
Pour **CM2 B et forêt**, on lit **15 élèves**. Pour le musée dans les deux classes, on calcule $14+9=23$ élèves. Une case et un total de colonne ne répondent pas à la même question.
:::

## III. Lire et produire des barres

[IMAGE_1]

::: methode Lire l'échelle
Lire le titre et les catégories. L'axe vertical indique ici le **nombre de prêts de livres**. Les graduations avancent de **5 en 5**. On suit le sommet d'une barre horizontalement jusqu'à l'axe : le mardi, on lit 25 prêts.
:::

::: exemple Comparer et réunir
Les quatre hauteurs valent 15, 25, 20 et 35 prêts. Le total est $15+25+20+35=95$. Le jeudi dépasse le lundi de $35-15=20$ prêts.
:::

::: methode Construire un diagramme en barres
1. Écrire un titre et nommer les axes avec l'unité.
2. Partir de zéro et choisir un pas régulier adapté au plus grand effectif.
3. Placer une catégorie par barre, avec une même largeur et des espaces réguliers.
4. Tracer chaque barre jusqu'à la bonne valeur. Ne pas relier les sommets : les catégories ne sont pas des dates d'une mesure continue.
:::

::: attention
Un intervalle peut valoir 2, 5 ou 10 : il ne vaut pas toujours 1. Compter les carreaux sans lire les nombres de l'axe donne une mauvaise réponse.
:::

## IV. Des mesures aux points et aux courbes

On suit deux plantes fictives. Les semaines sont sur l'axe horizontal ; la hauteur en centimètres est sur l'axe vertical.

[IMAGE_2]

::: methode Produire des points
Dans le tableau des mesures, prendre ensemble la semaine et la hauteur. Se placer au-dessus de la semaine puis à la hauteur voulue ; marquer le point. Garder la même graduation. Pour suivre une évolution, on peut relier les points d'une même plante dans l'ordre des semaines.
:::

::: exemple Lire la légende
La légende distingue **A par des ronds** et **B par des carrés**, même sans couleur. En semaine 3, A mesure 12 cm et B mesure 14 cm. L'écart vaut $14-12=2$ cm. Entre les semaines 2 et 3, B passe de 8 cm à 14 cm : sa croissance vaut $14-8=6$ cm.
:::

::: attention Point mesuré ou trait de liaison ?
Les points correspondent aux relevés. Un trait entre deux points aide à voir l'évolution ; il ne fournit pas une nouvelle mesure exacte entre les deux semaines. Une plante plus haute n'est pas toujours celle qui a le plus grandi pendant le dernier intervalle.
:::

## V. Les parts d'un disque

Un diagramme circulaire partage un **total**. La légende associe chaque secteur à une catégorie. Ici, le disque représente 40 élèves ; un secteur plus grand représente davantage d'élèves.

[IMAGE_3]

::: exemple Lire des parts simples
La marche occupe la moitié : $40\div2=20$ élèves. Le vélo occupe un quart : $40\div4=10$. Le bus et la voiture occupent chacun un huitième : $40\div8=5$. Vérification : $20+10+5+5=40$.
:::

::: attention Le total est indispensable
Une moitié ne signifie pas toujours 20 élèves : c'est 20 sur un total de 40, mais 12 sur un total de 24. On lit les parts simples sans calcul d'angle ni pourcentage.
:::

## VI. Choisir, résoudre et contrôler

| Pour… | On peut choisir… |
|---|---|
| Retrouver une valeur ou croiser deux critères | Un tableau |
| Comparer des catégories | Des barres |
| Suivre des mesures au fil du temps | Des points, éventuellement reliés |
| Montrer les parts d'un total connu | Un disque partagé |

::: methode Résoudre un problème avec des données
Lire la question. Repérer le document, les catégories, l'unité et l'échelle. Prélever seulement les données utiles, y compris celles du texte. Faire le calcul en une ou deux étapes, puis répondre avec l'unité et le sens du résultat.
:::

::: attention Un graphique peut tromper
Contrôler l'origine de l'axe, le pas des graduations, la légende et l'accord avec le tableau. Si l'axe commence à 50, deux barres qui dépassent de 10 et de 20 représentent 60 et 70 : les valeurs ne doublent pas. Pour comparer les hauteurs, redessiner avec une origine à zéro.
:::

::: retenir
**Question précise → données recueillies → tableau vérifié → représentation adaptée → lecture expliquée.** On ne fabrique pas une information absente. Toutes les données numériques de ce chapitre sont fictives et servent à s'entraîner.
:::
''')
save('fiche_248.txt',r'''
Titre: Organiser, représenter et lire des données

<!-- optitab:1 -->
::: retenir Recueillir et organiser
Poser la même question à tous ; noter chaque réponse une seule fois. Regrouper par catégorie. L'effectif est le nombre de réponses de la catégorie. Vérifier : somme des effectifs = nombre de réponses.
:::

::: methode Lire chaque représentation
- **Tableau** : croiser l'en-tête de ligne et celui de colonne ; distinguer une case d'un total.
- **Barres** : lire les catégories, l'origine, le pas des graduations et l'unité ; suivre le sommet jusqu'à l'axe.
- **Points ou courbe** : lire les deux axes et la légende ; prendre la date et la mesure d'un même point.
- **Disque** : lire la légende et le total ; une moitié vaut le total divisé par 2, un quart par 4, un huitième par 8.
:::

::: retenir Construire
Donner un titre ; nommer les axes et les unités ; garder un pas régulier. Barres : même largeur, origine à zéro. Points : placer chaque couple date/mesure ; relier seulement ceux d'une même série, dans l'ordre du temps. Distinguer les séries par des symboles et une légende.
:::

::: methode Répondre à un problème
Chercher les données utiles dans le texte et le document. Réunir : additionner. Comparer ou trouver un reste : soustraire. Expliquer le résultat avec son unité. Vérifier qu'il répond à la question.
:::

::: attention
La graduation ne vaut pas toujours 1. Une part de disque ne donne pas un effectif sans le total. Un trait entre deux mesures n'est pas une mesure supplémentaire. Une origine tronquée peut déformer la comparaison des hauteurs.
:::
''')
EX=[]
def ex(i,typ,title,intro,questions,answers,solution,error,diff):
 t=f'=== {typ} - {title}\nId: {i}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{intro.strip()}\n\n'
 t+='\n'.join(f'{k}. {q}' for k,q in enumerate(questions,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for k,(head,meth,steps,result) in enumerate(answers,1):
  t+=f'\n## Question {k} : {head}\n\n::: methode\n{meth}\n:::\n'
  for title,body in steps:t+=f'\n::: etape {title}\n{body}\n:::\n'
  t+=f'\n::: resultat\n{result}\n:::\n'
 t+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
 t+='\n'.join(f'{k}. {a}' for k,a in enumerate(solution,1))+'\n'
 EX.append(t)
ex(4226,'Découverte','Préparer et dépouiller une enquête',r'''
Une classe veut connaître le moyen principal utilisé pour venir à l'école **ce matin**. Chaque élève choisit une seule réponse : pied, vélo ou bus. Voici douze réponses fictives, dans l'ordre :

**pied ; vélo ; bus ; pied ; vélo ; pied ; bus ; vélo ; pied ; bus ; pied ; vélo.**

[IMAGE_1]
''',[
"Écrire une question d'enquête claire et deux précautions pour bien recueillir les réponses.",
"Reproduire et compléter le tableau des effectifs. Vérifier le total.",
"Quel moyen arrive en tête ? Est-il choisi par plus de la moitié des élèves ? Justifier."
],[
("Une collecte claire","Préciser le trajet, le moment et une seule réponse par personne.",[("Préparer la question","Par exemple : « Quel moyen principal as-tu utilisé pour venir à l'école ce matin : pied, vélo ou bus ? » Si plusieurs moyens sont utilisés, convenir du moyen correspondant au trajet le plus long."),("Éviter les doubles comptes","Poser la même question à chacun et noter une seule réponse par élève. Cocher chaque élève interrogé pour ne pas l'interroger deux fois.")],"Même question, un moment précis et une réponse comptée une fois par élève."),
("Compter chaque catégorie","Relire la liste en cochant une réponse après l'autre.",[("Dépouiller","Pied apparaît aux places 1, 4, 6, 9 et 11 : 5 réponses. Vélo apparaît aux places 2, 5, 8 et 12 : 4. Bus apparaît aux places 3, 7 et 10 : 3.\n\n[IMAGE_2]"),("Contrôler",r"$5+4+3=12$ : on retrouve les douze réponses.")],"Pied : 5 ; vélo : 4 ; bus : 3 ; total : 12."),
("Fréquent ne signifie pas plus de la moitié","Comparer le plus grand effectif à la moitié du total.",[("Comparer",r"5 est le plus grand effectif. La moitié de 12 vaut $12\div2=6$ ; 5 est inférieur à 6.")],"Pied arrive en tête, mais n'est pas choisi par plus de la moitié des élèves.")
],["Une question précise ; même question pour tous et une réponse par personne.","5 à pied, 4 à vélo, 3 en bus ; total 12.","Pied ; non, car 5 est inférieur à la moitié de 12, soit 6."],"Ne pas confondre nombre de catégories (3) et nombre de réponses (12).",'easy')
ex(4222,'Découverte','Croiser les deux entrées du tableau',r'''
Chaque élève choisit **une seule sortie**. Le tableau donne les réponses de deux classes fictives.

[IMAGE_1]
''',[
"Combien d'élèves de CM2 B choisissent la forêt ? Indiquer la ligne et la colonne lues.",
"Combien d'élèves choisissent le musée dans les deux classes réunies ?",
"Combien d'élèves ont répondu en tout ? Vérifier par deux regroupements différents."
],[
("Lire une case","Croiser la classe avec la sortie demandée.",[("Suivre les en-têtes","La ligne CM2 B et la colonne Forêt se croisent dans la case 15.")],"15 élèves de CM2 B choisissent la forêt."),
("Additionner la bonne colonne","Réunir seulement les deux effectifs du musée.",[("Calculer",r"CM2 A : 14 ; CM2 B : 9. Donc $14+9=23$ élèves.")],"23 élèves choisissent le musée."),
("Contrôler le total","Additionner les lignes, puis les colonnes, sans recompter les totaux.",[("Par classes",r"CM2 A : $14+10=24$. CM2 B : $9+15=24$. Total : $24+24=48$."),("Par sorties",r"Musée : 23. Forêt : $10+15=25$. On retrouve $23+25=48$.\n\n[IMAGE_2]".replace(r'\n','\n'))],"48 élèves ont répondu.")
],["15 élèves : ligne CM2 B, colonne Forêt.","23 élèves.","48 élèves, vérifiés par lignes et par colonnes."],"Ne pas additionner les cases et les totaux : ce serait compter certaines réponses deux fois.",'easy')
ex(4223,'Découverte','Lire des barres graduées de cinq en cinq',r'''
Le graphique représente des prêts fictifs de livres sur quatre jours. Une graduation de l'axe vertical vaut **5 prêts**.

[IMAGE_1]
''',[
"Lire le nombre de prêts du mardi et du jeudi. Expliquer comment utiliser la graduation.",
"Calculer le nombre total de prêts sur les quatre jours.",
"Quel jour compte le plus de prêts ? De combien dépasse-t-il le lundi ?"
],[
("Lire deux hauteurs","Suivre horizontalement le sommet jusqu'à l'axe vertical.",[("Compter les intervalles",r"Mardi monte à 5 intervalles : $5\times5=25$. Jeudi monte à 7 intervalles : $7\times5=35$.")],"Mardi : 25 prêts ; jeudi : 35 prêts."),
("Réunir les quatre jours","Lire chaque barre, puis additionner les prêts.",[("Lire et calculer",r"Lundi : 15 ; mardi : 25 ; mercredi : 20 ; jeudi : 35. $15+25=40$ et $20+35=55$, donc $40+55=95$.")],"95 prêts sur quatre jours."),
("Comparer deux jours","Choisir le plus grand effectif puis calculer l'écart avec lundi.",[("Différence",r"Jeudi a la barre la plus haute, avec 35 prêts. $35-15=20$.\n\n[IMAGE_2]".replace(r'\n','\n'))],"Jeudi est en tête, avec 20 prêts de plus que lundi.")
],["Mardi 25, jeudi 35 prêts.","95 prêts.","Jeudi ; 20 prêts de plus que lundi."],"Le sommet à la cinquième graduation vaut 25 prêts, pas 5 prêts.",'easy')
ex(4230,'Entraînement','Construire quatre barres',r'''
Vingt élèves fictifs choisissent chacun leur animal préféré.

| Animal | Effectif |
|---|---|
| Chat | 8 |
| Chien | 6 |
| Lapin | 4 |
| Oiseau | 2 |

Reproduire le repère. Les graduations verticales vont de 2 en 2.

[IMAGE_1]
''',[
"Donner un titre et nommer les deux axes. Quelle graduation verticale suffit pour le plus grand effectif ?",
"Construire les quatre barres : même largeur et espaces réguliers. Expliquer leurs hauteurs en intervalles.",
"Vérifier le total. Peut-on dire que plus de la moitié des élèves préfèrent le chat ?"
],[
("Préparer le diagramme","Nommer ce qui est classé et ce qui est compté.",[("Titre et axes","Titre possible : « Animal préféré de 20 élèves ». Axe horizontal : animal. Axe vertical : nombre d'élèves. L'effectif maximal est 8 : un axe allant jusqu'à 8 suffit ; le repère fourni va jusqu'à 10.")],"Catégories sur l'axe horizontal ; nombre d'élèves sur l'axe vertical, gradué de 2 en 2."),
("Tracer à la bonne hauteur","Diviser chaque effectif par 2 pour compter les intervalles.",[("Quatre hauteurs",r"Chat : $8\div2=4$ intervalles ; chien : $6\div2=3$ ; lapin : $4\div2=2$ ; oiseau : $2\div2=1$. Tracer les barres depuis zéro.\n\n[IMAGE_2]".replace(r'\n','\n'))],"Barres de hauteurs 8, 6, 4 et 2 élèves."),
("Vérifier et interpréter","Contrôler la somme puis comparer à la moitié.",[("Total et moitié",r"$8+6+4+2=20$. La moitié vaut $20\div2=10$ ; 8 est inférieur à 10.")],"Total : 20 élèves. Le chat est le plus fréquent, mais n'est pas choisi par plus de la moitié.")
],["Titre et axes nommés ; le maximum est 8.","Chat 8, chien 6, lapin 4, oiseau 2.","Total 20 ; non, 8 est inférieur à 10."],"Garder le même pas et la même largeur pour toutes les barres ; ne pas relier leurs sommets.",'medium')
ex(4231,'Entraînement','Placer et distinguer deux séries de points',r'''
Voici des mesures fictives de hauteur de deux plantes, en centimètres.

| Semaine | A | B |
|---|---|---|
| 1 | 6 | 8 |
| 2 | 10 | 8 |
| 3 | 12 | 14 |
| 4 | 18 | 16 |

[IMAGE_1]

L'axe vertical est gradué de 2 cm en 2 cm.
''',[
"Placer les quatre points de A avec des ronds et les quatre points de B avec des carrés. Ajouter la légende, puis relier les points d'une même plante dans l'ordre du temps.",
"En semaine 3, quelle plante est la plus haute, et de combien ? Quelle plante a le plus grandi entre les semaines 1 et 4 ?",
"Entre quelles semaines B a-t-elle le plus grandi ? Peut-on connaître sa hauteur exacte au milieu de cet intervalle ?"
],[
("Associer semaine et hauteur","Pour chaque ligne du tableau, croiser la semaine et la hauteur.",[("Placer puis relier","A : (1 ; 6), (2 ; 10), (3 ; 12), (4 ; 18). B : (1 ; 8), (2 ; 8), (3 ; 14), (4 ; 16). La légende associe ronds à A et carrés à B. Ne pas relier un point de A à un point de B.\n\n[IMAGE_2]")],"Huit points placés ; deux courbes distinctes identifiées par la légende."),
("Distinguer hauteur et croissance","Lire à une même semaine pour comparer les hauteurs ; soustraire fin et début pour la croissance.",[("Semaine 3",r"B mesure 14 cm et A mesure 12 cm. $14-12=2$ cm : B est plus haute."),("Du premier au dernier relevé",r"A : $18-6=12$ cm de croissance. B : $16-8=8$ cm. A a davantage grandi.")],"En semaine 3, B est plus haute de 2 cm. Entre les semaines 1 et 4, A a grandi de 12 cm, contre 8 cm pour B."),
("Comparer les trois accroissements de B","Calculer les écarts entre deux semaines successives.",[("Trois différences",r"De 1 à 2 : $8-8=0$ cm. De 2 à 3 : $14-8=6$ cm. De 3 à 4 : $16-14=2$ cm."),("Limite de lecture","Le plus grand accroissement est 6 cm, de la semaine 2 à la semaine 3. Aucun relevé n'a été fait au milieu : le segment ne garantit pas une hauteur mesurée exacte à cette date.")],"Croissance maximale de B entre les semaines 2 et 3 ; hauteur exacte intermédiaire inconnue.")
],["Voir les deux séries du corrigé : ronds A, carrés B.","B de 2 cm ; croissance totale A 12 cm, B 8 cm.","Entre les semaines 2 et 3 ; non sans nouveau relevé."],"Une plante peut être plus haute à une date et avoir moins grandi sur l'ensemble du suivi.",'medium')
ex(4232,'Entraînement','Lire les parts et la légende d’un disque',r'''
Le disque représente **40 élèves fictifs** selon leur moyen de transport principal. La marche occupe une moitié, le vélo un quart, le bus et la voiture chacun un huitième. La légende permet de retrouver les secteurs.

[IMAGE_1]
''',[
"Associer les quatre catégories à leurs parts du disque. Pourquoi le disque représente-t-il bien le total ?",
"Calculer les quatre effectifs, puis vérifier leur somme.",
"Combien d'élèves utilisent le bus ou la voiture ? Dans une autre école, un disque ayant les mêmes parts suffit-il à connaître les effectifs ?"
],[
("Lire la légende et le partage","Comparer chaque secteur au disque entier.",[("Parts simples",r"Marche : $\frac12$ ; vélo : $\frac14$ ; bus : $\frac18$ ; voiture : $\frac18$. Une moitié et un quart font trois quarts ; les deux huitièmes font le quart restant.")],"Moitié pour la marche, quart pour le vélo, un huitième pour chacun des deux autres moyens : tout le disque est utilisé."),
("Passer des parts aux effectifs","Partager le total 40 par le dénominateur de chaque part.",[("Calculer",r"Marche : $40\div2=20$. Vélo : $40\div4=10$. Bus et voiture : $40\div8=5$ chacun."),("Contrôler",r"$20+10+5+5=40$.\n\n[IMAGE_2]".replace(r'\n','\n'))],"20 à pied, 10 à vélo, 5 en bus, 5 en voiture."),
("Réunir et reconnaître une information absente","Additionner les catégories demandées ; pour un autre disque, chercher son total.",[("Ici",r"Bus ou voiture : $5+5=10$ élèves."),("Dans une autre école","Les mêmes parts peuvent partager un total différent. Sans connaître ce nouveau total, on ne peut pas donner les effectifs de l'autre école.")],"10 élèves utilisent le bus ou la voiture. Les parts seules ne suffisent pas pour une autre école.")
],["Moitié, quart, huitième, huitième ; le disque entier.","20, 10, 5 et 5 élèves, soit 40.","10 élèves ; autre école : total indispensable."],"Un quart du disque signifie un quart du total, et non systématiquement 25 élèves.",'medium')
ex(4236,'Problème','Retrouver les données manquantes d’une vente',r'''
Une vente fictive a lieu sur deux jours. On compte des **produits vendus**, pas des personnes : une personne peut acheter plusieurs produits.

[IMAGE_1]
''',[
"Compléter les ventes de pains du mardi et les ventes de goûters du lundi.",
"Sur les deux jours, combien de pains de plus que de goûters ont été vendus ?",
"Le mardi, combien de produits ont été vendus en tout ? Vérifier ce résultat en utilisant le total des deux jours et celui du lundi."
],[
("Utiliser les totaux de ligne","Retirer la partie connue du total.",[("Deux soustractions",r"Pains du mardi : $313-145=168$. Goûters du lundi : $184-96=88$.\n\n[IMAGE_2]".replace(r'\n','\n'))],"Mardi : 168 pains. Lundi : 88 goûters."),
("Comparer les deux totaux","Utiliser les totaux des produits sur les deux jours.",[("Différence",r"$313-184=129$.")],"129 pains de plus que de goûters ont été vendus."),
("Réunir le mardi et vérifier autrement","Additionner les deux produits, puis contrôler avec les totaux.",[("Le mardi",r"$168+96=264$ produits."),("Vérification",r"Deux jours : $313+184=497$. Lundi : $145+88=233$. $497-233=264$, on retrouve le résultat.")],"264 produits ont été vendus mardi.")
],["168 pains mardi ; 88 goûters lundi.","129 pains de plus.","264 produits mardi, vérifiés par 497 − 233."],"Les effectifs portent sur des produits ; leur somme ne donne pas le nombre de clients.",'hard')
ex(4238,'Problème','Croiser deux graphiques environnementaux',r'''
Deux documents donnent des relevés **fictifs** pour un lieu imaginaire. Les mois sont les mêmes dans les deux documents.

[IMAGE_1]

[IMAGE_2]
''',[
"Quel mois réunit la température la plus élevée et la pluie la plus faible ? Donner les deux valeurs et leurs unités.",
"Calculer l'écart entre la température la plus élevée et la plus basse, puis entre la pluie la plus forte et la plus faible.",
"Un jardin demande 80 mm de pluie au total en juillet et août. Les relevés de ces deux mois atteignent-ils ce seuil ? De combien le total est-il inférieur ou supérieur au seuil ?"
],[
("Croiser les mois et les unités","Chercher le maximum sur la courbe et le minimum sur les barres.",[("Deux lectures","Le point le plus haut est en juillet : 24 °C. La barre la plus basse est aussi celle de juillet : 20 mm.")],"Juillet réunit 24 °C et 20 mm de pluie."),
("Comparer des mesures de même nature","Soustraire le minimum du maximum, sans mélanger les unités.",[("Température",r"Maximum 24 °C, minimum 16 °C : $24-16=8$ degrés d'écart."),("Pluie",r"Maximum 50 mm, minimum 20 mm : $50-20=30$ mm d'écart.\n\n[IMAGE_3]\n\n[IMAGE_4]".replace(r'\n','\n'))],"Écart de température : 8 °C ; écart de pluie : 30 mm."),
("Utiliser aussi une donnée du texte","Additionner les pluies des deux mois puis comparer au seuil de 80 mm.",[("Réunir",r"Juillet : 20 mm ; août : 40 mm. $20+40=60$ mm."),("Comparer au besoin",r"$80-60=20$ mm. Le total reste inférieur au seuil.")],"Non : 60 mm au total, soit 20 mm de moins que le seuil de 80 mm.")
],["Juillet : 24 °C et 20 mm.","8 °C et 30 mm d'écart.","60 mm : seuil non atteint, manque de 20 mm."],"La courbe mesure une température ; les barres mesurent une hauteur de pluie. On ne peut pas additionner ces deux grandeurs.",'hard')
ex(4241,'Problème','Déjouer un axe qui ne part pas de zéro',r'''
Deux stands ont vendu des objets : A en a vendu 60 et B, 70. Le dessin ci-dessous est **à examiner de façon critique** : son axe vertical commence à 50.

[IMAGE_1]

Samir affirme : « B a vendu deux fois plus d'objets que A, puisque sa barre dessinée est deux fois plus haute. »
''',[
"Lire les valeurs réelles de A et B. Quel est l'écart des ventes ?",
"Expliquer pourquoi les hauteurs dessinées sont dans un rapport de deux, mais les ventes ne doublent pas.",
"Reconstruire un diagramme honnête avec une origine à zéro et une graduation de 10 en 10. Quelle serait la vente de B si elle était réellement le double de A ?"
],[
("Lire les graduations","Les valeurs se lisent sur l'axe ; la hauteur visible n'est pas l'effectif complet.",[("Deux nombres",r"A : 60 ; B : 70. L'écart vaut $70-60=10$ objets.")],"A : 60 objets ; B : 70 objets ; écart : 10 objets."),
("Comprendre le tronquage","Chercher ce que mesure la partie dessinée au-dessus de 50.",[("Parties visibles",r"A dépasse 50 de $60-50=10$. B dépasse 50 de $70-50=20$. $20=2\times10$ : les parties visibles doublent. Mais $2\times60=120$, et non 70.")],"L'affirmation est fausse : l'origine à 50 exagère visuellement la différence."),
("Repartir de zéro","Conserver des graduations régulières et des barres de même largeur.",[("Reconstruire","Titre : « Objets vendus par stand ». Axe horizontal : stand. Axe vertical : nombre d'objets. Tracer 6 intervalles pour A et 7 pour B, avec un pas de 10.\n\n[IMAGE_2]"),("Vrai double",r"Le double de A serait $60\times2=120$ objets.")],"Barres depuis zéro à 60 et 70. Un vrai double de A serait 120 objets.")
],["60 et 70 ; écart 10.","Seules les parties au-dessus de 50 doublent ; pas les ventes.","Origine zéro, pas 10, hauteurs 60 et 70 ; vrai double 120."],"Toujours lire l'origine et les nombres des graduations avant de comparer les hauteurs.",'hard')
ex(4240,'Synthèse','Organiser les livres encore disponibles',r'''
Une bibliothèque fictive possède des livres de trois catégories. Aucun livre ne change de catégorie. Les emprunts sont prélevés dans les stocks indiqués.

| Catégorie | Au départ | Empruntés |
|---|---|---|
| BD | 12 | 8 |
| Romans | 18 | 10 |
| Documents | 10 | 6 |

[IMAGE_1]
''',[
"Produire un tableau des livres encore disponibles par catégorie, avec une ligne Total.",
"Représenter les livres disponibles par des barres graduées de 2 en 2. Donner un titre et nommer les axes.",
"Un groupe demande 6 romans et 5 BD. Le stock restant permet-il de satisfaire la demande ? Justifier, même si le nombre total de livres semble suffisant."
],[
("Retirer les emprunts par catégorie","Soustraire les emprunts du stock initial avant de réunir les restes.",[("Trois restes",r"BD : $12-8=4$. Romans : $18-10=8$. Documents : $10-6=4$."),("Tableau et total",r"$4+8+4=16$.\n\n| Catégorie | Disponibles |\n|---|---|\n| BD | 4 |\n| Romans | 8 |\n| Documents | 4 |\n| Total | 16 |".replace(r'\n','\n'))],"4 BD, 8 romans, 4 documents ; 16 livres disponibles."),
("Représenter les bons effectifs","Utiliser les restes, et non les stocks du départ.",[("Construire","Titre : « Livres disponibles ». Axe horizontal : catégorie ; axe vertical : nombre de livres. Les barres montent à 4, 8 et 4, soit 2, 4 et 2 intervalles de 2.\n\n[IMAGE_2]")],"Trois barres : BD 4, romans 8, documents 4."),
("Vérifier chaque catégorie","Un total suffisant ne garantit pas la quantité demandée de chaque type.",[("Romans et BD",r"Romans : 8 disponibles pour 6 demandés, il en resterait $8-6=2$. BD : 4 disponibles pour 5 demandées, il en manque $5-4=1$."),("Pourquoi le total ne suffit pas",r"Le groupe demande $6+5=11$ livres et il en reste 16, mais un document ne remplace pas la BD manquante.")],"Non : il manque 1 BD, malgré un total de 16 livres pour 11 demandés.")
],["4 BD, 8 romans et 4 documents ; total 16.","Barres à 4, 8 et 4, depuis zéro, pas 2.","Non : 1 BD manque, même si le total suffit."],"Une réponse sur le total doit aussi respecter les catégories demandées.",'hard')
save('exercices.txt','\n===\n\n'.join(EX))
meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'))
kept={4226,4222,4223,4230,4231,4232,4236,4238,4241,4240}
save('exercices_retires.txt','\n'.join(f"{e['id']} — Variante de parcours remplacée par une progression de dix tâches distinctes couvrant collecte, lecture, construction et problèmes." for e in meta['exercices'] if e['id'] not in kept))
print('309 : cours, fiche et dix exercices / trente questions rédigés ; onze retraits documentés.')
