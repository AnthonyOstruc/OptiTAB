FIGURES={};SPECS={};CURRENT=''
B='otNavy';G='otGreenDark'
def label(x,y,t,c=B,size=11):
 return rf'\node[text={c},font=\otRegular\fontsize{{{size}}}{{{size+2}}}\selectfont,align=center] at ({x:.5f},{y:.5f}) {{{t}}};'
def point(x,y):return rf'\fill[otNavy] ({x:.5f},{y:.5f}) circle (.085);'

def add(name,fn,*args):
 global CURRENT
 CURRENT=name
 FIGURES[name]=r'\begin{tikzpicture}'+fn(*args)+r'\end{tikzpicture}'





def calc(a,op,b):
 return a+b if op=='+' else a-b if op=='−' else a*b

def chain(first,second,heads,unit,cor=False):
 a,op,b=first;mid=calc(a,op,b)
 c,op2,d=second
 end=calc(mid if c is None else c,op2,mid if d is None else d)
 t=label(3.2,1.5,'1. '+heads[0],B,11)
 t+=r'\draw[otNavy,rounded corners=4pt] (0,0) rectangle (6.4,.8);'
 t+=label(3.2,.4,f'{a} {op} {b} = '+(str(mid) if cor else '?'),G if cor else B,13)
 t+=r'\draw[otNavy,->] (3.2,-.2)--(3.2,-.7);'
 t+=label(3.2,-1.2,'2. '+heads[1],B,11)
 t+=r'\draw[otNavy,rounded corners=4pt] (0,-2.8) rectangle (6.4,-2.0);'
 left=str(c) if c is not None else str(mid) if cor else '?'
 right=str(d) if d is not None else str(mid) if cor else '?'
 t+=label(3.2,-2.4,f'{left} {op2} {right} = '+(str(end) if cor else '?'),G if cor else B,13)
 t+=label(3.2,-3.5,'Résultats en '+unit,B,10)
 SPECS[CURRENT]=dict(first=first,second=second,mid=mid,end=end,heads=heads,unit=unit,cor=cor)
 return t

CASES=[((125,'+',38),(None,'−',47),['Après l’apport','Après le prêt'],'livres'),((86,'+',74),(245,'−',None),['Rouges et bleues','Vertes'],'perles'),((43,'−',18),(None,'+',27),['Après la descente','Après la montée'],'voyageurs'),((6,'×',2),(None,'+',5),['Six crayons','Avec le cahier'],'euros'),((7,'×',4),(50,'−',None),['Prix des jeux','Monnaie'],'euros'),((3,'+',2),(None,'×',8),['Pour un enfant','Pour huit enfants'],'euros'),((5,'×',6),(None,'+',9),['Dans les sacs','Avec les isolées'],'balles'),((135,'+',78),(260,'−',None),['Places réservées','Places libres'],'places'),((4,'×',5),(30,'−',None),['Prix des livres','Argent restant'],'euros'),((4,'×',8),(None,'−',11),['Dans les boîtes','Après utilisation'],'craies')]
for name,k in [('c_livres',0),('c_perles',1),('c_crayons',3),('c_fournitures',5),('f_livres',0)]:add(name,chain,*CASES[k],True)
for k,data in enumerate(CASES,1):
 for cor,s in [(False,'en'),(True,'cor')]:add(f'ex{k}_{s}',chain,*data,cor)
