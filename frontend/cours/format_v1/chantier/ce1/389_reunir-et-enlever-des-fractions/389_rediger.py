from pathlib import Path
import re,ast
D=Path(__file__).resolve().parent
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
def frac(a,b):return rf'\frac{{{a}}}{{{b}}}'
write('cours_390.txt',(D/'389_cours.txt').read_text(encoding='utf-8'))
write('fiche_328.txt',r'''Titre: Résumé : Réunir et enlever des fractions

<!-- optitab:1 -->
::: objectifs
- Calculer avec des parts de même taille et trouver le complément au tout.
:::

## I. Préparer le calcul
- Garder le même tout et des parts égales.
- Vérifier les dénominateurs identiques : les parts ont la même taille.
- Ne pas choisir deux fois une part et ne pas retirer plus de parts que le choix initial.

## II. Réunir ou enlever
- Addition : réunir les nombres de parts et garder le dénominateur.
- $\frac{1}{6}+\frac{3}{6}=\frac{4}{6}$.
- Soustraction : compter les parts conservées et garder le dénominateur.
- $\frac{5}{6}-\frac{2}{6}=\frac{3}{6}$.

[IMAGE_1]

## III. Compléter au tout
- Le tout partagé en cinq contient cinq cinquièmes.
- Avec deux parts choisies, il manque $5-2=3$ parts.
- Le complément de deux cinquièmes est trois cinquièmes.
- Vérification : $\frac{2}{5}+\frac{3}{5}=1$.
- Si tout est déjà choisi, aucune part ne manque.

## IV. Vérifier
- Résultat d’une différence et partie retirée : retrouver le choix de départ.
- Fraction et complément : retrouver le tout entier.
- Après sept huitièmes moins deux huitièmes, il reste cinq huitièmes ; le complément au tout est trois huitièmes.

## V. Les pièges à éviter

::: attention Les 5 erreurs classiques
1. Additionner ou soustraire les dénominateurs : la taille des parts ne change pas.
2. Réunir deux fois la même part : choisir des parts distinctes du même tout.
3. Retirer des parts qui n’étaient pas choisies : partir du choix indiqué.
4. Confondre retrait et complément : le complément dépend du résultat final et du tout entier.
5. Oublier ce que vérifie le contrôle : préciser si l’on retrouve le départ ou le tout.
:::''')
tree=ast.parse((D.parent/'387_decouvrir-les-fractions/387_rediger.py').read_text(encoding='utf-8'))
for node in tree.body:
 if isinstance(node,ast.FunctionDef) and node.name=='section':exec(compile(ast.Module(body=[node],type_ignores=[]),'<section>','exec'))
