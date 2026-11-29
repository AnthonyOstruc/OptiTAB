from pathlib import Path
D=Path(__file__).resolve().parent;(D/'figures').mkdir(exist_ok=True)
source=(D.parent/'384_comparer-deux-quantites/figures/figures.py').read_text(encoding='utf-8').split('def comparison(')[0]
source+=r'''

def balance(weights,cor=False):
 total=sum(weights);t=''
 t+=r'\draw[otNavy,line width=1pt] (.2,-1.1)--(6.2,-1.1);\draw[otNavy] (3.2,-1.1)--(3.2,1.35);\draw[otNavy,line width=1.2pt] (.8,1.35)--(5.6,1.35);'
 for x in [.8,5.6]:
  t+=rf'\draw[otNavy] ({x},1.35)--({x-.65},.9)--({x-.65},-.45)--({x+.65},-.45)--({x+.65},.9)--({x},1.35);'
 t+=r'\draw[otNavy,fill=otNavy!8] (.4,-.45) rectangle (1.2,.35);'
 for i in range(len(weights)):
  x=5.05+i*.42;t+=rf'\draw[otNavy,fill=otOrange!18] ({x:.3f},-.45) rectangle ({x+.3:.3f},.15);'
 t+=label(.8,2.1,(f'{total} g' if cor else 'Boîte : ? g'),G if cor else B,11)
 t+=label(5.6,2.1,' + '.join(str(v) for v in weights)+' g',B,10)
 t+=label(3.2,-1.85,'Balance réglée, en équilibre',B,11)
 if cor:t+=label(3.2,-2.65,' + '.join(str(v) for v in weights)+f' = {total}',G,11)
 SPECS[CURRENT]=dict(kind='balance',weights=weights,total=total,arms=[2.4,2.4],levels=[1.35,1.35],cor=cor)
 return t

def kilogram(cor=False):
 t=label(3.2,1.2,'Même masse de contenu',B,12)
 t+=r'\draw[otNavy,rounded corners=4pt] (0,0) rectangle (6.4,.7);'
 t+=label(3.2,.35,'1 kg',B,13)+r'\draw[otNavy,->] (3.2,-.2)--(3.2,-.8);'
 t+=label(3.2,-1.3,('1 000' if cor else '?')+' g',G if cor else B,13)
 t+=label(3.2,-2.2,'Le contenu ne change pas',B,10)
 SPECS[CURRENT]=dict(kind='kg',kg=1,grams=1000,cor=cor)
 return t

def groups(cor=False):
 t=label(3.2,2,'1 kg de sucre à reconstituer',B,12)
 for i in range(10):
  x=(i%5)*1.3;y=-(i//5)*1.25
  t+=rf'\draw[otNavy,fill=otNavy!6] ({x}, {y}) rectangle ({x+1.1},{y+.65});'
  t+=label(x+.55,y+.325,'100 g',B,9)
 t+=label(3.2,-2.15,'Masses des contenus, sans emballages',B,10)
 if cor:t+=label(3.2,-3.05,'10 × 100 = 1 000 g',G,12)
 else:t+=label(3.2,-3.05,'Combien de contenus faut-il ?',B,11)
 SPECS[CURRENT]=dict(kind='groups',count=10,unit=100,total=1000,cor=cor)
 return t

def ranking(values,names,cor=False):
 order=sorted(range(len(values)),key=lambda i:values[i]);t=label(3.2,1.1,'Relevé des masses',B,12)
 for i,(v,n) in enumerate(zip(values,names)):
  y=-i*.85;t+=label(1,y,n,B,11)+label(4.4,y,('1 kg' if v==1000 else f'{v} g'),B,11)
 y=-len(values)*.85-.35
 if cor:
  text=' ; '.join(names[i] for i in order) if names[0]=='A' else ' ; '.join('1 kg' if values[i]==1000 else f'{values[i]} g' for i in order)
  t+=label(3.2,y,'Du plus léger au plus lourd',G,10)+label(3.2,y-.8,text,G,11)
 else:t+=label(3.2,y,'Ordre à rechercher',B,11)
 SPECS[CURRENT]=dict(kind='rank',values=values,names=names,order=order,cor=cor)
 return t

def parts(a,b,action='add',cor=False):
 total=a+b if action=='add' else a;first=a if action=='add' else b;second=b if action=='add' else a-b
 W=6.4;X=W*first/total
 t=label(3.2,1.4,('Total : '+(str(total) if cor else '?')+' g') if action=='add' else f'Départ : {total} g',G if cor and action=='add' else B,12)
 t+=rf'\fill[otNavy!8] (0,0) rectangle ({X:.6f},.65);'
 t+=rf'\fill[{"otGreenDark!15" if cor else "otOrange!15"}] ({X:.6f},0) rectangle ({W},.65);'
 t+=rf'\draw[otNavy] (0,0) rectangle ({W},.65);\draw[otNavy] ({X:.6f},0)--({X:.6f},.65);'
 t+=label(X/2,-.55,f'{first} g',B,11)+label((X+W)/2,-.55,(str(second) if cor or action=='add' else '?')+' g',G if cor else B,11)
 t+=label(3.2,-1.45,'Masse initiale et ajout' if action=='add' else 'Masse retirée et masse restante',B,10)
 if cor:t+=label(3.2,-2.3,f'{first} + {second} = {total}',G,11)
 SPECS[CURRENT]=dict(kind='parts',a=a,b=b,action=action,total=total,first=first,second=second,W=W,X=X,cor=cor)
 return t

def complement(have,target,cor=False):
 W=6.4;X=W*have/target;missing=target-have
 t=label(3.2,1.4,'Cible : 1 kg',B,12)
 t+=rf'\fill[otNavy!8] (0,0) rectangle ({X:.6f},.65);\draw[otNavy] (0,0) rectangle ({W},.65);\draw[otNavy] ({X:.6f},0)--({X:.6f},.65);'
 t+=label(X/2,-.55,f'{have} g',B,11)+label((X+W)/2,-.55,(str(missing) if cor else '?')+' g',G if cor else B,11)
 t+=label(3.2,-1.45,'Déjà disponible ; complément à ajouter',B,10)
 if cor:t+=label(3.2,-2.3,f'{have} + {missing} = {target}',G,11)
 SPECS[CURRENT]=dict(kind='complement',have=have,target=target,missing=missing,W=W,X=X,cor=cor)
 return t

def tare(cor=False):
 t=label(3.2,2,'Peser la gomme seule',B,12)
 for x in [1.2,5.2]:
  t+=rf'\draw[otNavy,rounded corners=3pt] ({x-.9},-1) rectangle ({x+.9},0);\draw[otNavy] ({x},0)--({x},.2);\draw[otNavy] ({x-.7},.2)--({x+.7},.2);\draw[otNavy] ({x-.7},.8)--({x-.5},.2)--({x+.5},.2)--({x+.7},.8);'
 t+=r'\draw[otNavy,fill=otOrange!15] (4.9,.2) rectangle (5.5,.55);'
 t+=label(1.2,-.5,'0 g' if cor else '?',G if cor else B,11)+label(5.2,-.5,'g',B,11)
 t+=label(1.2,-1.5,'Récipient vide',B,10)+label(5.2,-1.5,'Gomme ajoutée',B,10)
 t+=label(3.2,-2.35,'Tare avant de poser la gomme' if cor else 'Quelle préparation faut-il faire ?',G if cor else B,11)
 SPECS[CURRENT]=dict(kind='tare',initial=0,cor=cor)
 return t

def sizes(cor=False):
 t=label(3.2,2,'Carton vide et boîte de cailloux',B,11)
 t+=r'\draw[otNavy] (0,0) rectangle (2.6,1.3);\draw[otNavy] (4.7,0) rectangle (5.8,.65);'
 for x,y in [(4.9,.2),(5.2,.35),(5.5,.2)]:t+=rf'\draw[otNavy] ({x},{y}) circle (.1);'
 t+=label(1.3,-.65,'Carton',B,10)+label(5.25,-.65,'Boîte',B,10)
 t+=label(3.2,-1.5,'Objets sans échelle, masses non données',B,10)
 if cor:t+=label(3.2,-2.35,'Vérifier avec une balance',G,12)+label(3.2,-3.2,'Équilibre : mêmes masses',G,11)
 else:t+=label(3.2,-2.35,'La taille suffit-elle pour conclure ?',B,11)
 SPECS[CURRENT]=dict(kind='sizes',mass_known=False,cor=cor)
 return t

def bowl(cor=False):
 t=label(3.2,1.9,'Même bol dans les deux pesées',B,11)
 for x in [1.2,5.2]:t+=rf'\draw[otNavy] ({x-.7},.3)--({x-.5},-.5)--({x+.5},-.5)--({x+.7},.3);'
 for x,y in [(4.9,-.2),(5.2,-.2),(5.5,-.2),(5.1,.05),(5.4,.05)]:t+=rf'\fill[otOrange] ({x},{y}) circle (.045);'
 t+=label(1.2,.9,'Vide',B,11)+label(5.2,.9,'Avec graines',B,11)
 t+=label(1.2,-1.1,'50 g',B,12)+label(5.2,-1.1,'450 g',B,12)
 t+=label(3.2,-2.05,'Graines seules : '+('400' if cor else '?')+' g',G if cor else B,12)
 if cor:t+=label(3.2,-2.9,'450 − 50 = 400',G,11)
 SPECS[CURRENT]=dict(kind='bowl',empty=50,full=450,content=400,cor=cor)
 return t

add('c_balance',balance,[200,100,50],True)
add('c_kilogramme',kilogram,True)
add('c_rangement',ranking,[750,1000,80,500],['A','B','C','D'],True)
add('c_retrait',parts,850,175,'subtract',True)
add('f_balance',balance,[200,100,50],True)
for k,fn,args in [(1,balance,[[500,200,20]]),(2,groups,[]),(3,ranking,[[750,1000,80,500],['A','B','C','D']]),(4,tare,[]),(5,parts,[400,250,'add']),(6,complement,[800,1000]),(7,parts,[850,175,'subtract']),(8,sizes,[]),(9,ranking,[[80,250,1000],['A','B','C']]),(10,bowl,[])]:
 for cor,s in [(False,'en'),(True,'cor')]:add(f'ex{k}_{s}',fn,*args,cor)
'''
(D/'figures/figures.py').write_text(source,encoding='utf-8')
code=(D.parent/'390_longueurs-cm-m-et-km/390_compiler.py').read_text(encoding='utf-8')
code=code.replace('390','391').replace("'391':['c_regle','c_metre','c_comparaison','c_trajet']","'392':['c_balance','c_kilogramme','c_rangement','c_retrait']").replace("'329':['f_regle']","'330':['f_balance']").replace("ids=list(range(5137,5146))+['nouveau-1']","ids=[5146,5147,5148,5149,5150,5151,5152,5153,5154,'nouveau-1']")
a=code.index(' descriptions=');b=code.index(" plan['alt']",a)
code=code[:a]+" descriptions={'balance':'Balance à bras égaux en équilibre ; lire les masses marquées pour trouver la masse de la boîte.','kg':'Un kilogramme à exprimer en grammes, pour un même contenu.','groups':'Dix contenus de cent grammes à comparer avec un kilogramme de sucre, sans emballages.','rank':'Relevé de masses en grammes et kilogrammes ; ordre à rechercher.','parts':'Représentation proportionnelle des masses initiales et des parties ajoutées ou retirées.','complement':'Un kilogramme à atteindre ; masse disponible et complément à rechercher.','tare':'Récipient vide puis récipient avec gomme ; préparer une mesure de la gomme seule.','sizes':'Grand carton vide et petite boîte de cailloux ; masses non données et tailles sans échelle.','bowl':'Le même bol vide et avec graines ; distinguer la masse du contenu et celle du récipient.'}\n"+code[b:]
(D/'391_compiler.py').write_text(code,encoding='utf-8')
for n in ['qa.py','capturer.mjs']:
 code=(D.parent/f'390_longueurs-cm-m-et-km/390_{n}').read_text(encoding='utf-8').replace('390_','391_').replace('c391-','c392-').replace('f329-','f330-')
 (D/f'391_{n}').write_text(code,encoding='utf-8')
print('Figures et outils locaux préparés.')
