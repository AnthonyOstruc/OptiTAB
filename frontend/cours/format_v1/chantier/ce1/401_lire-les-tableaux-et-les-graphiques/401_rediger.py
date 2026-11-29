from pathlib import Path
import ast,re
D=Path(__file__).resolve().parent
def write(n,s):(D/n).write_text(s.strip()+'\n',encoding='utf-8')
write('cours_402.txt',(D/'401_cours.txt').read_text(encoding='utf-8'))
write('fiche_340.txt','''Titre: Résumé : Lire les tableaux et les graphiques

<!-- optitab:1 -->
::: objectifs
- Trouver les bonnes données et choisir entre lecture directe, total et écart.
:::

## I. Comprendre le document
- Lire le titre, le groupe observé et ce que comptent les nombres.
- Repérer les noms des lignes, colonnes ou barres.
- Garder l’unité : élèves, votes ou objets selon les données.
- Ne pas remplacer une information manquante par zéro sans raison.

## II. Croiser les deux critères
- Pour une case : suivre la ligne et la colonne indiquées dans la question.
- Exemple À vélo et Mardi : sept élèves.
- Vérifier les deux en-têtes ; une autre case peut garder seulement un des critères.
- Une lecture directe ne demande pas forcément un calcul.

[IMAGE_1]

## III. Lire les barres
- Chercher le nom, suivre la barre et lire son sommet sur l’axe.
- Ici, une graduation représente un vote et les barres partent du même zéro.
- La plus haute barre donne le plus grand effectif ; signaler les égalités.
- Sans noms, on ne peut pas associer une hauteur à un choix précis.

## IV. Calculer et vérifier
- Un total additionne les effectifs du groupe demandé, sans compter deux fois.
- Un écart soustrait le plus petit effectif du plus grand.
- Une nouvelle réponse modifie sa catégorie et le total ; contrôler avec les nouvelles données.
- Comparer chaque catégorie d’un tableau à sa barre, puis les totaux.
- Limiter la réponse aux données : deux jours peuvent compter deux fois les mêmes personnes.

## V. Les pièges à éviter
::: attention Les 5 erreurs classiques
1. Lire un nombre voisin : vérifier la ligne et la colonne ensemble.
2. Ajouter quand une seule case suffit : lire la question avant de calculer.
3. Confondre total et écart : réunir avec une addition, comparer avec une soustraction.
4. Mesurer les centimètres d’une barre : utiliser les graduations et leur unité.
5. Ajouter deux fois les nouveaux votes : choisir l’ancien total augmenté ou la somme des nouveaux effectifs.
:::''')
tree=ast.parse((D.parent/'387_decouvrir-les-fractions/387_rediger.py').read_text(encoding='utf-8'))
for node in tree.body:
 if isinstance(node,ast.FunctionDef) and node.name=='section':exec(compile(ast.Module(body=[node],type_ignores=[]),'<section>','exec'))
