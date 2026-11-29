from pathlib import Path
D=Path(__file__).resolve().parent
def doc(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf8')
doc('cours_332.txt',r'''
Titre: Organiser et lire des données

<!-- optitab:1 -->
::: objectifs
- Recueillir des données et contrôler leur comptage.
- Lire et produire un tableau, des barres ou des points dans un repère.
- Interpréter une courbe et utiliser la légende de deux courbes.
- Choisir les données utiles pour résoudre un problème.
:::

## I. De la question au tableau

Dans un petit groupe, on demande : « Quel atelier préfères-tu : dessin, théâtre ou musique ? » Chaque personne donne une seule réponse. Sur huit réponses, on compte trois choix du dessin, une du théâtre et quatre de la musique.

::: definition Données et effectif
Une **donnée** est une information recueillie. L'**effectif** est le nombre de réponses d'une catégorie. Ici, l'effectif de la musique est quatre. Une enquête précise sa question, les personnes interrogées et les réponses autorisées.
:::

| Atelier | Personnes |
|---|---|
| Dessin | 3 |
| Théâtre | 1 |
| Musique | 4 |

::: methode Recueillir et vérifier
Écrire chaque réponse, la compter une seule fois, puis regrouper par catégorie. Si chacun répond une fois, la somme des effectifs retrouve le nombre de personnes : $3+1+4=8$. Pour une mesure, noter aussi la date et l'unité. Les exemples chiffrés de ce chapitre sont fictifs ; une activité propose de réaliser sa propre enquête.
:::

[IMAGE_1]

## II. Croiser une ligne et une colonne

| Groupe | Dessin | Théâtre |
|---|---|---|
| A | 12 | 6 |
| B | 9 | 8 |

::: methode Lire un tableau à double entrée
Lire les en-têtes. La case à l'intersection de la ligne B et de la colonne Dessin indique 9 personnes. Pour le total d'une catégorie, réunir les cases de sa colonne : $12+9=21$ pour le dessin. Pour le total du groupe A, réunir les cases de sa ligne : $12+6=18$. Ne pas confondre une case avec un total.
:::

## III. Construire et lire des barres

::: definition La hauteur représente le nombre
Un diagramme en barres associe une barre à chaque catégorie. Sa hauteur représente la valeur, à lire sur l'axe gradué. Le titre dit ce qu'on étudie et l'axe vertical indique la grandeur et son unité. Les barres ont la même largeur ; les graduations sont régulièrement espacées.
:::

Un atelier a reçu 5 personnes le lundi, 15 le mardi et 10 le mercredi. L'axe ci-dessous avance de cinq en cinq : trois intervalles représentent quinze personnes.

[IMAGE_2]

::: methode Produire un diagramme
Choisir une échelle adaptée à la plus grande valeur. Écrire les catégories sous les barres, partir de zéro et tracer chaque hauteur à sa valeur. Contrôler les barres avec le tableau. Un intervalle ne vaut pas toujours une unité.
:::

## IV. Placer des points et lire une évolution

Une plante mesure 3 cm à la semaine 1, 5 cm à la semaine 2, 9 cm à la semaine 3 et 11 cm à la semaine 4.

::: methode Un point associe deux informations
Lire la semaine sur l'axe horizontal et la hauteur sur l'axe vertical. Placer le point à leur croisement. Les points peuvent rester isolés ou être reliés pour montrer une évolution au fil du temps. Ici, la plante grandit de $11-3=8$ cm entre les semaines 1 et 4.
:::

[IMAGE_3]

::: attention Ce qui n'a pas été mesuré
Relier les points ne donne pas une mesure exacte pour les jours intermédiaires. Le dernier point ne permet pas non plus de connaître la hauteur de la semaine suivante. Les fruits ou les menus sont des catégories ; les relier par une courbe n'aurait pas le sens d'une évolution dans le temps.
:::

## V. Lire deux courbes avec leur légende

Deux groupes comptent leurs jeunes pousses au début de trois semaines. La légende distingue le groupe A, avec des ronds bleus, et le groupe B, avec des carrés orange.

[IMAGE_4]

::: methode Comparer au même moment
Choisir la semaine, puis suivre les deux courbes en s'aidant de la légende. À la semaine 2, A compte 8 pousses et B en compte 6 : A en a $8-6=2$ de plus. À la semaine 3, les deux groupes en comptent 10 ; des courbes différentes peuvent se rejoindre.
:::

::: retenir Répondre à partir des données
Repérer la question, prélever les bonnes valeurs, choisir le calcul puis répondre avec l'unité. Un total réunit des groupes ; un écart compare deux valeurs. Certaines questions demandent une donnée du texte et une donnée du graphique. Vérifier la période et la population : le choix le plus fréquent n'est pas forcément celui de plus de la moitié des personnes.
:::
''')
doc('fiche_270.txt',r'''
Titre: Organiser et lire des données

<!-- optitab:1 -->
::: methode Organiser
Poser une question précise ; noter chaque réponse une fois ; compter par catégorie. Écrire un tableau et vérifier le total. Pour des mesures, préciser date et unité.
:::

::: methode Lire ou construire
- Tableau : lire les en-têtes et croiser ligne et colonne.
- Barres : une catégorie par barre ; lire la valeur d'un intervalle vertical.
- Points ou courbe : associer les deux informations à leur croisement.
- Deux courbes : identifier chacune avec la légende, puis comparer au même moment.
:::

[IMAGE_1]

::: attention
Ne pas confondre une case et un total. Ne pas inventer une mesure entre deux points ou après le dernier. Le plus grand effectif n'est pas forcément plus de la moitié du total.
:::

::: retenir
Total : additionner les groupes utiles. Écart : soustraire les deux valeurs. Citer les données utilisées et répondre avec leur unité.
:::
''')
EX=[]
def ex(oid,title,diff,statement,questions,answers,warning):
 steps=[]
 for j,(head,method,body,result) in enumerate(questions,1):steps.append(f'## Question {j} : {head}\n\n::: methode\n{method}\n:::\n\n::: etape Raisonnement\n{body}\n:::\n\n::: resultat\n{result}\n:::')
 EX.append(f'=== {title}\nId: {oid}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{statement.strip()}\n\nÉtapes:\n<!-- optitab:1 -->\n'+ '\n\n'.join(steps)+f'\n\n::: attention Erreur fréquente\n{warning}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {t}' for j,t in enumerate(answers,1)))
