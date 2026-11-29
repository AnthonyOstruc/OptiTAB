"""Rédaction initiale unique. Les fichiers finaux relus font ensuite foi."""
from pathlib import Path
import re
D=Path(__file__).resolve().parent
def write(name,t):
 t=re.sub(r'(?<=\d) (?=\d{3}(?!\d))','\u00a0',t)
 t=re.sub(r'(?<=\d) (?=€|cm\b|g\b|kg\b|km\b)','\u00a0',t)
 (D/name).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_351.txt','''Titre: Distinguer « de plus » et « fois plus »

<!-- optitab:1 -->
::: objectifs
- Distinguer un supplément et une quantité répétée.
- Comprendre « fois autant », « fois plus » et « fois moins ».
- Chercher la grande ou la petite quantité selon l’histoire.
- Représenter et vérifier une comparaison.
:::

## I. Un supplément ou des groupes égaux ?

Lina a 6 cubes. Noé en a 3 de plus qu’elle. Sami en a 3 fois autant que Lina. Noé reçoit un supplément de 3 cubes ; Sami possède trois groupes de 6 cubes.

[IMAGE_1]

::: exemple Deux expressions, deux calculs
Noé : 6 + 3 = 9 cubes.

Sami : 3 × 6 = 18 cubes.
:::

[IMAGE_2]

::: retenir
« 3 de plus » indique un écart de 3. « 3 fois autant » indique trois groupes égaux à la quantité de référence. Dans les problèmes de ce chapitre, « 3 fois plus » signifie « 3 fois autant ».
:::

## II. Trouver la grande quantité

::: methode Répéter la référence
Repérer la quantité à laquelle on compare l’autre. Si la grande quantité vaut plusieurs fois cette référence, la représenter par des bandes égales puis multiplier.
:::

Un jeu coûte 9 €. Un coffret coûte 4 fois autant : 4 × 9 = 36 €. Avec seulement 4 € de plus, il coûterait 9 + 4 = 13 €. Ce ne sont pas les mêmes achats.

## III. Retrouver la petite quantité

Une boîte contient 60 cartes, soit 5 fois autant qu’une pochette. Combien contient la pochette ? Les 60 cartes représentent cinq parts égales à la petite collection.

[IMAGE_3]

::: methode Partager la grande quantité
60 ÷ 5 = 12, car 5 × 12 = 60. La pochette contient 12 cartes. On peut dire qu’elle contient cinq fois moins de cartes que la boîte.
:::

[IMAGE_4]

::: attention « Fois moins » n’est pas « de moins »
Chercher cinq fois moins revient à partager en cinq parts égales. Retirer seulement 5 cartes ne donne pas une de ces parts.
:::

## IV. Lire qui possède la grande quantité

Mila possède 28 billes, soit 7 de plus que Noé. On cherche les billes de Noé. Même si le mot « plus » apparaît, Noé possède la petite quantité.

[IMAGE_5]

::: exemple Retrouver une quantité avant le supplément
28 − 7 = 21. Noé possède 21 billes. Vérification : 21 + 7 = 28.
:::

::: retenir Le sens avant le calcul
« De plus » ou « de moins » compare avec un écart. « Fois plus », « fois autant » ou « fois moins » compare avec des parts égales. Toujours préciser à qui correspond chaque quantité avant de choisir addition, soustraction, multiplication ou division.
:::

## V. Expliquer sa vérification

::: methode Contrôler la relation
Pour un écart, retrouver la grande quantité en ajoutant l’écart à la petite. Pour une comparaison multiplicative, retrouver la grande quantité en répétant la petite le bon nombre de fois. Une mesure se vérifie dans la même unité.
:::
''')
write('fiche_289.txt','''Titre: Distinguer « de plus » et « fois plus »

<!-- optitab:1 -->
::: retenir Deux relations différentes
« De plus » : un supplément. « Fois autant » ou « fois plus » : une quantité répétée en groupes égaux.
:::

[IMAGE_1]

