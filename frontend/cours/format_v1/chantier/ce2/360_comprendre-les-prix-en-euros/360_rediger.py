"""Rédaction initiale unique ; ne jamais rejouer après finition manuelle."""
from pathlib import Path
D=Path(__file__).resolve().parent
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_361.txt',r'''Titre: Comprendre les prix en euros

<!-- optitab:1 -->
::: objectifs
- Lire et écrire un prix en euros et en centimes.
- Passer des euros aux centimes, et inversement.
- Comparer des prix et constituer une somme avec la monnaie de jeu.
- Rendre la monnaie en complétant le prix.
:::

## I. Un euro, cent centimes

À la boutique de la classe, les prix s’écrivent avec le symbole €. Une pièce de 1 € vaut cent centimes.

::: propriete
$$1\text{ €}=100\text{ c}.$$
La lettre c désigne ici les centimes d’euro.
:::

[IMAGE_1]

Dix pièces de 10 c valent 100 c, donc 1 €. Le nombre de pièces ne suffit pas à connaître la somme : il faut lire leur valeur.

## II. Lire la virgule et les zéros

Un prix de 2,05 € se lit « deux euros et cinq centimes ». Le chiffre juste avant la virgule indique les euros à l’unité. Après la virgule, on écrit ici deux chiffres pour les centimes.

[IMAGE_2]

::: attention Deux prix différents
2,05 € et 2,50 € ne représentent pas la même somme. Dans 2,05 €, le zéro garde la place des dizaines de centimes. Dans 2,50 €, il y a cinquante centimes.
:::

::: exemple Écrire un prix dicté
Trois euros et huit centimes s’écrivent 3,08 €. Douze euros et cinquante centimes s’écrivent 12,50 €.
:::

## III. Passer d’une écriture à l’autre

Pour exprimer 3,08 € en centimes, on échange les trois euros contre trois centaines de centimes, puis on ajoute les huit centimes.

[IMAGE_3]

::: methode Regrouper ou échanger
$$3\times100=300.$$
$$300+8=308.$$
3,08 € représentent 308 c. Inversement, 308 c donnent trois euros et huit centimes, soit 3,08 €.
:::

Un prix de 10 € peut aussi s’écrire 10,00 €. Il n’y a alors aucun centime en plus des dix euros.

## IV. Comparer les prix et former une somme

Pour comparer deux prix, on peut les exprimer tous les deux en centimes. On peut aussi comparer d’abord les euros puis, si les euros sont égaux, les centimes.

::: exemple Deux étiquettes
6,05 € représentent 605 c ; 6,50 € représentent 650 c.
$$605<650.$$
6,05 € est donc le prix le moins cher.
:::

Pour constituer une somme, on choisit des pièces et des billets, puis on vérifie leur total. Plusieurs compositions peuvent avoir la même valeur.

[IMAGE_4]

::: exemple Former 3,75 €
Une pièce de 2 €, une de 1 €, une de 50 c, une de 20 c et une de 5 c donnent :
$$200+100+50+20+5=375.$$
On a bien 375 c, soit 3,75 €.
:::

## V. Rendre la monnaie par compléments

Un achat coûte 3,68 €. On paie avec 5 €. On cherche ce qu’il faut ajouter au prix pour retrouver la somme donnée.

[IMAGE_5]

::: methode Avancer jusqu’à la somme donnée
De 3,68 € à 4 €, il manque 32 c. De 4 € à 5 €, il manque encore 1 €.
$$32+100=132.$$
La monnaie rendue est de 132 c, soit 1,32 €.
:::

::: retenir Vérifier un paiement
Le prix de l’achat et la monnaie rendue doivent ensemble redonner la somme versée. Ici, en centimes :
$$368+132=500.$$
On peut vérifier avec la monnaie de jeu.
:::

::: retenir Pour réussir
Lire les euros et les deux chiffres de centimes. Conserver les zéros utiles. Pour comparer ou calculer, utiliser la même unité. Compter la valeur des pièces. Pour rendre la monnaie, compléter jusqu’à la somme payée.
:::
''')
write('fiche_299.txt',r'''Titre: Comprendre les prix en euros

<!-- optitab:1 -->
::: propriete
$$1\text{ €}=100\text{ c}.$$
Un prix de 2,05 € signifie deux euros et cinq centimes. 2,50 € signifie deux euros et cinquante centimes.
:::

[IMAGE_1]

::: methode Changer d’écriture
3,08 € : trois centaines de centimes et huit centimes, soit 308 c. Dans l’autre sens, former des groupes de cent centimes puis garder le reste.
:::