ex(4576,'Découverte - Transformer des réponses en données','easy',r'''
À la question « Quel est ton moyen principal pour venir à l'école ? », dix élèves donnent chacun une réponse : pied, vélo, pied, bus, vélo, pied, bus, pied, vélo, pied.

[IMAGE_1]

1. Construire le tableau des effectifs et vérifier son total.
2. Compléter le diagramme en barres sur les axes donnés. Quel moyen est le plus utilisé ?
3. À ton tour, poser cette question à au moins cinq personnes de ta classe ou de ton entourage. Noter une réponse par personne, ajouter une catégorie si nécessaire, construire le tableau puis vérifier le total.
''',[
('Compter chaque réponse une fois','Faire une marque dans la bonne catégorie au fur et à mesure.',r'On trouve cinq réponses « pied », trois « vélo » et deux « bus ». Le tableau est :'+ '\n\n| Moyen | Effectif |\n|---|---|\n| À pied | 5 |\n| Vélo | 3 |\n| Bus | 2 |\n\n'+r'$5+3+2=10$ : toutes les réponses sont comptées.','À pied : 5 ; vélo : 3 ; bus : 2 ; total 10.'),
('Présenter les effectifs','Chaque hauteur reprend exactement une case du tableau.',r'Un intervalle vaut un élève. Tracer les barres à 5, 3 et 2. La plus haute est celle de la marche : c’est le moyen le plus utilisé dans ces dix réponses.'+'\n\n[IMAGE_2]','Barres 5, 3 et 2 ; à pied en premier.'),
('Mener sa propre enquête','La question et les règles sont fixées avant de recueillir les réponses.','Écrire la question et la date, puis une ligne par personne. Compter chaque réponse dans une seule catégorie. Si une personne répond « voiture », créer cette catégorie. La somme des effectifs doit être égale au nombre de personnes interrogées. Les résultats dépendent des réponses réellement recueillies ; ils ne sont pas obligatoirement 5, 3 et 2.','Tableau personnel, total égal au nombre de réponses recueillies.')],['5, 3 et 2 ; total 10.','Barres de hauteurs 5, 3 et 2 ; à pied.','Réponse personnelle : comptage et total à contrôler.'],'Ne pas compter deux moyens pour une personne si la question demande son moyen principal.')
ex(4573,'Découverte - Croiser les entrées d’un tableau','easy',r'''
Chaque élève choisit un seul menu. Voici des données fictives.

| Classe | Menu A | Menu B |
|---|---|---|
| CM1 | 17 | 8 |
| CM2 | 14 | 12 |

1. Combien de CM2 choisissent A ? Combien de personnes choisissent B dans les deux classes ?
2. Combien d'élèves ont répondu en tout ? Vérifier par les lignes puis par les colonnes.
3. Quel menu est le plus choisi et avec combien de choix d'avance ?
''',[
('Distinguer case et colonne','Croiser les en-têtes pour une case, additionner la colonne pour un total.',r'La case CM2–A contient 14. Pour B, réunir les deux classes : $8+12=20$ élèves.','CM2–A : 14 ; menu B : 20.'),
('Contrôler le total de deux façons','Chaque élève doit apparaître une fois dans chaque comptage.',r'Par lignes : $17+8=25$ en CM1 et $14+12=26$ en CM2, donc $25+26=51$. Par colonnes : $17+14=31$ pour A et $8+12=20$ pour B ; $31+20=51$.','51 réponses, retrouvées de deux façons.'),
('Comparer les menus','Utiliser les totaux de colonnes, pas une seule classe.',r'A reçoit 31 choix et B 20. L’avance vaut $31-20=11$ choix.','Menu A, avec 11 choix de plus.')],['14 et 20 élèves.','51 élèves.','Menu A ; 11 choix d’avance.'],'Ne pas additionner les totaux aux cases qui ont déjà servi à les calculer : cela compterait deux fois les élèves.')
ex(4574,'Découverte - Lire une échelle de deux en deux','easy',r'''
Ce diagramme donne les nombres fictifs de prêts d'une bibliothèque. Un même livre peut être prêté plusieurs fois pendant la période.

[IMAGE_1]

1. Que représentent les axes ? Combien vaut un intervalle vertical ? Lire mardi et jeudi.
2. Calculer le total des prêts sur les quatre jours et l'écart entre jeudi et lundi.
3. Le total permet-il de connaître le nombre de livres différents empruntés ? Justifier.
''',[
('Lire des hauteurs et leurs unités','Lire l’échelle avant de compter les intervalles.','L’axe horizontal indique les jours ; le vertical compte les prêts. Un intervalle vaut deux prêts. Mardi atteint 10 et jeudi atteint 12, soit cinq et six intervalles.','Mardi : 10 prêts ; jeudi : 12 prêts ; intervalle de 2.'),
('Réunir puis comparer', 'Une addition calcule un total ; une soustraction calcule un écart.',r'On lit lundi 6, mardi 10, mercredi 4 et jeudi 12. Total : $6+10+4+12=32$ prêts. Écart jeudi–lundi : $12-6=6$ prêts.'+'\n\n[IMAGE_2]','32 prêts ; écart de 6 prêts.'),
('Respecter ce qui a été compté','Un prêt et un livre différent ne sont pas la même donnée.','Non. Un même livre peut avoir plusieurs prêts. Sans savoir quels livres ont été prêtés, on ne connaît pas le nombre de livres différents.','Nombre de livres différents inconnu.')],['Jours et prêts ; intervalle de 2 ; mardi 10, jeudi 12.','32 prêts ; écart 6.','Non, il manque l’identité des livres.'],'Cinq intervalles de deux prêts donnent dix prêts, pas cinq.')
ex(4572,'Entraînement - Construire des barres à partir d’un tableau','medium',r'''
Chaque élève d'une enquête fictive choisit un seul fruit.

| Fruit | Effectif |
|---|---|
| Pomme | 7 |
| Fraise | 9 |
| Cerise | 5 |
| Banane | 4 |

[IMAGE_1]

1. Vérifier le total de réponses, puis compléter les barres sur les axes donnés, gradués de un en un.
2. Quel fruit est le plus choisi ? Combien de choix de plus a-t-il que la pomme ?
3. Le fruit le plus choisi représente-t-il plus de la moitié des réponses ? Justifier sans faire de division décimale.
''',[
('Associer chaque catégorie à sa hauteur','Les barres partent de zéro et ont la même largeur.',r'$7+9+5+4=25$ réponses. Tracer les quatre hauteurs 7, 9, 5 et 4 en respectant l’ordre des fruits.'+'\n\n[IMAGE_2]','25 réponses ; barres 7, 9, 5 et 4.'),
('Comparer deux effectifs','Le maximum répond au premier choix ; la différence donne l’avance.',r'La fraise a 9 choix, le plus grand effectif. $9-7=2$ : deux choix de plus que la pomme.','Fraise ; avance de 2 choix.'),
('Comparer au total','Le double de l’effectif dépasserait le total si l’effectif dépassait la moitié.',r'$9\times2=18$, et 18 est inférieur à 25. Neuf choix ne représentent donc pas plus de la moitié, même si la fraise arrive en tête.','Non, moins de la moitié.')],['25 ; hauteurs 7, 9, 5, 4.','Fraise ; 2 de plus.','Non : le double de 9 reste inférieur à 25.'],'La catégorie la plus fréquente peut rassembler moins de la moitié des réponses.')
ex(4575,'Entraînement - Placer des mesures par des points','medium',r'''
Voici des mesures fictives de la masse d'un chiot.

| Âge en semaines | Masse en kg |
|---|---|
| 2 | 2 |
| 4 | 3 |
| 6 | 5 |
| 8 | 6 |

[IMAGE_1]

1. Placer les quatre points dans le repère donné, sans les relier.
2. De combien la masse a-t-elle augmenté entre les semaines 2 et 8 ?
3. Peut-on donner sa masse exacte à la semaine 5 ? Expliquer.
''',[
('Associer âge et masse','Partir de la semaine, puis monter à la masse correspondante.','Sur l’horizontale on lit les semaines ; sur la verticale les kilogrammes. Placer le point de 2 semaines à 2 kg, celui de 4 à 3 kg, celui de 6 à 5 kg et celui de 8 à 6 kg. On conserve les quatre points isolés.'+'\n\n[IMAGE_2]','Quatre points correctement placés, sans ligne entre eux.'),
('Calculer une augmentation','Soustraire la masse du début à celle de la fin.',r'$6-2=4$ kg. C’est l’augmentation sur cette période, pas la masse finale qui vaut 6 kg.','Augmentation de 4 kg.'),
('Repérer une donnée absente','Une semaine non mesurée ne fournit pas de masse exacte.','Non. Aucune mesure n’est indiquée pour cinq semaines. Même un trait entre les points n’ajouterait pas une pesée réellement effectuée.','Masse exacte à cinq semaines inconnue.')],['Points : 2 semaines/2 kg ; 4/3 ; 6/5 ; 8/6.','4 kg.','Non, pas de mesure à cette semaine.'],'Ne pas inverser les axes : l’âge se lit horizontalement et la masse verticalement.')
ex(4579,'Entraînement - Corriger une barre incohérente','medium',r'''
Le tableau des tickets vendus fait foi. Une copie du diagramme comporte une erreur.

| Jour | Tickets |
|---|---|
| Lundi | 8 |
| Mardi | 12 |
| Mercredi | 6 |

[IMAGE_1]

1. Comparer chaque barre au tableau : laquelle est fausse, quelle valeur montre-t-elle et quelle valeur devrait-elle montrer ?
2. Corriger la barre et calculer le total exact.
3. De combien le total calculé avec le diagramme erroné serait-il faux ? Expliquer le sens de l'erreur.
''',[
('Comparer des représentations','Le tableau donne les valeurs de référence.','Lundi atteint bien 8 et mercredi 6. La copie place mardi à 10 alors que le tableau annonce 12 : il manque deux tickets dans cette barre.','Mardi est à 10 au lieu de 12.'),
('Rétablir la valeur','Conserver les autres barres et monter mardi jusqu’à 12.',r'Le diagramme corrigé est complété en vert. Le total vaut $8+12+6=26$ tickets.'+'\n\n[IMAGE_2]','Total exact : 26 tickets.'),
('Contrôler l’effet de l’erreur','Seule une barre change ; l’écart se retrouve dans le total.',r'La copie donnerait $8+10+6=24$ tickets. $26-24=2$ : son total est trop petit de deux tickets.','Sous-estimation de 2 tickets.')],['Mardi : 10 au lieu de 12.','26 tickets.','Le faux total 24 est trop petit de 2.'],'Ne pas changer le tableau pour l’adapter à une copie incorrecte.')
ex(4580,'Problème - Lire la croissance d’une plante','hard',r'''
Les hauteurs fictives d'une plante ont été relevées une fois par semaine. La ligne relie seulement ces mesures.

[IMAGE_1]

1. Construire le tableau des hauteurs aux semaines 1 à 5 en lisant la courbe. Quelle est la première semaine mesurée où la plante dépasse 10 cm ?
2. Entre quelles semaines successives l'augmentation est-elle la plus grande ? Détailler les écarts.
3. Peut-on affirmer le jour précis où la plante a dépassé 10 cm, ou sa hauteur exacte à la semaine 6 ?
''',[
('Prélever les mesures','Pour chaque semaine, lire la hauteur du point.',r'Les hauteurs sont 4, 6, 8, 10 et 14 cm. La semaine 4 atteint exactement 10 cm ; elle ne dépasse pas 10. La première mesure au-dessus de 10 est celle de la semaine 5, à 14 cm.'+'\n\n| Semaine | Hauteur en cm |\n|---|---|\n| 1 | 4 |\n| 2 | 6 |\n| 3 | 8 |\n| 4 | 10 |\n| 5 | 14 |','Semaines 1 à 5 : 4, 6, 8, 10, 14 cm ; dépassement observé à la semaine 5.'),
('Comparer les augmentations','Soustraire les hauteurs successives, sur des intervalles de même durée.',r'$6-4=2$, $8-6=2$, $10-8=2$, puis $14-10=4$ cm. La plus grande augmentation mesurée est 4 cm entre les semaines 4 et 5.'+'\n\n[IMAGE_2]','Plus grande augmentation entre les semaines 4 et 5 : 4 cm.'),
('Limiter la conclusion aux mesures','La courbe n’ajoute ni date précise ni mesure future.','On sait seulement que la mesure dépasse 10 cm à la semaine 5. Il manque des relevés quotidiens pour connaître le jour précis. La semaine 6 n’a pas été mesurée ; la dernière augmentation ne garantit pas la suivante.','Ni le jour exact ni la hauteur de la semaine 6 ne sont connus.')],['4, 6, 8, 10, 14 cm ; première mesure au-dessus de 10 à la semaine 5.','Semaines 4–5 : 4 cm.','Non pour les deux informations.'],'« Dépasser 10 » signifie être strictement au-dessus de 10, pas être égal à 10.')
ex(4584,'Problème - Comparer deux courbes avec une légende','hard',r'''
Deux villes imaginaires, Rive et Mont, ont les températures fictives représentées ci-dessous pour quatre saisons. Les ronds bleus désignent Rive ; les carrés orange désignent Mont.

[IMAGE_1]

1. Quelle ville est la plus chaude en été ? En hiver ? Lire les quatre températures utiles.
2. À quelles saisons Mont est-elle plus chaude que Rive ? Les courbes sont-elles à la même hauteur à une saison mesurée ?
3. Pour chaque ville, calculer l'écart entre la plus grande et la plus petite température présentées. Laquelle a l'écart le plus petit ?
''',[
('Utiliser la légende','Comparer deux points de la même saison, en suivant leurs symboles.','En été, Mont atteint 24 °C et Rive 18 °C : Mont est plus chaude. En hiver, Rive atteint 8 °C et Mont 4 °C : Rive est plus chaude.','Été : Mont 24 contre 18 °C ; hiver : Rive 8 contre 4 °C.'),
('Comparer chaque saison','Regarder quelle courbe est au-dessus pour chaque catégorie.','Au printemps, Mont est à 14 °C contre 12 °C ; en été, 24 contre 18. En automne les deux sont à 12 °C. En hiver Mont est en dessous. Mont est donc plus chaude au printemps et en été seulement.','Printemps et été ; égalité en automne à 12 °C.'),
('Comparer les écarts sur la période','Soustraire le minimum au maximum pour chaque ville.',r'Rive : $18-8=10$ degrés. Mont : $24-4=20$ degrés. L’écart de Rive est le plus petit sur les saisons présentées ; cela ne signifie pas qu’elle est toujours la plus chaude.'+'\n\n[IMAGE_2]','Rive : 10 degrés ; Mont : 20 degrés ; écart plus petit à Rive.')],['Été : Mont ; hiver : Rive.','Printemps et été ; égalité en automne.','10 et 20 degrés ; écart plus petit à Rive.'],'La couleur seule ne suffit pas : retrouver le nom de la ville dans la légende et comparer à la même saison.')
ex(4583,'Problème - Croiser un texte et un graphique','hard',r'''
Une école prépare une sortie. Les effectifs fictifs des classes figurent sur le diagramme. Le texte précise que 11 élèves du CM1C ont déjà payé. Chaque billet coûte 4 euros.

[IMAGE_1]

1. Combien d'élèves de CM1C n'ont pas encore payé ? Indiquer la donnée du texte et celle du graphique.
2. Combien d'élèves participent dans les trois classes ? Quel montant total faut-il pour tous les billets ?
3. Un car a 60 places disponibles pour les élèves. Suffit-il ? Combien de places manquent ou restent libres ?
''',[
('Associer les deux sources','Le graphique donne le total de la classe ; le texte donne les paiements déjà faits.',r'La barre CM1C indique 22 élèves. Le texte en annonce 11 ayant payé. Il en reste $22-11=11$ qui n’ont pas encore payé.','11 élèves de CM1C n’ont pas encore payé.'),
('Calculer en deux étapes','Réunir les classes, puis appliquer le prix de chaque billet.',r'CM1A compte 18 élèves, CM1B 20 et CM1C 22 : $18+20+22=60$ élèves. Les billets coûtent $60\times4=240$ euros.'+'\n\n[IMAGE_2]','60 élèves ; 240 euros de billets.'),
('Comparer à la capacité annoncée','Le texte précise que les 60 places sont disponibles pour les élèves.',r'$60-60=0$ : le car suffit exactement pour les élèves, sans place libre parmi ces places. Il n’est pas demandé de compter des adultes dont les places ne sont pas indiquées.','Oui, exactement ; aucune de ces 60 places ne reste libre.')],['11 élèves.','60 élèves ; 240 euros.','Oui ; 0 place libre parmi les places pour élèves.'],'Ne pas répondre à partir du graphique seul quand une information utile se trouve dans le texte.')
ex(4586,'Synthèse - Choisir les données utiles pour une collecte','hard',r'''
Une école collecte des livres. Le diagramme donne les nombres fictifs reçus pendant quatre jours. Parmi tous les livres collectés, 7 sont abîmés et ne seront pas envoyés. Les livres en bon état seront rangés par cartons de 10.

[IMAGE_1]

1. Relever dans un tableau les quatre nombres du diagramme. Quels jours ont reçu au moins 20 livres ?
2. Combien de livres en bon état pourront être envoyés ? Présenter les deux étapes.
3. Combien de cartons complets de 10 peut-on remplir ? Combien de livres resteront à ranger ? Vérifier avec une multiplication et une addition.
''',[
('Lire toutes les catégories','Une graduation représente cinq livres ; « au moins » inclut l’égalité.','Les données lues sont lundi 15, mardi 25, mercredi 10 et jeudi 20.'+'\n\n| Jour | Livres |\n|---|---|\n| Lundi | 15 |\n| Mardi | 25 |\n| Mercredi | 10 |\n| Jeudi | 20 |\n\n'+'Mardi dépasse 20 et jeudi atteint 20. Les deux jours conviennent.','Mardi et jeudi ; tableau 15, 25, 10, 20.'),
('Retirer les livres qui ne seront pas envoyés','Calculer le total, puis enlever une seule fois les sept livres abîmés.',r'$15+25+10+20=70$ livres collectés. Les livres en bon état sont $70-7=63$.'+'\n\n[IMAGE_2]','63 livres en bon état à envoyer.'),
('Former des groupes complets','Chercher le nombre de dizaines dans 63 et garder le reste.',r'$63=6\times10+3$. On remplit six cartons complets et il reste trois livres. Comme $3<10$, on ne peut pas remplir un septième carton.','6 cartons complets ; reste 3 livres.')],['15, 25, 10, 20 ; mardi et jeudi.','63 livres.','6 cartons complets et 3 livres restants.'],'Les sept livres abîmés concernent toute la collecte : ne pas les soustraire à chaque journée.')
doc('exercices.txt','\n\n===\n\n'.join(EX)+'\n\n===')
doc('exercices_retires.txt','''4577 — Variante numérique d’enquête ; lecture et majorité reprises dans 4572.
4578 — Variante de menus ; double entrée et totaux regroupés dans 4573.
4581 — Variante de collecte associant artificiellement transport et pluie ; enquête 4576 et synthèse 4586 plus cohérentes.
4582 — Troisième variante de fruits ; capacités couvertes par 4572.
4585 — Troisième courbe de plante ; lecture et limites regroupées dans 4580 et placement de points 4575.
''')
s=(D.parent/'330_la-proportionnalite/330_capturer.mjs').read_text(encoding='utf8').replace("['4557', '4570']","['4576', '4586']")
(D/'331_capturer.mjs').write_text(s,encoding='utf8')
