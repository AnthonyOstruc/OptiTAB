"""Calculs en euros : rangs conservés, retenues et échanges contrôlables."""
from pathlib import Path
import json
B='otNavy';G='otGreenDark';XS=[.8,2.1,3.4,5,6.3];WEIGHTS=[10000,1000,100,10,1]
def n(x,y,t,c=B,size=20):return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.5f},{y:.5f}) {{{t}}};'
def line(x,y,a,b,c=B):return rf'\draw[{c},line width=.9pt] ({x:.5f},{y:.5f})--({a:.5f},{b:.5f});'
def rect(x,y,w,h,c=B):return rf'\draw[{c},line width=.8pt] ({x:.5f},{y:.5f}) rectangle ({x+w:.5f},{y+h:.5f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def price(c):return f'{c//100},{c%100:02d} €'
def digits(c):return list(map(int,f'{c:05d}'))
def add_work(values):
 ds=[digits(v) for v in values];carry=0;out=[0]*5;carry_into={}
 for k in range(4,-1,-1):
  total=sum(a[k] for a in ds)+carry;out[k]=total%10;carry=total//10
  if carry and k>0:carry_into[k-1]=carry
 assert not carry
 return out,carry_into
def sub_work(a,b):
 da=digits(a);db=digits(b);working=da[:]
 for k in range(4,-1,-1):
  if working[k]<db[k]:
   j=k-1
   while working[j]==0:j-=1
   working[j]-=1
   for p in range(j+1,k):working[p]=9
   working[k]+=10
 out=[x-y for x,y in zip(working,db)]
 return out,{k:v for k,v in enumerate(working) if v!=da[k]},working
def digitrow(value,y,c=B,all_digits=False):
 L=[];ss=f'{value//100:03d}'+f'{value%100:02d}'
 for k,d in enumerate(ss):
  if not all_digits and k<2 and not ss[:k+1].strip('0'):continue
  L+=[n(XS[k],y,d,c,26)]
 L += [n(4.2,y-.3,',',c,26)]
 return L
def operation(values,op,corr,title,new_rows=()):
 work={}
 if corr:
  if op=='+':out,work=add_work(values);caption='Retenues'
  else:out,work,raw=sub_work(*values);caption='Après échanges'
 L=[n(3.5,7.6 if work else 4.5,title,B,17)]
 header=5.6 if work else 2.5
 L += [n(2.1,header,'euros',B,17),n(5.65,header,'centimes',B,17)]
 if work:
  L += [n(3.5,4,caption,G,15)]
  for k,v in work.items():L += [n(XS[k],2.4,str(v),G,22)]
 for j,v in enumerate(values):
  y=.5-1.8*j;L+=digitrow(v,y,G if j in new_rows and corr else B)
  if j:L+=[n(-.35,y,op,B,26)]
 yy=.5-1.8*(len(values)-1)
 L += [line(-.6,yy-1.05,7,yy-1.05,G if corr else B)]
 if corr:L+=digitrow(sum(values) if op=='+' else values[0]-values[1],yy-2.2,G)
 else:L += [n(3.5,yy-2.2,'? €',B,24)]
 return L
def blank(known,rows,title='À toi de poser le calcul'):
 L=[n(3.5,7.4,title,B,17)]
 for j,word in enumerate(known):
  if len(known)==2:x=1.5+4*j;y=5.6
  else:x=3.5;y=5.8-1.7*j
  L += [n(x,y,word,B,23)]
 offset=0 if len(known)==2 else -3
 L += [n(2.1,3.4+offset,'euros',B,17),n(5.65,3.4+offset,'centimes',B,17)]
 for j in range(rows):
  y=1.5-1.8*j+offset
  for x in XS:L+=[rect(x-.5,y-.55,1,1.1)]
  L += [n(4.2,y-.3,',',B,26)]
 yy=1.5-1.8*(rows-1)+offset
 L += [line(-.6,yy-1.2,7,yy-1.2),n(3.5,yy-2.5,'Résultat à chercher',B,18)]
 return pic(L)
def simple(values,op,c,known,title,new_rows=()):
 return pic(operation(values,op,True,title,new_rows)) if c else blank(known,len(values))
def receipt(c):
 if not c:
  L=[n(3.5,6.6,'Un ticket à contrôler',B,18)]
  for j,t in enumerate(['Jeu : 18,75 €','Album : 9,85 €','Total imprimé : 27,60 €']):
   y=4-2.4*j;L += [rect(-.2,y-.7,7.4,1.4),n(3.5,y,t,B,21)]
  return pic(L)
 L=operation([1875,985],'+',True,'Le total des deux achats')
 L += [n(3.5,-6,'Le ticket a oublié 1 €.',G,21)]
 return pic(L)
def payment(c):
 if not c:
  L=[n(3.5,6,'Deux achats, un billet',B,18)]
  for j,t in enumerate(['Premier objet : 12,45 €','Second objet : 6,80 €','Billet versé : 20 €']):
   y=3.6-2.3*j;L += [rect(-.2,y-.7,7.4,1.4),n(3.5,y,t,B,21)]
  L += [n(3.5,-4.5,'Total et monnaie à chercher',B,18)]
  return pic(L)
 L=operation([1245,680],'+',True,'1. Réunir les deux prix')
 # Même échelle : la deuxième opération commence sous le résultat de la première.
 more=operation([2000,1925],'-',True,'2. Rendre la monnaie')
 L += [r'\begin{scope}[yshift=-16cm]']+more+[r'\end{scope}']
 return pic(L)
def alignment(c):
 return pic(operation([4345,68] if c else [4345,6800],'+',c,'Calcul corrigé' if c else 'Brouillon de Noé à vérifier',new_rows=(1,)))
FIGURES={
 'cours_addition_depart':pic(operation([1275,460],'+',False,'Aligner les mêmes valeurs')),
 'cours_addition_corrige':pic(operation([1275,460],'+',True,'Ajouter les montants')),
 'cours_trois_montants':pic(operation([14300,367,54],'+',False,'Préparer les trois montants')),
 'cours_soustraction_depart':pic(operation([1000,365],'-',False,'Retirer le prix de l’achat')),
 'cours_soustraction_corrige':pic(operation([1000,365],'-',True,'Soustraire après échanges')),
 'cours_verification':pic(operation([635,365],'+',True,'Retrouver le montant de départ')),
 'fiche_addition':pic(operation([1275,460],'+',True,'Une retenue rejoint les euros')),
}
CASES={
4860:('Additionner deux prix',lambda c:simple([456,1530],'+',c,['4,56 €','15,30 €'],'Réunir les deux prix')),
4861:('Ajouter les euros entiers',lambda c:simple([4345,6800],'+',c,['43,45 €','68 €'],'Ajouter les euros entiers',(1,))),
4862:('Ajouter les centimes',lambda c:simple([785,68],'+',c,['7,85 €','68 c'],'Préparer et additionner',(1,))),
4863:('Réunir trois sommes',lambda c:simple([14300,367,54],'+',c,['143 €','3,67 €','54 c'],'Réunir trois montants',(0,2))),
4864:('Calculer une différence',lambda c:simple([7456,1530],'-',c,['74,56 €','15,30 €'],'Trouver l’écart de prix')),
4865:('Échanger un euro',lambda c:simple([7436,1250],'-',c,['74,36 €','12,50 €'],'Échanger puis soustraire')),
4866:('Contrôler un ticket',receipt),
4867:('Vérifier un paiement',payment),
4868:('Réparer un alignement',alignment),
}
for i,(title,fn) in CASES.items():
 for suffix,c in [('enonce',False),('corrige',True)]:FIGURES[f'ex{i}_{suffix}']=fn(c)
M={'cours':{'362':{}},'fiches':{'300':{}},'exercices':{}}
alts=['Addition de douze euros soixante-quinze et quatre euros soixante, sans résultat.','Addition complétée : la retenue d’un euro conduit à dix-sept euros trente-cinq.','Trois montants placés en euros : cent quarante-trois euros, trois euros soixante-sept et cinquante-quatre centimes.','Soustraction de dix euros et trois euros soixante-cinq, à compléter.','Échanges en vert au-dessus des colonnes : le reste est six euros trente-cinq.','Le reste et le prix redonnent dix euros ; addition de vérification en vert.']
for j,name in enumerate(list(FIGURES)[:6],1):M['cours']['362'][str(j)]={'fichier':name+'.png','alt':alts[j-1]}
M['fiches']['300']['1']={'fichier':'fiche_addition.png','alt':alts[1]}
for i,(title,fn) in CASES.items():
 M['exercices'][str(i)]={str(j):{'fichier':f'ex{i}_{s}.png','alt':title+(' : montants donnés ; calcul, placement ou résultat à chercher.' if j==1 else ' : placement, retenues, échanges et résultat complétés en vert.')} for j,s in [(1,'enonce'),(2,'corrige')]}
if __name__ == '__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
def payment2(a,b,billet):
 L=operation([a,b],'+',True,'1. Réunir les deux prix')
 more=operation([billet,a+b],'-',True,'2. Rendre la monnaie')
 L += [r'\begin{scope}[yshift=-16cm]']+more+[r'\end{scope}']
 return pic(L)
FIGURES['cours_preparer'] = pic(operation([2500,345],'+',True,'Ajouter 25 € et 3,45 €',(0,)))
FIGURES['cours_deux_retenues'] = pic(operation([1865,1290],'+',True,'Deux retenues'))
FIGURES['cours_ajout_centimes'] = pic(operation([1240,95],'+',True,'Ajouter 95 c à 12,40 €',(1,)))
FIGURES['cours_rendre20'] = pic(operation([2000,1275],'-',True,'Rendre sur 20 €'))
FIGURES['cours_probleme'] = pic(operation([1550,375],'+',True,'Deux achats'))
FIGURES['fiche_preparer'] = pic(operation([700,85],'+',True,'Ajouter 7 € et 85 c',(0,1)))
FIGURES['fiche_rendre50'] = pic(operation([5000,2345],'-',True,'Rendre sur 50 €'))
FIGURES['fiche_verifier'] = pic(operation([2655,2345],'+',True,'Vérifier par une addition'))
FIGURES['ex4860_q4_corrige'] = pic(operation([1986,275],'+',True,'Ajouter 2,75 €'))
FIGURES['ex4861_q4_corrige'] = pic(operation([2560,900],'+',True,'Ajouter 9 €',(1,)))
FIGURES['ex4862_q4_corrige'] = pic(operation([370,45],'+',True,'Ajouter 45 c',(1,)))
FIGURES['ex4863_q4_corrige'] = pic(operation([2000,525,80],'+',True,'Réunir trois autres sommes',(0,2)))
FIGURES['ex4864_q4_corrige'] = pic(operation([5000,2735],'-',True,'Une autre différence'))
FIGURES['ex4865_q4_corrige'] = pic(operation([3025,860],'-',True,'Échanger puis soustraire'))
FIGURES['ex4866_q4_corrige'] = pic(operation([1265,755],'+',True,'Le vrai total')+[n(3.5,-6,'Le ticket a oublié 1 €.',G,21)])
FIGURES['ex4867_q4_corrige'] = payment2(835,590,2000)
FIGURES['ex4868_q4_corrige'] = pic(operation([1240,7],'+',True,'Calcul corrigé',(1,)))


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