::: methode Comparer et former une somme
Comparer les euros, puis les centimes si les euros sont égaux ; ou exprimer les deux prix en centimes. Pour former une somme, additionner la valeur des pièces et des billets choisis.
:::

::: methode Rendre la monnaie
Compléter le prix jusqu’à la somme payée. Pour un achat de 3,68 € payé avec 5 €, ajouter 32 c pour arriver à 4 €, puis 1 € pour arriver à 5 €. On rend 1,32 €.
:::

::: attention
Ne pas confondre cinq et cinquante centimes. Plus de pièces ne signifie pas toujours plus d’argent. Vérifier que prix et monnaie rendue redonnent la somme payée.
:::
''')
EX=[]
def ex(i,title,statement,questions,steps,error,difficulty='medium',image_step=2):
 t=f'=== {title}\nId: {i}\nDifficulté: {difficulty}\n\nÉnoncé:\n<!-- optitab:1 -->\n{statement}\n\n[IMAGE_1]\n\n'
 t+='\n'.join(f'{j}. {q}' for j,q in enumerate(questions,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(heading,method,reason,result,short) in enumerate(steps,1):
  t+=f'\n## Question {j} : {heading}\n\n::: methode\n{method}\n:::\n\n::: etape Raisonnement\n{reason}'
  if j==image_step:t+='\n\n[IMAGE_2]'
  t+=f'\n:::\n\n::: resultat\n{result}\n:::\n'
 t+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
 t+='\n'.join(f'{j}. {s[4]}' for j,s in enumerate(steps,1))+'\n\n===\n'
 EX.append(t)

ex(4851,'Découverte - Écrire un prix dicté',
'Deux étiquettes sont à compléter : A, trois euros et huit centimes ; B, douze euros et cinquante centimes.',
['Écrire le prix A avec une virgule et le symbole €.', 'Écrire le prix B de la même manière.', 'Expliquer pourquoi écrire 3,80 € pour A serait une erreur.'],[
('Écrire huit centimes','Garder deux chiffres pour les centimes.','Les trois euros s’écrivent avant la virgule. Huit centimes s’écrivent 08 après la virgule.','Le prix A est 3,08 €.','3,08 €.'),
('Écrire cinquante centimes','Séparer les euros et les centimes.','On écrit 12 pour les euros, puis 50 pour les centimes.','Le prix B est 12,50 €.','12,50 €.'),
('Expliquer le rôle du zéro','Lire ce que signifient les chiffres après la virgule.','3,80 € signifie trois euros et quatre-vingts centimes. Il faut écrire 08 pour huit centimes.','3,08 € et 3,80 € sont deux prix différents.','3,80 € signifie trois euros et quatre-vingts centimes.')
], 'Le zéro de 08 ne se supprime pas : il garde la bonne place des centimes.','easy')

ex(4852,'Entraînement - Échanger les euros contre des centimes',
'Trois étiquettes portent les prix A : 4,25 € ; B : 7,03 € ; C : 10 €.',
['Exprimer le prix A en centimes en expliquant l’échange.', 'Exprimer le prix B en centimes.', 'Exprimer le prix C en centimes et écrire ce prix avec deux chiffres après la virgule.'],[
('Échanger quatre euros','Compter cent centimes pour chaque euro.',r'$4\times100=400$. On ajoute les 25 centimes : $400+25=425$.','4,25 € représentent 425 c.','425 c.'),
('Garder les trois centimes','Échanger les euros puis ajouter le reste.',r'$7\times100=700$, puis $700+3=703$. Le prix ne contient pas trente centimes.','7,03 € représentent 703 c.','703 c.'),
('Écrire les centimes absents','Un prix entier peut s’écrire avec deux zéros.',r'$10\times100=1000$. Il n’y a aucun centime en plus des dix euros.','10 € représentent 1 000 c et s’écrivent aussi 10,00 €.','1 000 c ; 10,00 €.')
], 'On échange les euros contre des centaines de centimes ; on ne déplace pas les chiffres au hasard.',image_step=3)

ex(4853,'Entraînement - Regrouper des centimes en euros',
'Une somme A vaut 508 c et une somme B vaut 1 260 c. On dispose de monnaie de jeu.',
['Exprimer A en euros avec une virgule.', 'Exprimer B en euros avec une virgule.', 'Proposer des pièces et un billet qui représentent exactement B, puis vérifier leur total.'],[
('Former les euros de A','Regrouper les centimes par centaines.',r'$508=500+8$. Les 500 c donnent cinq euros et il reste huit centimes.','A vaut 5,08 €.','5,08 €.'),
('Former les euros de B','Former douze groupes de cent centimes.',r'$1260=1200+60$. On obtient douze euros et soixante centimes.','B vaut 12,60 €.','12,60 €.'),
('Représenter la somme','Choisir un billet puis compléter avec des pièces.',r'Par exemple : un billet de 10 €, une pièce de 2 €, une de 50 c et une de 10 c. En centimes : $1000+200+50+10=1260$.','Cette composition donne bien 12,60 €.','10 € ; 2 € ; 50 c ; 10 c.')
], 'Le reste de huit centimes s’écrit 08 ; il ne devient pas quatre-vingts centimes.',image_step=3)

ex(4854,'Entraînement - Comparer des prix et des porte-monnaie',
'On compare deux paires de prix. Puis on observe deux porte-monnaie : A contient quatre pièces de 10 c ; B contient une pièce de 50 c.',
['Comparer 6,05 € à 6,50 € en expliquant.', 'Comparer 4,80 € à 480 c.', 'Quel porte-monnaie contient le plus d’argent ? Justifier sans se fier au nombre de pièces.'],[
('Comparer les centimes','Les euros étant égaux, comparer les centimes.',r'Les deux prix ont six euros. Cinq centimes sont moins que cinquante centimes. On peut vérifier : $605<650$.','6,05 € est moins cher que 6,50 €.','6,05 € est inférieur à 6,50 €.'),
('Choisir la même unité','Exprimer les euros en centimes.',r'Quatre euros donnent 400 c. Avec 80 c en plus, $400+80=480$. Les valeurs sont égales.','4,80 € et 480 c représentent la même somme.','Les deux sommes sont égales.'),
('Compter la valeur des pièces','Additionner les valeurs dans chaque porte-monnaie.',r'A contient $4\times10=40$ c. B contient 50 c. Comme $40<50$, B contient plus d’argent avec une seule pièce.','Le porte-monnaie B contient le plus d’argent.','B : 50 c, contre 40 c pour A.')
], 'Compter les pièces ne suffit pas : leur valeur peut être différente.',image_step=3)

ex(4855,'Entraînement - Composer une somme avec la monnaie de jeu',
'On veut former exactement 3,75 €. Les huit modèles de pièces usuelles sont représentés ; on dispose de plusieurs pièces de chaque modèle.',
['Proposer une composition exacte avec cinq pièces.', 'Vérifier la valeur totale de ces cinq pièces en centimes.', 'Dans cette composition, remplacer la pièce de 20 c par deux pièces de 10 c. La valeur change-t-elle ? Combien de pièces utilise-t-on alors ?'],[
('Choisir les pièces','Prendre des euros, puis compléter les centimes.','On prend une pièce de 2 €, une de 1 €, une de 50 c, une de 20 c et une de 5 c. Cela fait cinq pièces.','Une composition est : 2 €, 1 €, 50 c, 20 c et 5 c.','2 € ; 1 € ; 50 c ; 20 c ; 5 c.'),
('Contrôler le total','Exprimer toutes les pièces en centimes.',r'$200+100+50+20+5=375$. Les 375 c représentent 3,75 €.','La composition est exacte.','375 c, soit 3,75 €.'),
('Échanger sans changer la somme','Deux pièces de dix centimes valent vingt centimes.',r'$10+10=20$. La somme reste 3,75 €. On retire une pièce et on en ajoute deux : $5-1+2=6$.','La valeur ne change pas ; on utilise six pièces.','Toujours 3,75 € ; six pièces.')
], 'Le nombre de pièces peut changer lors d’un échange alors que leur valeur totale reste la même.')

ex(4856,'Problème - Rendre la monnaie sur cinq euros',
'Un article coûte 4,65 €. On paie avec un billet de 5 €. La caisse contient les pièces usuelles.',
['Calculer la monnaie à rendre par complément.', 'Proposer les pièces à rendre.', 'Vérifier que le prix et la monnaie rendue redonnent le billet.'],[
('Compléter le prix','Chercher ce qui manque pour atteindre cinq euros.',r'4,65 € représentent 465 c et 5 € représentent 500 c. De 65 c à 100 c, il manque $100-65=35$ c. On passe ainsi de 4,65 € à 5 €.','Il faut rendre 35 c, soit 0,35 €.','35 c, soit 0,35 €.'),
('Choisir les pièces','Décomposer les trente-cinq centimes.',r'On peut rendre une pièce de 20 c, une de 10 c et une de 5 c : $20+10+5=35$.','Par exemple : 20 c, 10 c et 5 c.','20 c ; 10 c ; 5 c.'),
('Contrôler le paiement','Réunir le prix et le complément.',r'$465+35=500$. On retrouve les 500 c du billet de 5 €.','La monnaie rendue est correcte.','465 + 35 = 500 c.')
], 'La monnaie rendue complète le prix ; elle ne s’ajoute pas au montant à payer pour faire un nouvel achat.')

ex(4857,'Problème - Compléter un prix jusqu’à dix euros',
'Un livre coûte 7,85 €. On donne un billet de 10 €. On rend la monnaie en complétant d’abord jusqu’à l’euro suivant.',
['Quel montant faut-il ajouter pour atteindre 8 € ?', 'Quel montant faut-il encore ajouter de 8 € à 10 € ? En déduire toute la monnaie rendue.', 'Proposer des pièces et vérifier le paiement en centimes.'],[
('Atteindre l’euro suivant','Compléter quatre-vingt-cinq centimes jusqu’à cent.',r'$100-85=15$. En ajoutant 15 c à 7,85 €, on arrive à 8 €.','Le premier complément est de 15 c.','15 c.'),
('Atteindre les dix euros','Continuer à partir de huit euros.',r'De 8 € à 10 €, il manque deux euros. La monnaie réunit 15 c et 2 €, soit $15+200=215$ c.','Il faut rendre 2,15 €.','2 € de plus ; monnaie totale : 2,15 €.'),
('Choisir et vérifier','Former les deux euros et les quinze centimes.',r'Une pièce de 2 €, une de 10 c et une de 5 c conviennent : $200+10+5=215$. Puis $785+215=1000$ c, soit les 10 € versés.','Cette composition de trois pièces rend exactement 2,15 €.','2 € ; 10 c ; 5 c. Vérification : 785 + 215 = 1 000 c.')
], 'Ne pas oublier le second complément : les quinze centimes permettent seulement d’atteindre huit euros.')

ex(4858,'Entraînement - Ranger des étiquettes et respecter un budget',
'Quatre articles portent les étiquettes A : 8,09 € ; B : 8,90 € ; C : 8,50 € ; D : 8,05 €. On dispose de 8,10 € pour acheter un seul article.',
['Exprimer les quatre prix en centimes.', 'Ranger les étiquettes du prix le moins cher au prix le plus cher.', 'Quels articles peut-on acheter avec ce budget ? Justifier.'],[
('Utiliser les centimes','Échanger les huit euros puis ajouter les centimes.',r'A : $800+9=809$ c ; B : $800+90=890$ c ; C : $800+50=850$ c ; D : $800+5=805$ c.','Les prix sont 809 c, 890 c, 850 c et 805 c.','A : 809 c ; B : 890 c ; C : 850 c ; D : 805 c.'),
('Ranger les prix','Comparer les nombres dans la même unité.',r'$805<809<850<890$.','L’ordre est D, A, C, B.','D, A, C, B.'),
('Comparer chaque prix au budget','Un achat doit coûter au plus le montant disponible.',r'8,10 € représentent 810 c. On a $805<810$ et $809<810$, mais $850>810$ et $890>810$.','On peut acheter A ou D, un seul article à la fois.','A ou D.')
], 'Les cinq centimes de 8,05 € valent moins que les cinquante centimes de 8,50 €. On conserve les zéros utiles.')

ex(4859,'Synthèse - Corriger une lecture de prix',
'Lina lit 9,06 € comme « neuf euros et soixante centimes ». On veut vérifier ce qu’indiquent les deux chiffres après la virgule.',
['Lire correctement 9,06 € et exprimer ce prix en centimes.', 'Écrire le prix correspondant à la lecture de Lina.', 'Calculer l’écart entre les deux prix en centimes. Que faut-il retenir ?'],[
('Lire les centimes','Lire 06 comme six centimes.',r'Le prix est de neuf euros et six centimes. En centimes, $900+6=906$.','9,06 € représentent 906 c.','Neuf euros et six centimes ; 906 c.'),
('Écrire soixante centimes','Écrire 60 pour les centimes.',r'Neuf euros et soixante centimes s’écrivent 9,60 €. Cela représente $900+60=960$ c.','La lecture de Lina correspond à 9,60 €.','9,60 €.'),
('Mesurer l’erreur','Comparer dans la même unité.',r'Les deux prix diffèrent de $960-906=54$ c. Le zéro change la place des chiffres : six centimes et soixante centimes ne sont pas la même quantité.','L’écart est de 54 c. Il faut lire les deux chiffres de centimes ensemble.','54 c ; conserver et lire les zéros.')
], 'Un zéro entre la virgule et le 6 garde la place des dizaines de centimes.','hard')

write('exercices.txt','\n'.join(EX))
write('exercices_retires.txt','')
print('360 : cours, fiche, neuf exercices et 27 questions.')
