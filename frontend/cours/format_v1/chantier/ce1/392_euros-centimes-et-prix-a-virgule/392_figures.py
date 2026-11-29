from pathlib import Path
D=Path(__file__).resolve().parent;(D/'figures').mkdir(exist_ok=True)
source=(D.parent/'384_comparer-deux-quantites/figures/figures.py').read_text(encoding='utf-8').split('def comparison(')[0]
source+=r'''

def euros(cents):return str(cents//100)+','+str(cents%100).zfill(2)+' €'

def coins(values,cor=False):
 W=6.4;dx=W/len(values);t=''
 for i,v in enumerate(values):
  x=(i+.5)*dx;txt=f'{v//100} €' if v>=100 else f'{v} c'
  t+=rf'\draw[otNavy,fill=otNavy!5] ({x:.5f},0) circle (.53);'+label(x,0,txt,B,10)
 t+=label(3.2,-1.1,'Pièces schématiques, sans échelle',B,10)
 t+=label(3.2,1.2,'Lire les valeurs des pièces',B,12)
 t+=label(3.2,-2,('Total : '+euros(sum(values))) if cor else 'Valeur totale à rechercher',G if cor else B,12)
 if cor:t+=label(3.2,-2.85,f'{sum(values)} centimes',G,11)
 SPECS[CURRENT]=dict(kind='coins',values=values,total=sum(values),dx=dx,radius=.53,cor=cor)
 return t

def convert(cents,cor=False):
 euros_entiers,rest=divmod(cents,100)
 t=label(3.2,1.4,euros(cents),B,14)
 t+=r'\draw[otNavy,->] (3.2,.8)--(3.2,.25);'
 t+=label(3.2,-.35,(str(cents) if cor else '?')+' centimes',G if cor else B,13)
 t+=label(3.2,-1.3,f'{euros_entiers} euros entiers et {rest} centimes',B,11)
 if cor:t+=label(3.2,-2.2,f'{euros_entiers*100} + {rest} = {cents}',G,11)
 SPECS[CURRENT]=dict(kind='convert',cents=cents,euros=euros_entiers,rest=rest,cor=cor)
 return t

def places(cor=False):
 t=label(3.2,2,'Deux prix différents',B,12)
 for i,(cents,rest) in enumerate([(405,5),(450,50)]):
  y=.6-i*1.5
  t+=label(1.2,y,euros(cents) if cor else '? €',G if cor else B,13)+label(4.8,y,f'4 € et {rest} c',B,11)
 t+=label(3.2,-2.25,('4,50 € est plus grand' if cor else 'Quel prix est le plus grand ?'),G if cor else B,11)
 if cor:t+=label(3.2,-3.15,'50 − 5 = 45 centimes',G,11)
 SPECS[CURRENT]=dict(kind='places',values=[405,450],rests=[5,50],difference=45,cor=cor)
 return t

def rank(cor=False):
 values=[250,205,190,200];order=sorted(values);t=label(3.2,1.5,'Quatre étiquettes',B,12)
 for i,v in enumerate(values):t+=label(3.2,.5-i*.8,euros(v),B,13)
 t+=label(3.2,-3.1,'Ordre croissant',G if cor else B,11)
 if cor:
  t+=label(3.2,-4,'1,90 € ; 2,00 €',G,12)+label(3.2,-4.8,'2,05 € ; 2,50 €',G,12)
 else:t+=label(3.2,-4,'À construire',B,12)
 SPECS[CURRENT]=dict(kind='rank',values=values,order=order,cor=cor)
 return t

def composition(cor=False):
 sets=[[50,20,10],[20,20,20,20]];t=label(3.2,2,'Deux façons de constituer une somme',B,11)
 for row,vals in enumerate(sets):
  if row==1 and not cor:
   t+=label(3.2,-1.1,'Autre composition à construire',B,11)
   continue
  y=.6-row*1.7;dx=6.4/len(vals)
  for i,v in enumerate(vals):
   x=(i+.5)*dx;t+=rf'\draw[otNavy,fill=otNavy!5] ({x:.5f},{y:.5f}) circle (.5);'+label(x,y,f'{v} c',B,10)
 t+=label(3.2,-2.4,'Pièces schématiques, sans échelle',B,10)
 t+=label(3.2,-3.3,'80 c dans chaque ligne' if cor else 'Comparer les valeurs des deux lignes',G if cor else B,11)
 SPECS[CURRENT]=dict(kind='composition',sets=sets,totals=[sum(x) for x in sets],cor=cor)
 return t

def purchase(prices,payment=None,cor=False):
 total=sum(prices);change=payment-total if payment is not None else None;t=''
 if len(prices)==1:
  t+=label(3.2,2.4,'Prix : '+euros(prices[0]),B,12)
 else:
  for i,p in enumerate(prices):t+=label(3.2,3-i*.8,'Achat '+str(i+1)+' : '+euros(p),B,11)
 if payment is None:
  W=6.4;X=W*prices[0]/total
  t+=rf'\fill[otNavy!8] (0,0) rectangle ({X:.6f},.6);\draw[otNavy] (0,0) rectangle ({W},.6);\draw[otNavy] ({X:.6f},0)--({X:.6f},.6);'
  t+=label(3.2,-.7,'Total : '+(euros(total) if cor else '?'),G if cor else B,12)
  if cor:t+=label(3.2,-1.55,' + '.join(str(p) for p in prices)+f' = {total} c',G,11)
 else:
  W=6.4;X=W*total/payment
  t+=label(3.2,1.35,'Paiement : '+euros(payment),B,12)
  t+=rf'\fill[otNavy!8] (0,0) rectangle ({X:.6f},.6);\draw[otNavy] (0,0) rectangle ({W},.6);\draw[otNavy] ({X:.6f},0)--({X:.6f},.6);'
  t+=label(X/2,-.65,'Prix : '+(euros(total) if cor else ('?' if len(prices)>1 else euros(total))),G if cor and len(prices)>1 else B,10)
  t+=label((X+W)/2,-.65,'Rendu : '+(euros(change) if cor else '?'),G if cor else B,10)
  if cor:t+=label(3.2,-1.6,f'{total} + {change} = {payment} c',G,11)
 t+=label(3.2,-2.55,'Les bandes représentent des valeurs',B,10)
 SPECS[CURRENT]=dict(kind='purchase',prices=prices,total=total,payment=payment,change=change,W=W,X=X,cor=cor)
 return t

def units(cor=False):
 t=label(3.2,2,'Comparer les montants complets',B,12)
 t+=label(1.2,.7,'12 €',B,14)+label(5.2,.7,'60 c',B,14)
 t+=label(3.2,-.5,'Référence : 1 € vaut 100 c' if cor else 'Un euro : combien de centimes ?',B,11)
 t+=label(3.2,-1.6,'60 c : moins de 1 €' if cor else '60 c forment-ils un euro ?',G if cor else B,11)
 if cor:t+=label(3.2,-2.6,'12 € est le montant le plus grand',G,11)
 SPECS[CURRENT]=dict(kind='units',euros=12,cents=60,reference=100,cor=cor)
 return t

add('c_pieces',coins,[200,20,10,5],True)
add('c_places',places,True)
add('c_compositions',composition,True)
add('c_monnaie',purchase,[380],500,True)
add('f_places',places,True)
for k,fn,args in [(1,coins,[[100,50,10,5]]),(2,convert,[240]),(3,places,[]),(4,rank,[]),(5,composition,[]),(6,purchase,[[125,75],None]),(7,purchase,[[380],500]),(8,purchase,[[245,135],500]),(9,units,[]),(10,purchase,[[205,95],500])]:
 for cor,s in [(False,'en'),(True,'cor')]:add(f'ex{k}_{s}',fn,*args,cor)
'''
(D/'figures/figures.py').write_text(source,encoding='utf-8')
code=(D.parent/'391_masses-grammes-et-kilogrammes/391_compiler.py').read_text(encoding='utf-8').replace('391','392')
code=code.replace("'392':['c_balance','c_kilogramme','c_rangement','c_retrait']","'393':['c_pieces','c_places','c_compositions','c_monnaie']").replace("'330':['f_balance']","'331':['f_places']").replace("ids=[5146,5147,5148,5149,5150,5151,5152,5153,5154,'nouveau-1']","ids=[5155,5156,5157,5158,5159,5160,5161,5162,5163,'nouveau-1']")
a=code.index(' descriptions=');b=code.index(" plan['alt']",a)
code=code[:a]+" descriptions={'coins':'Pièces schématiques sans échelle ; lire chaque valeur pour rechercher la somme.','convert':'Prix en euros à exprimer en centimes ; euros entiers et centimes restants.','places':'Quatre euros cinq centimes et quatre euros cinquante centimes : deux écritures distinctes.','rank':'Quatre prix à ranger dans l’ordre croissant de leur valeur.','composition':'Deux compositions de pièces en centimes ; comparer leurs valeurs et leurs nombres de pièces.','purchase':'Prix des achats et paiement éventuel ; rechercher le total ou la monnaie rendue. Les bandes représentent des valeurs.','units':'Douze euros et soixante centimes à comparer avec la référence d’un euro.'}\n"+code[b:]
(D/'392_compiler.py').write_text(code,encoding='utf-8')
for n in ['qa.py','capturer.mjs']:
 code=(D.parent/f'391_masses-grammes-et-kilogrammes/391_{n}').read_text(encoding='utf-8').replace('391_','392_').replace('c392-','c393-').replace('f330-','f331-')
 (D/f'392_{n}').write_text(code,encoding='utf-8')
print('25 figures et outils locaux préparés.')
