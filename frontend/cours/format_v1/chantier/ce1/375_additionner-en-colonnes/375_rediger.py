from pathlib import Path
import re,json,shutil
D=Path(__file__).resolve().parent;B=D/'375_sauvegarde_avant_refonte_20261120';B.mkdir(exist_ok=True)
for n in ['cours_376.txt','fiche_314.txt','exercices.txt','etat.json']:
 if (D/n).exists() and not (B/n).exists():shutil.copy2(D/n,B/n)
def write(n,t):
 for label in ['unité','dizaine','centaine','millier','groupe']:
  t=re.sub(r'(\d+) '+label+r'\(s\)',lambda m:m[1]+' '+label+('s' if int(m[1])>1 else ''),t)
 (D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('etat.json',json.dumps({'statut':'en_cours','agent':'Codex principal seul','maj':'2026-11-20'},ensure_ascii=False))
write('cours_376.txt',(D/'375_cours.txt').read_text(encoding='utf-8'))
write('fiche_314.txt',r'''Titre: Résumé : Additionner en colonnes

<!-- optitab:1 -->
::: objectifs
- Poser une addition en respectant la valeur de chaque chiffre.
- Expliquer les retenues et vérifier une somme jusqu’à mille.
:::

## I. Aligner les rangs
- Unités sous unités, dizaines sous dizaines, centaines sous centaines.
- Placer les nombres courts depuis la droite : dans 405 + 78, le 8 est sous le 5.
- Prévoir une ligne pour les retenues au-dessus des nombres.

## II. Calculer de droite à gauche
- Réunir les unités, puis les dizaines et les centaines.
- Ajouter la retenue qui arrive avant de décider ce qu’on écrit.
- Pour 386 + 257 : $6+7=13$, $8+5+1=14$, $3+2+1=6$.
- La somme est $386+257=643$.

[IMAGE_1]

## III. Donner du sens aux retenues
- Dix unités s’échangent contre une dizaine ; dix dizaines contre une centaine.
- Treize unités donnent trois unités et une dizaine reportée.
- Avec trois nombres, vingt et une unités donnent une unité et deux dizaines reportées.
- Une retenue s’utilise une seule fois dans sa colonne d’arrivée.

## IV. Écrire et vérifier le résultat
- Garder les zéros : $579+321=900$.
- Dix centaines forment un millier : $642+358=1000$.
- Relire les nombres, les colonnes et les retenues.
- Contrôler par décomposition ou par une somme voisine.

## V. Les pièges à éviter

::: attention Les 5 erreurs classiques
1. Aligner les débuts des nombres : un nombre court se place depuis les unités, à droite.
2. Écrire tout le total dans une colonne : séparer le chiffre restant et les groupes échangés.
3. Oublier ou compter deux fois une retenue : pointer sa colonne d’arrivée au moment de l’utiliser.
4. Reporter toujours une seule dizaine : vingt unités donnent deux dizaines.
5. Oublier les zéros ou le millier final : les rangs doivent tous garder leur valeur.
:::''')

CASES=[(5002,[234,125]),(5004,[405,78]),(5003,[368,247]),(5007,[642,358]),(5006,[579,321]),(5005,[186,47,238]),(5010,[234,7]),(5008,[278,146]),(5009,[185,76,239]),('nouveau-1',[307,286])]
blocks={int(re.search(r'^Id: (\d+)',b,re.M)[1]):b for b in (B/'exercices.txt').read_text(encoding='utf-8').split('\n===\n') if 'Id:' in b}
def digits(nums):
 rows=[];carry=0
 for p in [1,10,100]:
  ds=[n//p%10 for n in nums];total=sum(ds)+carry
  rows.append(dict(ds=ds,incoming=carry,total=total,digit=total%10,outgoing=total//10));carry=total//10
 return rows
def math(eq):return '$'+eq+'$'
def colcalc(nums):
 rows=digits(nums);out=[]
 for label,nextgroup,d in zip(['Unités','Dizaines','Centaines'],['dizaine','centaine','millier'],rows):
  ns=d['ds']+([d['incoming']] if d['incoming'] else [])
  out.append(label+' : '+math('+'.join(map(str,ns))+'='+str(d['total']))+'.')
  out.append(f"On écrit {d['digit']} dans cette colonne et on reporte {d['outgoing']} {nextgroup}(s) au rang suivant." if d['outgoing'] else f"On écrit {d['digit']} dans cette colonne, sans nouveau report.")
 if sum(nums)>=1000:out.append('Le millier reporté est écrit dans la nouvelle colonne à gauche des centaines.')
 return '\n\n'.join(out)
out=[]
for k,(ident,nums) in enumerate(CASES,1):
 total=sum(nums);a=nums[0];missing=sum(nums[1:]);delta=-10 if ident==5007 else 10
 u,d,c=digits(nums);alt=[a,missing+delta];newtotal=sum(alt)
 if ident=='nouveau-1':
  title='Synthèse - Vérifier le stock de cartes';questions=['Une école a 307 cartes et reçoit 286 cartes. Pose l’addition et trouve le nouveau stock.','Combien d’unités écrit-on, et combien de dizaines reporte-t-on ?','Combien de dizaines écrit-on après avoir ajouté la retenue des unités ?','Complète $307+\\ldots=593$.','La livraison contient dix cartes de plus : calcule $307+296$.']
 else:
  b=blocks[ident];title=re.search(r'^=== (.+)',b,re.M)[1]
  if ident==5009:title='Synthèse - Totaliser les trois écoles'
  en=b.split('Énoncé:')[1].split('Étapes:')[0]
  questions=[re.sub(r'\s+',' ',q).strip() for q in re.findall(r'^\d+\. (.*(?:\n(?!\d+\.|\s*$).*)*)',en,re.M)]
  if len(questions)!=5:raise ValueError((ident,questions))
  if len(nums)==3:questions[4]=f'Les deux dernières quantités réunies valent {missing}. Cette quantité augmente de dix : calcule ${a}+{missing+10}$.'
 diff='easy' if k<=3 else 'hard' if k>=9 else 'medium'
 intro='Les questions 2 et 3 portent sur l’addition de la question 1. Dans les autres questions, lis les nombres écrits avant de calculer.'
 en='<!-- optitab:1 -->\n'+intro+'\n\n[IMAGE_1]\n\n'+'\n'.join(f'{j}. {q}' for j,q in enumerate(questions,1))
 equation='+'.join(map(str,nums))+'='+str(total)
 unit='cartes' if ident=='nouveau-1' else 'feuilles' if ident==5008 else 'élèves' if ident==5009 else ''
 res1=math(equation)+(f' : {total} {unit}.' if unit else '.')
 m1='Aligner les unités à droite, puis réunir chaque colonne avec la retenue qui arrive. Nommer les groupes échangés.'
 short=str(nums[-1]);align=f'Le nombre {short} se place depuis la droite : son dernier chiffre représente les unités. '
 decomp=([f'{total//1000} millier(s)'] if total>=1000 else [])+[f'{total//100%10} centaine(s)',f'{total//10%10} dizaine(s)',f'{total%10} unité(s)']
 detail1=align+'La somme contient '+', '.join(decomp)+'. Les reports conservent la valeur des groupes formés ; ils ne sont pas de nouvelles quantités de l’énoncé. On lit le résultat entier après le dernier échange.'
 err1=('Placer le 7 sous le 2 ferait ajouter sept centaines à la place de sept unités. On place le 7 sous le 4 et on utilise ensuite la dizaine obtenue dans les unités.' if ident==5010 else 'Oublier une ligne ou déplacer un chiffre vers la gauche change la quantité ajoutée. On vérifie les nombres recopiés et on nomme chaque colonne avant de contrôler les sommes.')
 uexpr='+'.join(map(str,u['ds']))+'='+str(u['total'])
 step2=math(uexpr)+f". Le total fait {u['outgoing']} dizaine(s) et {u['digit']} unité(s). On écrit {u['digit']} dans les unités et on reporte {u['outgoing']} dizaine(s)."
 detail2=(f"La quantité reportée représente {u['outgoing']*10} unités ; elle contient {u['outgoing']} dizaine(s). Avec les {u['digit']} unités qui restent, on retrouve les {u['total']} unités réunies. "+math(f"{u['outgoing']*10}+{u['digit']}={u['total']}")+'. Les groupes de dix quittent la colonne des unités et seront comptés dans les dizaines, une seule fois.' if u['outgoing'] else f"Le total reste inférieur à dix. Les {u['digit']} unités restent toutes dans leur colonne ; aucun groupe de dix n’est formé. On ne reporte donc aucune dizaine. Le chiffre {u['digit']} indique les unités de la somme et il sera conservé pendant le calcul des autres colonnes.")
 res2=f"J’écris {u['digit']} unité(s) et je reporte {u['outgoing']} dizaine(s)."
 err2=(f"Reporter seulement une dizaine oublie un groupe de dix : {u['total']} unités contiennent deux dizaines. La taille du report dépend du total de la colonne, pas d’une habitude." if u['outgoing']==2 else 'Inventer une retenue alors que le total reste inférieur à dix augmente la somme d’une dizaine. Le report zéro signifie qu’aucun échange n’est nécessaire.' if not u['outgoing'] else f"Écrire {u['total']} dans la seule colonne des unités occupe plusieurs rangs. Il faut garder {u['digit']} unité(s) et déplacer la dizaine formée vers sa colonne.")
 dexpr='+'.join(map(str,d['ds']+[d['incoming']]))+'='+str(d['total'])
 step3=math(dexpr)+f". On obtient {d['total']} dizaines : {d['outgoing']} centaine(s) et {d['digit']} dizaine(s). Le chiffre à écrire dans les dizaines est {d['digit']}."
 detail3=(f"La retenue venant des unités vaut {d['incoming']} dizaine(s). On l’ajoute aux dizaines des nombres de départ. " if d['incoming'] else 'Les unités n’ont formé aucune dizaine nouvelle. On réunit seulement les dizaines des nombres de départ. ')+(f"La quantité échangée vaut {d['outgoing']} centaine(s), soit {d['outgoing']*10} dizaines. Avec les {d['digit']} dizaines restantes, on retrouve le total de la colonne. "+math(f"{d['outgoing']*10}+{d['digit']}={d['total']}")+'.' if d['outgoing'] else f"Le total des dizaines reste inférieur à dix ; aucune centaine nouvelle n’est formée. On conserve les {d['digit']} dizaines dans leur colonne, puis on passe aux centaines sans nouveau report.")
 res3=f"J’écris {d['digit']} dizaine(s) et je reporte {d['outgoing']} centaine(s)."
 err3=(f"Oublier la retenue de {d['incoming']} dizaine(s) issue des unités retire {d['incoming']*10} unités à la somme. La retenue appartient aux dizaines et doit être ajoutée une seule fois dans cette colonne." if d['incoming'] else 'Ajouter une retenue imaginaire dans les dizaines augmente la somme. Les unités n’avaient formé aucune dizaine nouvelle : on ne rajoute donc rien aux chiffres de cette colonne.')
 points=[a]
 for target in [(a//10+1)*10,*range((a//100+1)*100,total,100),(total//10)*10,total]:
  if points[-1]<target<=total:points.append(target)
 gaps=[y-x for x,y in zip(points,points[1:])]
 step4='On rejoint le total par des ajouts : '+' ; '.join(math(f'{x}+{y-x}={y}') for x,y in zip(points,points[1:]))+'.'
 detail4='Le complément contient tous les morceaux ajoutés pendant le trajet. On les réunit : '+math('+'.join(map(str,gaps))+'='+str(missing))+'. On vérifie l’addition à trou avec cette quantité : '+math(f'{a}+{missing}={total}')+'. '+('Ce complément représente les deux dernières quantités ensemble, et non une seule des deux lignes de l’énoncé.' if len(nums)==3 else 'Le nombre trouvé est la quantité ajoutée ; le total à atteindre reste celui qui figure à droite du signe égal.')
 res4=f'Le nombre manquant est {missing}.'
 err4=(f"Écrire seulement {nums[1]} oublie la troisième quantité. Le complément de {a} au total doit réunir {nums[1]} et {nums[2]}, car ces deux nombres viennent s’ajouter au premier." if len(nums)==3 else f"Écrire {total} dans le trou confond le total et le complément. Le nombre {a} est déjà présent ; il faut seulement ajouter la quantité qui manque pour rejoindre {total}.")
 step5=colcalc(alt)
 detail5=f"Le premier nombre reste {a}. La quantité ajoutée passe de {missing} à {missing+delta}, soit dix "+('de moins' if delta<0 else 'de plus')+f". La somme doit donc changer de la même quantité : "+math(f"{total}{'-' if delta<0 else '+'}10={newtotal}")+'. Cette comparaison contrôle les calculs de colonnes, mais les nombres de la nouvelle addition doivent aussi être correctement alignés.'
 res5=math(f'{a}+{missing+delta}={newtotal}')+'.'
 err5=f"Conserver {total} malgré le changement du nombre ajouté oublie une dizaine. Il faut suivre la nouvelle quantité ; la somme "+('diminue' if delta<0 else 'augmente')+' de dix quand le même départ reçoit dix '+('de moins.' if delta<0 else 'de plus.')
 qs=[('Poser et calculer',m1,colcalc(nums),detail1,res1,err1),('Traiter les unités','Réunir les unités, former les groupes de dix et séparer ce qui reste de ce qui est reporté.',step2,detail2,res2,err2),('Traiter les dizaines','Ajouter les dizaines et la retenue arrivée, puis échanger les groupes de dix dizaines contre des centaines.',step3,detail3,res3,err3),('Trouver le complément','Rejoindre le total depuis le premier nombre par des ajouts, puis réunir tout ce qui a été ajouté.',step4,detail4,res4,err4),('Calculer une somme voisine','Poser les nouveaux nombres, puis contrôler le résultat en comparant la nouvelle quantité ajoutée à l’ancienne.',step5,detail5,res5,err5)]
 t=f'=== {title}\nId: {ident}\nDifficulté: {diff}\n\nÉnoncé:\n{en}\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(head,method,s1,s2,res,err) in enumerate(qs,1):
  t+=f'\n## Question {j} : {head}\n\n::: methode\n{method}\n:::\n\n::: etape Calculer et échanger\n{s1}\n:::\n\n::: etape Vérifier et expliquer\n{s2}\n:::\n'
  if j==1:t+='\n[IMAGE_2]\n'
  t+=f'\n::: resultat\n{res}\n:::\n\n::: attention Erreur fréquente\n{err}\n:::\n'
 t+='\n::: retenir\n- Aligner les rangs et calculer depuis les unités.\n- Nommer chaque report et l’utiliser une seule fois ; garder les zéros nécessaires.\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {q[4]}' for j,q in enumerate(qs,1))+'\n\n===\n';out.append(t)
write('exercices.txt','\n'.join(out));write('exercices_retires.txt','# Aucun exercice retiré.\n')
print('Cours',len((D/'cours_376.txt').read_text(encoding='utf-8')),'caractères ; dix exercices.')