::: exemple
Avec une référence de 6 cubes : 3 de plus donnent 6 + 3 = 9 cubes ; 3 fois autant donnent 3 × 6 = 18 cubes.
:::

::: methode Grande ou petite quantité ?
Repérer ce que l’on connaît et ce que l’on cherche. Pour la grande quantité, ajouter l’écart ou multiplier la référence. Pour la petite, retirer l’écart ou partager la grande quantité en parts égales.
:::

::: attention
« Trois fois moins » demande un partage en trois parts égales ; « trois de moins » demande de retirer trois. Les mots seuls ne suffisent pas : lire qui possède la grande quantité.
:::
''')
EX=[]
def ex(i,title,statement,questions,steps,error,difficulty='medium'):
 t=f'=== {title}\nId: {i}\nDifficulté: {difficulty}\n\nÉnoncé:\n<!-- optitab:1 -->\n{statement}\n\n[IMAGE_1]\n\n'
 t+='\n'.join(f'{j}. {q}' for j,q in enumerate(questions,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(heading,method,reason,result,short) in enumerate(steps,1):
  t+=f'\n## Question {j} : {heading}\n\n::: methode\n{method}\n:::\n\n::: etape Raisonnement\n{reason}\n:::\n\n::: resultat\n{result}\n:::\n'
 t+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
 t+='\n'.join(f'{j}. {s[4]}' for j,s in enumerate(steps,1))+'\n\n===\n'
 EX.append(t)

ex(4761,'Découverte - Un supplément ou trois groupes',
'Lina possède 7 billes. Noé en possède 3 de plus que Lina. Sami en possède 3 fois autant que Lina.',
['Expliquer ce que le nombre 3 représente pour Noé, puis pour Sami.', 'Calculer les billes de Noé et de Sami avec les deux opérations adaptées.', 'Vérifier chaque comparaison avec les groupes ou le supplément.'],[
('Donner un sens au nombre 3','Distinguer un nombre de billes et un nombre de groupes.', 'Pour Noé, 3 compte des billes supplémentaires. Pour Sami, 3 compte des groupes de 7 billes. La quantité de référence est celle de Lina dans les deux cas.', 'Un supplément de 3 billes ; trois groupes de 7 billes.', 'Noé : un écart de 3 ; Sami : trois groupes égaux.'),
('Calculer deux collections','Additionner un supplément, multiplier des groupes égaux.', 'Noé : 7 + 3 = 10 billes. Sami : 3 × 7 = 21 billes.\n\n[IMAGE_2]', 'Noé possède 10 billes ; Sami en possède 21.', '7 + 3 = 10 ; 3 × 7 = 21 billes.'),
('Contrôler les relations','Retrouver l’écart et les groupes.', 'Pour Noé : 10 − 7 = 3 billes d’écart. Pour Sami : 7 + 7 + 7 = 21 billes, soit les trois groupes attendus.', 'Les deux relations sont respectées.', 'Écart de 3 pour Noé ; trois groupes de 7 pour Sami.')
], 'Ajouter 3 ne donne pas trois groupes de la collection de Lina.', 'easy')

ex(4762,'Entraînement - Répéter un prix de référence',
'Un album coûte 12 €. Un coffret coûte 4 fois plus cher que cet album. Quel est le prix du coffret ?',
['Reformuler « 4 fois plus cher » avec des prix égaux. Quelle est la référence ?', 'Calculer le prix du coffret.', 'Expliquer pourquoi ajouter seulement 4 € ne respecte pas la comparaison.'],[
('Repérer le prix répété','Le prix de l’album sert de référence.', 'Le coffret coûte autant que quatre albums de ce prix. Le nombre 4 compte les répétitions du prix de 12 €.', 'Quatre groupes de 12 €.', 'Le prix de référence est 12 €, répété quatre fois.'),
('Trouver le prix du coffret','Décomposer le prix en dizaines et unités.', '4 × 10 = 40 ; 4 × 2 = 8 ; 40 + 8 = 48. Donc 4 × 12 = 48.\n\n[IMAGE_2]', 'Le coffret coûte 48 €.', '4 × 12 = 48 €.'),
('Distinguer le supplément et le prix répété','Comparer les deux sens du nombre 4.', '12 + 4 = 16 correspondrait à 4 € de plus. Pour vérifier le coffret : 12 + 12 + 12 + 12 = 48. Il faut bien les quatre prix entiers.', '16 € ne conviennent pas ; le prix recherché est 48 €.', 'Ajouter 4 donnerait 16 € ; quatre fois 12 donnent 48 €.')
], '4 indique un nombre de prix égaux, pas un supplément de 4 €.')

ex(4763,'Entraînement - Retrouver la petite collection',
'Une boîte contient 56 cartes, soit 7 fois autant qu’une pochette. Combien la pochette contient-elle de cartes ?',
['Les 56 cartes représentent-elles une seule petite collection ou sept ? Prévoir l’opération.', 'Calculer le contenu de la pochette.', 'Vérifier en reconstituant la boîte.'],[
('Identifier la grande collection','La boîte correspond à sept pochettes identiques.', 'Les 56 cartes forment la grande collection. On les répartit en 7 parts égales ; une part représente la pochette.', 'Partager 56 en sept parts égales.', '56 est le grand total ; on cherche une part sur sept.'),
('Chercher une part','Utiliser la table de 7 à l’envers.', '7 × 8 = 56, donc 56 ÷ 7 = 8.\n\n[IMAGE_2]', 'La pochette contient 8 cartes.', '56 ÷ 7 = 8 cartes.'),
('Reconstituer la boîte','Répéter la petite collection sept fois.', 'Sept parts de 8 cartes redonnent 7 × 8 = 56 cartes. On retrouve exactement la boîte.', 'La petite collection est vérifiée.', '7 × 8 = 56 cartes.')
], 'Multiplier 56 par 7 chercherait une collection encore plus grande que la boîte.')

ex(4764,'Entraînement - Lire « de plus » dans le bon sens',
'Un ruban rouge mesure 18 cm. Il mesure 6 cm de plus qu’un ruban bleu. Quelle est la longueur du ruban bleu ?',
['Quel ruban est le plus long ? Que représente le nombre 6 ?', 'Calculer la longueur du ruban bleu.', 'Vérifier la longueur rouge et expliquer pourquoi il ne s’agit pas de « six fois autant ».'],[
('Repérer la petite longueur','Le supplément appartient au ruban rouge.', 'Le rouge est le plus long. Les 6 cm sont l’écart entre les rubans. Pour retrouver le bleu, on retire cet écart du rouge.', 'Le bleu est plus court de 6 cm.', 'Rouge plus long ; 6 cm d’écart.'),
('Retirer le supplément','Chercher la petite quantité malgré le mot « plus ».', '18 − 6 = 12.\n\n[IMAGE_2]', 'Le ruban bleu mesure 12 cm.', '18 − 6 = 12 cm.'),
('Contrôler le sens','Ajouter l’écart à la petite longueur.', '12 + 6 = 18. On retrouve la longueur du ruban rouge. L’énoncé donne un supplément de 6 cm, pas six bandes égales au bleu.', 'L’écart de 6 cm est vérifié.', '12 + 6 = 18 cm ; c’est un écart, pas un facteur.')
], 'Le mot « plus » ne signifie pas toujours qu’il faut additionner : ici on cherche la longueur avant le supplément.')

ex(4765,'Entraînement - Corriger une lecture de « fois moins »',
'Mila possède 36 images. Sami en possède 3 fois moins que Mila. Éva propose de retirer seulement 3 images à 36 pour trouver la collection de Sami.',
['Expliquer pourquoi le calcul proposé ne représente pas « 3 fois moins ».', 'Calculer la collection de Sami avec des parts égales.', 'Vérifier le résultat et préciser ce que donnerait « 3 images de moins ».'],[
('Comprendre le partage','Trois fois moins correspond à une part sur trois.', 'Retirer 3 images représente un écart de 3. Ici, trois collections identiques à celle de Sami doivent redonner la collection de Mila.', 'La proposition d’Éva confond un écart et un partage.', 'Il faut une part sur trois, pas retirer trois images.'),
('Trouver la collection de Sami','Chercher le nombre que l’on répète trois fois.', '3 × 12 = 36. Donc 36 ÷ 3 = 12.\n\n[IMAGE_2]', 'Sami possède 12 images.', '36 ÷ 3 = 12 images.'),
('Comparer les deux expressions','Contrôler les parts et le supplément.', 'Pour Sami : 12 + 12 + 12 = 36 images, ce qui vérifie le partage. Avec 3 images de moins seulement : 36 − 3 = 33 images. Ce serait une autre histoire.', 'Trois fois moins : 12 images ; trois de moins : 33 images.', 'Trois parts de 12 donnent 36 ; 36 − 3 = 33.')
], '« Fois moins » demande des parts égales ; le nombre de parts n’est pas le nombre d’images à retirer.')

ex(4766,'Problème - Comparer des masses dans la même unité',
'Une petite boîte a une masse de 250 g. Une grande boîte a une masse quatre fois aussi grande. On annonce que la grande boîte a une masse de 1 kg.',
['Sans convertir en kilogrammes, prévoir le calcul de la masse de la grande boîte en grammes.', 'Calculer cette masse en grammes.', 'Vérifier l’annonce de 1 kg et expliquer pourquoi ajouter 4 g ne conviendrait pas. On rappelle que 1 kg vaut 1 000 g.'],[
('Garder une seule unité','Répéter quatre fois la masse en grammes.', 'La masse de référence est 250 g. La grande boîte correspond à quatre masses identiques, et non à un supplément de 4 g.', 'Calculer quatre fois 250 g.', 'Multiplier 250 par 4, en grammes.'),
('Regrouper les masses','Former deux paires de masses égales.', '250 + 250 = 500 ; 500 + 500 = 1 000. Donc 4 × 250 = 1 000.\n\n[IMAGE_2]', 'La grande boîte a une masse de 1 000 g.', '4 × 250 = 1 000 g.'),
('Vérifier la mesure annoncée','Comparer dans la même unité.', '1 kg vaut 1 000 g : l’annonce est juste. Ajouter seulement 4 g donnerait 250 + 4 = 254 g, ce qui ne représente pas quatre masses de 250 g.', 'La grande boîte a bien une masse de 1 kg.', '1 kg vaut 1 000 g ; 254 g ne conviennent pas.')
], 'Ne pas comparer directement le nombre 1 du kilogramme au nombre 250 des grammes : les unités sont différentes.')

ex(4767,'Problème - Raconter la comparaison dans les deux sens',
'Le schéma représente deux trajets. Le trajet A mesure 32 km. Sa longueur correspond à quatre trajets B identiques.',
['Dire la comparaison avec « quatre fois plus long », puis avec « quatre fois moins long », en nommant A et B.', 'Calculer la longueur du trajet B.', 'Vérifier en répétant B. Pourquoi ne faut-il pas multiplier 32 par 4 pour trouver B ?'],[
('Changer le sens de la phrase','Nommer d’abord le grand et le petit trajet.', 'A correspond à quatre trajets B. A est quatre fois plus long que B. Dans l’autre sens, B est quatre fois moins long que A.', 'A est le grand trajet ; B est le petit.', 'A : quatre fois B ; B : une part sur quatre de A.'),
('Chercher le petit trajet','Partager la grande longueur en quatre parts égales.', '4 × 8 = 32. Donc 32 ÷ 4 = 8.\n\n[IMAGE_2]', 'Le trajet B mesure 8 km.', '32 ÷ 4 = 8 km.'),
('Contrôler la longueur totale','Répéter B pour retrouver A.', '8 + 8 + 8 + 8 = 32 km. Multiplier la grande longueur par 4 chercherait un trajet plus long que A, alors que B est plus court.', 'Quatre trajets B redonnent bien le trajet A.', '4 × 8 = 32 km ; multiplier 32 chercherait plus grand.')
], 'Il faut lire dans quel sens va la comparaison, et non multiplier automatiquement dès que l’on voit « fois ».')

ex(4768,'Problème - Décrire un écart et un rapport',
'Noé possède 15 cartes. Lina en possède 30. Noé dit : « Lina en a 2 de plus que moi. » Lina répond : « J’en ai 2 fois autant que toi. »',
['Vérifier la phrase de Noé en calculant ce que donneraient 2 cartes de plus.', 'Vérifier la phrase de Lina avec deux groupes égaux.', 'Calculer le véritable écart et écrire deux phrases justes, l’une avec « de plus », l’autre avec « fois autant ».'],[
('Vérifier un supplément annoncé','Ajouter le supplément à la référence.', '15 + 2 = 17, et non 30. La phrase de Noé n’est donc pas correcte.', 'Lina n’a pas seulement 2 cartes de plus.', '15 + 2 = 17, pas 30.'),
('Vérifier deux groupes identiques','Répéter deux fois les cartes de Noé.', '2 × 15 = 30. La phrase de Lina est correcte.\n\n[IMAGE_2]', 'Lina possède deux fois autant de cartes que Noé.', '2 × 15 = 30 cartes.'),
('Nommer les deux relations','L’écart et le nombre de groupes sont différents.', '30 − 15 = 15 cartes d’écart. On peut dire : « Lina possède 15 cartes de plus que Noé » et « Lina possède 2 fois autant de cartes que Noé ». Les deux phrases décrivent les mêmes collections.', 'Écart : 15 cartes ; deux groupes égaux à la collection de Noé.', '15 cartes de plus et 2 fois autant.')
], 'Le nombre de groupes n’est pas l’écart entre les collections.')

ex(4769,'Synthèse - Inventer deux comparaisons différentes',
'On part d’une collection de 8 jetons. Deux schémas sont proposés : un supplément de 4 jetons ; quatre groupes égaux à la collection de départ.',
['Inventer deux histoires courtes avec des personnages : l’une avec « 4 jetons de plus », l’autre avec « 4 fois autant ». Dire à qui appartiennent les 8 jetons.', 'Résoudre les deux histoires en nommant les quantités obtenues.', 'Vérifier que chaque réponse respecte bien la comparaison de son histoire.'],[
('Écrire deux situations','Conserver la même collection de référence.', 'Exemples : « Lina possède 8 jetons. Noé en possède 4 de plus que Lina. Combien Noé en possède-t-il ? » Puis : « Lina possède 8 jetons. Sami en possède 4 fois autant que Lina. Combien Sami en possède-t-il ? » D’autres personnages conviennent si les relations sont les mêmes.', 'Deux histoires avec la même référence et deux comparaisons différentes.', 'Un supplément de 4 jetons ; quatre collections de 8 jetons.'),
('Résoudre les deux histoires','Choisir l’opération d’après le schéma.', 'Noé : 8 + 4 = 12 jetons. Sami : 4 × 8 = 32 jetons.\n\n[IMAGE_2]', 'Dans ces exemples : 12 jetons pour Noé, 32 pour Sami.', '8 + 4 = 12 ; 4 × 8 = 32 jetons.'),
('Valider les histoires','Retrouver le supplément et les groupes.', 'Pour le supplément : 12 − 8 = 4. Pour les groupes : 8 + 8 + 8 + 8 = 32. Les réponses répondent bien aux deux questions, sans confondre l’écart et le nombre de groupes.', 'Les deux comparaisons sont respectées.', 'Écart de 4 pour Noé ; quatre groupes de 8 pour Sami.')
], 'Une histoire doit préciser la collection de référence et le personnage dont on cherche la quantité ; le calcul seul ne suffit pas.', 'hard')

write('exercices.txt','\n'.join(EX));write('exercices_retires.txt','')
print('350 : un cours, une fiche, neuf exercices et 27 questions.')