source=(D/'401_sauvegarde_avant_refonte_20261123/source_en_ligne/exercices.txt').read_text(encoding='utf-8')
old={i:(t,d,b) for t,i,d,b in re.findall(r'^=== ([^\n]+)\nId: (\d+)\nDifficulté: (\w+)\n(.*?)(?=^=== [^\n]|\Z)',source,re.M|re.S)}
DATA={
'case7':('Lire le croisement demandé','Croiser la ligne À vélo avec la colonne Mardi.','La question impose le transport À vélo et le jour Mardi. On suit la ligne du vélo et on descend depuis l’en-tête Mardi ; leur case commune contient sept. Les nombres cinq et dix ne respectent chacun qu’un des deux critères.','On répond sept élèves à vélo le mardi. Il n’y a pas d’addition à effectuer : le nombre demandé est déjà écrit dans une seule case, et sa signification vient des deux en-têtes qui se croisent.','Lire cinq conserve le vélo mais change le jour ; lire dix conserve mardi mais change le transport. Vérifier ensemble les deux critères avant d’annoncer un nombre.'),
'totalL':('Réunir les deux modes le lundi','Additionner les effectifs de la seule colonne Lundi.','Dans la colonne Lundi, on lit huit élèves À pied et cinq À vélo. Ces deux catégories correspondent à des trajets distincts pour le même jour : on réunit leurs effectifs sans prendre les cases du mardi.','On calcule $8+5=13$. Treize élèves viennent à pied ou à vélo le lundi. Ce total concerne les deux moyens de transport du tableau ; les autres modes éventuels ne sont pas donnés et ne peuvent pas être ajoutés.','Ajouter huit et dix suit la ligne À pied sur deux jours au lieu de réunir les deux transports le lundi. Conserver le jour et choisir les deux cases de sa colonne.'),
'totalM':('Réunir les deux modes le mardi','Rester dans la colonne Mardi et réunir ses deux effectifs.','On repère la colonne Mardi avant de lire les lignes. Elle contient dix élèves À pied et sept À vélo. La question demande l’un ou l’autre de ces modes pour ce même jour, pas les élèves à vélo sur les deux jours.','On calcule $10+7=17$. Dix-sept élèves viennent à pied ou à vélo le mardi. Le résultat dépasse chacune des deux parties, ce qui permet de vérifier rapidement qu’on n’a pas donné seulement une case isolée.','Répondre dix ou sept ne retient qu’un transport alors que les deux sont demandés. Additionner les deux cases du mardi sans inclure celles du lundi.'),
'velo':('Comparer le vélo entre les jours','Relever les deux effectifs sur la ligne À vélo puis calculer leur écart.','La ligne À vélo donne cinq élèves pour lundi et sept pour mardi. Sept dépasse cinq : mardi est donc le jour où le vélo rassemble le plus d’élèves dans les deux observations présentées.','On calcule $7-5=2$. Mardi compte deux élèves à vélo de plus que lundi. Ce résultat compare seulement le vélo ; les effectifs À pied ne sont pas nécessaires pour répondre à cette question.','Utiliser dix et huit compare les élèves à pied, même si le même écart apparaît par hasard. Relier le calcul aux catégories réellement nommées dans la question.'),
'ecartTot':('Comparer les deux totaux','Calculer les totaux des colonnes avant de soustraire le plus petit du plus grand.','Pour lundi, on a $8+5=13$ élèves à pied ou à vélo. Pour mardi, on a $10+7=17$. On compare donc treize et dix-sept, plutôt que les deux nombres d’une seule ligne du tableau.','On calcule $17-13=4$. Le mardi dépasse le lundi de quatre élèves pour les deux transports réunis. Ce n’est pas un décompte de nouvelles personnes identifiées entre les jours : le tableau ne donne pas leurs noms.','Répondre deux reprend l’écart d’un seul transport et oublie l’autre. Additionner d’abord chaque colonne pour comparer exactement les totaux demandés.'),
'gap':('Comparer Ballon et Dessin','Lire les deux hauteurs avec leur nom puis soustraire les effectifs.','La barre Ballon atteint la graduation six et celle de Dessin la graduation trois. Une graduation représente un vote ; on dispose donc de six votes pour Ballon et trois pour Dessin avant le calcul.','On calcule $6-3=3$. Ballon reçoit trois votes de plus que Dessin. Cette différence se lit aussi comme les trois graduations qui séparent les sommets, avec une base et une échelle communes.','Additionner six et trois donne le total de ces deux catégories, pas leur différence. Pour combien de plus, chercher ce qu’il manque à trois pour atteindre six.'),
'votants':('Compter toutes les personnes','Additionner les trois effectifs avec un seul vote par personne.','Les sommets des barres donnent quatre votes Lecture, trois Dessin et six Ballon. Chaque personne a choisi une seule activité ; les trois groupes ne se recouvrent donc pas dans cette enquête.','On calcule $4+3+6=13$. Treize personnes ont répondu. Six est seulement le plus grand effectif d’une catégorie et trois est le nombre de choix proposés : aucun de ces deux nombres ne représente le groupe entier.','Donner six parce que Ballon est le premier choix oublie les personnes des autres catégories. Additionner toutes les hauteurs lues avec la même unité.'),
'topD':('Lire le premier choix et Dessin','Comparer les trois hauteurs puis lire séparément celle de Dessin.','Lecture atteint quatre, Dessin trois et Ballon six. Six est le plus grand effectif ; il correspond au nom Ballon sous la barre. Pour Dessin, on revient à sa propre barre et on conserve le niveau trois.','Ballon reçoit le plus de votes, avec six, et Dessin en reçoit trois. La question contient deux demandes : nommer le choix le plus fréquent et annoncer le nombre pour une autre catégorie ; on répond bien aux deux.','Répondre seulement Ballon oublie la seconde partie de la question. Séparer les deux informations et associer à chacune la bonne hauteur.'),
'lecture':('Lire les votes pour Lecture','Suivre la barre nommée Lecture jusqu’à son sommet et à la graduation.','On cherche le nom Lecture sous le diagramme. Sa barre part de zéro et monte jusqu’au niveau quatre sur l’axe vertical gradué de un en un ; la catégorie voisine Dessin s’arrête à trois.','On lit quatre votes pour Lecture. L’unité vient du graphique : il s’agit des choix exprimés pour cette activité, pas d’une durée de lecture ni du nombre de livres utilisés par les personnes.','Lire la graduation de la barre voisine décale la réponse d’une catégorie. Vérifier le nom avant de relier le sommet au nombre écrit sur l’axe.'),
'ajout':('Mettre à jour le nombre de votes','Ajouter les deux nouvelles personnes au total initial et vérifier les nouveaux effectifs.','Le total initial vaut $4+3+6=13$. Les deux personnes supplémentaires choisissent Dessin : son effectif devient $3+2=5$. Lecture reste à quatre et Ballon à six, car aucun nouveau vote ne leur est attribué.','On calcule $13+2=15$. Le nouveau total est quinze votes ; on peut vérifier avec $4+5+6=15$. Les deux méthodes utilisent les mêmes deux nouveaux choix, chacun compté une seule fois.','Calculer la somme des nouveaux effectifs puis ajouter encore deux compterait deux fois les nouvelles personnes. Choisir une méthode puis utiliser l’autre seulement comme contrôle.'),
'sansnoms':('Identifier l’information manquante','Distinguer la hauteur connue et le nom de la catégorie inconnue.','Le premier graphique annonce des hauteurs quatre, trois et six mais ne relie aucun nom aux barres. On peut connaître le plus grand effectif six, sans savoir s’il appartient à Lecture, Dessin ou Ballon.','Il manque les noms des choix sous les barres, ou une légende qui permette la même association. Le graphique complet fourni ensuite permet les autres lectures : on peut alors relier chaque hauteur à son activité.','Déduire le choix grâce à la position ou à la couleur suppose une convention qui n’est pas donnée. Un nom ou une légende explicite doit fournir cette correspondance.'),
'inventCase':('Inventer une lecture directe','Choisir une case et formuler une question qui nomme ses deux critères.','On peut prendre la ligne À vélo et la colonne Lundi : leur croisement contient cinq. Pour que le camarade retrouve cette même case, la question doit citer le vélo et le lundi, plutôt que laisser le jour implicite.','Une possibilité est : Combien d’élèves viennent à vélo lundi ? La réponse est cinq élèves. D’autres cases conviennent si la question permet de les identifier sans ambiguïté et si le nombre annoncé correspond à leur contenu.','Poser combien viennent à vélo sans préciser le jour laisse deux réponses possibles. Nommer les deux critères pour obtenir une lecture directe unique.'),
'inventSomme':('Inventer une question avec addition','Réunir les deux transports d’un même jour et annoncer ce groupe dans la question.','On peut choisir les dix élèves À pied et les sept À vélo de la colonne Mardi. Ces cases rassemblent les élèves des deux modes pour un seul jour ; la question demandera leur nombre réuni, pas l’une des parties.','Une possibilité est : Combien viennent à pied ou à vélo mardi ? On calcule $10+7=17$ et on répond dix-sept élèves. D’autres questions sont possibles si elles justifient réellement une addition des effectifs choisis.','Inventer une question sur une seule case ne répond pas à la demande d’addition. Vérifier que la phrase réunit plusieurs groupes sans compter deux fois les mêmes élèves.')
}
ANS={'case7':'7 élèves.','totalL':'13 élèves.','totalM':'17 élèves.','velo':'Mardi, avec 2 élèves de plus.','ecartTot':'4 élèves.','gap':'3 votes.','votants':'13 personnes.','topD':'Ballon : 6 votes ; Dessin : 3 votes.','lecture':'4 votes.','ajout':'15 votes.','sansnoms':'Il manque les noms des choix sous les barres.','inventCase':'Combien d’élèves viennent à vélo lundi ? 5 élèves.','inventSomme':'Combien viennent à pied ou à vélo mardi ? 17 élèves.'}
ORDER={'5238':['velo','totalL','totalM','case7','ecartTot'],'5236':['case7','totalL','totalM','velo','ecartTot'],'5237':['totalL','case7','totalM','velo','ecartTot'],'5241':['gap','votants','topD','lecture','ajout'],'5240':['votants','topD','gap','lecture','ajout'],'5239':['topD','votants','gap','lecture','ajout'],'5243':['sansnoms','votants','gap','lecture','ajout'],'5244':['inventCase','inventSomme','totalM','velo','ecartTot'],'5242':['totalM','totalL','case7','velo','ecartTot']}
NEW=[
('Lire BD pour B','Croiser le type BD avec l’équipe B.','Le tableau donne deux types de livres et deux équipes. On suit la ligne BD jusqu’à la colonne Équipe B : le nombre cinq est dans leur case commune. Le trois voisin correspond à la même sorte de livre mais à l’autre équipe.','Cinq élèves de l’équipe B ont emprunté une BD. La réponse se trouve dans une seule case et ne demande pas de réunir les albums avec les BD de cette équipe.','Ajouter trois et cinq compterait les BD des deux équipes au lieu de celles de B seulement. Garder simultanément les deux critères demandés.'),
('Lire Albums pour A','Suivre la ligne Albums et la colonne Équipe A.','La ligne Albums contient quatre pour l’équipe A et deux pour l’équipe B. La question demande A : on choisit donc le quatre au croisement avec cette colonne, et non le cinq de la ligne BD.','Quatre élèves de l’équipe A ont emprunté un album. On peut vérifier en repartant de l’en-tête Équipe A puis en descendant jusqu’à la ligne Albums : on retrouve la même case.','Lire deux conserve Albums mais change l’équipe. Vérifier la colonne aussi soigneusement que le nom du type de livre.'),
('Calculer le total de A','Réunir les deux types de livres dans la colonne Équipe A.','L’équipe A compte trois élèves avec une BD et quatre avec un album. Chaque élève n’a emprunté qu’un livre et apparaît donc dans une seule des deux lignes, ce qui permet de réunir les effectifs sans doublon.','On calcule $3+4=7$. L’équipe A compte sept élèves dans ce tableau. Le total ne demande pas de prendre les deux et cinq de l’équipe B, qui appartiennent à une autre colonne.','Ajouter trois et cinq suit la ligne BD et réunit les équipes. Pour le total de A, conserver la colonne A et additionner ses deux types de livres.'),
('Calculer le total de B','Additionner les deux effectifs de la colonne Équipe B.','Dans l’équipe B, cinq élèves ont choisi une BD et deux un album. Les groupes sont distincts puisque chaque élève emprunte un seul livre ; on doit compter les deux catégories pour obtenir l’effectif de cette équipe.','On calcule $5+2=7$. L’équipe B compte sept élèves, comme A. Le corrigé rappelle les deux totaux identiques, mais les nombres de BD et d’albums restent différents dans les deux équipes.','Déduire que toutes les cases sont égales parce que les totaux font sept serait faux. L’égalité des équipes ne fixe pas la répartition des choix à l’intérieur.'),
('Comparer les BD','Relever les deux cases de la ligne BD puis calculer leur différence.','La ligne BD donne trois élèves pour A et cinq pour B. Le plus grand effectif est cinq ; l’équipe B est donc celle qui a le plus de lecteurs de BD dans le groupe interrogé, même si les deux équipes ont sept élèves.','On calcule $5-3=2$. L’équipe B compte deux élèves de plus avec une BD que l’équipe A. Cette comparaison concerne une seule ligne, pas le total des livres de toutes les catégories.','Répondre égalité parce que les équipes ont chacune sept élèves confond total et répartition. Comparer les deux cases de BD, qui valent trois et cinq.')]
NEWANS=['5 élèves.','4 élèves.','7 élèves.','7 élèves.','Équipe B, avec 2 élèves de plus.']
ids=['5238','5236','5237','5241','5240','5239','5243','5244','5242','nouveau-1'];blocks=[]
for k,ident in enumerate(ids,1):
 if ident=='nouveau-1':
  title='Synthèse - Deux équipes à la bibliothèque';diff='hard';context='Quatorze élèves sont répartis entre deux équipes A et B. Chacun a emprunté un seul livre : une BD ou un album. Le tableau donne les effectifs selon ces deux critères.\n\n| Livre | Équipe A | Équipe B |\n|---|---|---|\n| BD | 3 | 5 |\n| Albums | 4 | 2 |'
  qs=['Combien d’élèves de B ont emprunté une BD ?','Combien d’élèves de A ont emprunté un album ?','Combien d’élèves compte l’équipe A ?','Combien d’élèves compte l’équipe B ?','Quelle équipe compte le plus d’élèves avec une BD, et de combien ?'];details=NEW;answers=NEWANS
 else:
  title,diff,body=old[ident];en=body.split('Énoncé:')[1].split('Étapes:')[0];context=re.split(r'^1\. ',en,flags=re.M)[0];context=re.sub(r'\[IMAGE_\d+\]|<!-- optitab:1 -->','',context).strip();qs=re.findall(r'^\d+\. (.*)',en,re.M);qs=[q.replace('Quel jeu reçoit','Quelle activité reçoit') for q in qs]
  if k in [7,8]:diff='medium'
  if k==9:title=title.replace('Problème','Synthèse',1)
  keys=ORDER[ident];details=[DATA[key] for key in keys];answers=[ANS[key] for key in keys]
  if k in [1,2,3,8,9]:context+='\n\nOn compte ici seulement les déplacements À pied et À vélo pour le jour indiqué. Les autres modes éventuels ne sont pas donnés.'
  else:context+=' Une seule réponse est comptée par personne. Les questions 1 à 4 utilisent le vote initial ; les deux nouvelles personnes sont ajoutées à la question 5.'
 t=f'=== {title}\nId: {ident}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{context}\n\n[IMAGE_1]\n\n'+'\n\n'.join(f'{j}. {q}' for j,q in enumerate(qs,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(detail,ans) in enumerate(zip(details,answers),1):t+=section(j,*detail[:4],ans,detail[4],image=j==(4 if k==10 else 5 if k in [1,2,3,8,9] else 3))
 t+='\n::: retenir\n- Lire les noms et l’unité avant de choisir les nombres utiles.\n- Croiser les critères pour une case ; additionner pour réunir et soustraire pour comparer.\n- Vérifier le sens de la réponse et les données utilisées, sans compter deux fois les nouveautés.\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {ans}' for j,ans in enumerate(answers,1));blocks.append(t)
write('exercices.txt','\n\n===\n\n'.join(blocks).replace('Observer le tout','Sélectionner les données').replace('Expliquer et vérifier','Lire ou calculer puis contrôler'))
print('Cours',len((D/'cours_402.txt').read_text(encoding='utf-8')),'caractères ; dix exercices rédigés.')