source=(D/'389_sauvegarde_avant_refonte_20261122/source_en_ligne/exercices.txt').read_text(encoding='utf-8')
old={i:(t,d,b) for t,i,d,b in re.findall(r'^=== ([^\n]+)\nId: (\d+)\nDifficulté: (\w+)\n(.*?)(?=^=== [^\n]|\Z)',source,re.M|re.S)}
DATA={'5128':[(1,3,6,'+')],'5129':[(2,3,8,'+'),(4,2,10,'+')],'5130':[(5,2,6,'-'),(3,1,5,'-')],'5132':[(3,1,4,'+')],'5133':[(4,3,10,'+')],'5134':[(10,3,10,'-')],'5135':[(1,2,4,'+')],'nouveau-1':[(7,2,8,'-')]}
blocks=[]
for k,ident in enumerate([str(x) for x in range(5128,5137)]+['nouveau-1'],1):
 if ident!='nouveau-1':
  title,diff,body=old[ident];en=body.split('Énoncé:')[1].split('Étapes:')[0]
  context=re.split(r'^1\. ',en,flags=re.M)[0];context=re.sub(r'\[IMAGE_\d+\]|<!-- optitab:1 -->','',context).strip()
  qs=re.findall(r'^\d+\. (.*)',en,re.M);answers=re.findall(r'^\d+\. (.*)',body.split('Solution:')[1],re.M)
  if k in [7,8]:diff='medium'
  if k==9:title=title.replace('Problème','Synthèse',1)
 else:
  title='Synthèse - Le ruban de Maël';diff='hard';context='Maël a marqué sept huitièmes d’un ruban. Il efface les marques de deux huitièmes parmi les parts marquées. Le ruban entier garde le même partage en huit parts égales.'
  qs=['Quel est le dénominateur commun et que signifie-t-il ?','Combien de parts restent marquées après le retrait ?','Écris le calcul et la fraction encore marquée.','Quelle fraction complète la partie encore marquée pour reconstituer le tout ?','Vérifie que la fraction obtenue et son complément reconstituent le tout.']
  answers=['', '5 parts.',r'$\frac{7}{8}-\frac{2}{8}=\frac{5}{8}$.',r'$\frac{3}{8}$ : 3 parts.',r'$\frac{5}{8}+\frac{3}{8}=1$.']
 if ident in DATA:
  cases=DATA[ident];a,b,den,op=cases[0];num=a+b if op=='+' else a-b;missing=den-num
  partname={4:'quart',5:'cinquième',6:'sixième',8:'huitième',10:'dixième'}[den]
  actionpart=('une part supplémentaire.' if b==1 else f'{b} parts supplémentaires.') if op=='+' else ('une part à retirer.' if b==1 else f'{b} parts à retirer.')
  answers[0]=f'Le dénominateur est {den} : le tout est partagé en {den} parts égales.'
  if ident=='5132':answers[3]=r'$\frac{0}{4}$ : aucune part.'
  if ident=='5134':qs[3]='Quelle fraction complète la partie rouge pour reconstituer le tout ?'
  if ident=='5133':context+=' Les deux couleurs concernent des parts différentes du même tout.'
  if ident=='5132':context+=' Les parts réunies sont différentes : aucune n’est comptée deux fois.'
  calcs=[]
  for aa,bb,dd,oo in cases:
   result=aa+bb if oo=='+' else aa-bb
   calcs.append(rf'On compte ${aa}{oo}{bb}={result}$ parts, donc ${frac(aa,dd)}{oo}{frac(bb,dd)}={frac(result,dd)}$.')
  specific=('La fraction rouge correspond à tout ce qui n’est pas bleu. On part donc des dix dixièmes du tout et on retire les trois dixièmes bleus.' if ident=='5134' else 'Les quatre parts bleues et les trois autres parts vertes ne se recouvrent pas : on réunit ces deux choix pour compter toutes les parts coloriées.' if ident=='5133' else 'Noé a changé à tort la taille des parts en ajoutant les nombres du bas. Le partage en quatre reste le même : les parts réunies sont toujours des quarts.' if ident=='5135' else 'Les parts ajoutées proviennent des emplacements encore disponibles ; aucune part n’est choisie deux fois.' if op=='+' else 'Les parts retirées appartiennent au choix de départ ; on compte ensuite uniquement celles qui restent choisies.')
  details=[
   ('Lire le partage commun','Identifier le tout et la taille de part utilisée dans le premier calcul.',f'Le tout de référence est la figure ou la bande entière. Les deux fractions du premier calcul ont {den} en bas : elles décrivent des parts de la même taille, issues d’un partage en {den} parts égales.',f'Le dénominateur commun est donc {den}. Ce nombre décrit le partage entier, y compris les parts non choisies. L’opération changera le nombre de parts retenues, mais elle ne modifiera ni les bords du tout ni la taille des parts.','Confondre le dénominateur avec le résultat du calcul mélange le partage et le choix. Lire le nombre du bas dans les deux fractions avant de compter les parts.'),
   ('Compter les parts obtenues','Repérer si l’on réunit des parts ou si l’on en retire.',specific+f' Le choix de départ compte {a} '+('part' if a==1 else 'parts')+' et l’action concerne '+actionpart,rf'Je calcule ${a}{op}{b}={num}$. Le résultat compte {num} parts de la taille d’un '+partname+' du tout. Je n’ai pas changé le partage ; le nombre obtenu est le nombre de parts retenues après l’action, pas le nombre de parts de la bande entière.','Choisir une addition alors que l’histoire retire des parts, ou l’inverse, change le résultat. Expliquer l’action, puis contrôler que la quantité choisie augmente ou diminue dans le bon sens.'),
   ('Écrire le résultat fractionnaire','Calculer les nombres de parts et garder leur dénominateur.',' '.join(calcs)+' '+specific,f'Le premier résultat contient {num} parts sur les {den} parts égales du tout. Le nombre du haut change avec le choix ; le nombre du bas reste {den}. '+('La question demande deux calculs : chacun a été effectué avec son propre dénominateur commun.' if len(cases)>1 else 'L’écriture conserve donc le sens de l’opération sur les mêmes petites parts.'),'Additionner ou soustraire les dénominateurs changerait la taille des parts. La règle consiste à compter les parts choisies ou conservées, en gardant le partage commun.'),
   ('Trouver le complément au tout','Partir de toutes les parts du tout et enlever les parts du résultat final.',rf'Le tout contient {den} parts égales. Après le premier calcul, {num} parts sont retenues. Je cherche celles qui manquent au tout : ${den}-{num}={missing}$. '+('Aucune part ne manque, puisque le résultat couvre déjà le tout.' if not missing else 'Ce nombre compte les autres parts du même partage.'),rf'Le complément est ${frac(missing,den)}$. '+('Cette écriture signifie zéro part choisie ; le dénominateur continue à décrire le partage en quatre.' if not missing else f'Il représente {missing} parts de même taille à réunir au résultat final pour retrouver le tout.')+' Le complément concerne le résultat obtenu, et non forcément le choix présent au début ou la fraction retirée.','Confondre la partie retirée avec le complément peut oublier les parts déjà non choisies au départ. Repartir du résultat final et de toutes les parts du tout pour trouver ce qui manque.'),
   ('Reconstituer le tout','Réunir le résultat final et les parts complémentaires.',rf'Le résultat retient {num} parts et le complément en retient {missing}. Ensemble, on compte ${num}+{missing}={den}$ parts, soit toutes les parts du partage de référence.',rf'On écrit ${frac(num,den)}+{frac(missing,den)}=1$. La somme reconstitue exactement le tout, sans trou ni recouvrement. '+('Le complément nul n’ajoute aucune part et laisse le tout entier déjà obtenu.' if not missing else 'Cette vérification compte bien les deux parties différentes de la bande entière.')+' Je précise que ce contrôle vise le tout, et non seulement le choix de départ.','Vérifier avec une partie qui recouvre déjà des parts du résultat compterait ces parts deux fois. Utiliser le complément exact et contrôler que le nombre total de parts retrouve le partage du tout.')]
  imageq=3
 elif ident=='5131':
  details=[
   ('Décrire le tout en cinquièmes','Choisir toutes les parts du partage en cinq.','Le premier tout est partagé en cinq parts égales. Une part est un cinquième. Pour retrouver toute la bande, il faut réunir les cinq parts, et non seulement celles déjà choisies.',r'Le tout correspond à cinq cinquièmes : $\frac{5}{5}=1$. Cette écriture donne le nombre de parts à atteindre pour chercher ensuite le complément de deux cinquièmes.','Répondre un cinquième parce que le tout vaut un confond une petite part et la bande entière. Le nombre un désigne ici les cinq parts réunies.'),
   ('Compléter les deux cinquièmes','Retirer les parts déjà choisies des cinq parts du tout.',r'Deux parts sur les cinq sont déjà choisies. Je cherche les autres : $5-2=3$. Les parts restantes ont la même taille que les deux premières, car le partage n’a pas changé.',r'Le complément est donc $\frac{3}{5}$. Il représente trois parts différentes des deux déjà choisies. Ces parts doivent combler toute la zone encore sans couleur, sans repasser sur le choix initial.','Ajouter au hasard une fraction dont le numérateur est trois ne garantit pas la bonne taille de part. Le complément est formé des autres cinquièmes du même tout.'),
   ('Compléter les trois huitièmes','Appliquer la même recherche au partage en huit.',r'Le deuxième tout est partagé en huit parts égales et trois sont choisies. Je calcule $8-3=5$ parts manquantes. Ce résultat concerne le deuxième partage, pas le partage en cinquièmes.',r'Le complément est $\frac{5}{8}$. Il utilise huit en bas parce que chaque part est un huitième. Le dessin complété distingue les parts déjà choisies et celles qui complètent la bande.','Garder le dénominateur cinq du premier problème alors que la bande est partagée en huit changerait les parts. Reprendre le dénominateur de la situation en cours.'),
   ('Vérifier les cinquièmes','Réunir les deux parties du premier tout.',r'On compte $2+3=5$ parts : deux parts initiales et trois parts complémentaires. Elles correspondent aux cinq parts égales de la première bande.',r'La vérification est $\frac{2}{5}+\frac{3}{5}=1$. Les deux choix reconstituent le tout. Le nombre du bas reste cinq et les nombres du haut réunis comptent toutes les parts disponibles.','Ajouter seulement les nombres du haut puis oublier la taille des parts ne décrit pas le partage complet. Donner aussi les cinquièmes et expliquer pourquoi les cinq parts font le tout.'),
   ('Vérifier les huitièmes','Réunir les trois parts initiales et les cinq complémentaires.',r'Le second partage contient huit parts égales. Je compte $3+5=8$ parts réunies, exactement le nombre de parts du tout. Aucun emplacement ne reste sans être choisi.',r'On vérifie $\frac{3}{8}+\frac{5}{8}=1$. Le résultat est le tout entier du deuxième partage. Le contrôle confirme le complément de cinq huitièmes trouvé, indépendamment de la première bande.','Confondre les deux compléments peut donner trois huitièmes à la place de cinq huitièmes. Refaire le contrôle sur chaque partage séparément et retrouver toutes les parts du tout.')]
  imageq=3
 else:
  details=[
   ('Construire avec un sixième','Chercher les parts qui manquent pour obtenir quatre sixièmes.',r'Le résultat demandé contient quatre parts de la taille d’un sixième. Le premier terme apporte une part ; il faut encore $4-1=3$ parts de cette même taille.',r'Une somme possible est $\frac{1}{6}+\frac{3}{6}=\frac{4}{6}$. Les deux choix sont distincts et contiennent ensemble quatre parts. Le partage en six reste le même pendant la réunion.','Choisir trois comme nombre de bandes entières au lieu de trois sixièmes dépasserait le tout. Les deux termes doivent compter des parts de la même taille.'),
   ('Construire avec deux fractions égales','Partager les quatre parts choisies en deux groupes de même nombre.',r'Quatre parts peuvent être réparties en deux groupes de deux parts, car $2+2=4$. Chaque groupe représente deux sixièmes du même tout ; les groupes doivent utiliser des morceaux différents.',r'On écrit $\frac{2}{6}+\frac{2}{6}=\frac{4}{6}$. Les fractions ajoutées sont égales et les quatre parts réunies donnent la même quantité que dans la première construction.','Réutiliser exactement les deux mêmes morceaux pour les deux groupes ne ferait pas quatre parts distinctes. Deux choix de même fraction peuvent occuper des emplacements différents du même tout.'),
   ('Conserver la taille des parts','Expliquer ce que décrit le nombre six.',r'La bande initiale est partagée en six parts égales. Les deux sommes changent seulement la manière de regrouper quatre de ces parts. Elles ne modifient pas le découpage de la bande.','Le dénominateur reste six parce que les parts restent des sixièmes. Le numérateur quatre décrit le total choisi après la réunion. Le dessin complété garde les six emplacements du tout pour rendre cette distinction visible.','Additionner six et six ferait apparaître des douzièmes alors que l’on n’a pas recoupé les parts. Garder le nom de sixièmes tant que le partage ne change pas.'),
   ('Compléter les quatre sixièmes','Chercher les autres parts du tout de six parts.',r'Le tout contient six parts égales et quatre sont choisies. Il manque $6-4=2$ parts de cette taille pour couvrir la bande entière. Le complément ne dépend pas de la première somme utilisée.',r'Le complément est $\frac{2}{6}$. Les deux sixièmes manquants sont les autres parts du partage. Ils complètent les quatre sixièmes dans les deux constructions proposées, puisque leur résultat final est identique.','Utiliser le premier terme d’une somme comme complément sans vérifier le tout peut donner une quantité fausse. Le complément se calcule à partir du résultat quatre sixièmes et des six parts du tout.'),
   ('Contrôler le complément','Réunir toutes les parts sans en compter une deux fois.',r'Quatre parts du résultat et deux parts complémentaires donnent $4+2=6$ parts. On retrouve le nombre total de parts égales de la bande initiale.',r'Le contrôle est $\frac{4}{6}+\frac{2}{6}=1$. Il retrouve le tout entier. Les deux sommes proposées et le complément sont donc cohérents avec le même partage en six parts égales.','Vérifier uniquement que les deux premiers termes donnent quatre sixièmes ne contrôle pas le complément. Réunir aussi le résultat avec les deux sixièmes manquants pour retrouver le tout.')]
  imageq=3
 t=f'=== {title}\nId: {ident}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{context}\n\n[IMAGE_1]\n\n'+'\n\n'.join(f'{j}. {q}' for j,q in enumerate(qs,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(detail,ans) in enumerate(zip(details,answers),1):t+=section(j,*detail[:4],ans,detail[4],image=j==imageq)
 t+='\n::: retenir\n- Compter les parts de même taille sans modifier le partage du tout.\n- Garder le dénominateur commun et calculer le nombre de parts choisies ou conservées.\n- Vérifier le complément en reconstituant toutes les parts du tout.\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {ans}' for j,ans in enumerate(answers,1))
 blocks.append(t)
write('exercices.txt','\n\n===\n\n'.join(blocks))
print('389 :',len((D/'cours_390.txt').read_text(encoding='utf-8')),'caractères de cours, dix exercices.')
