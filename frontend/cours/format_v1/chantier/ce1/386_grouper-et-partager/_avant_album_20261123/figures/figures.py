FIGURES={};SPECS={};CURRENT=''
B='otNavy';G='otGreenDark'
def label(x,y,t,c=B,size=11):
 return rf'\node[text={c},font=\otRegular\fontsize{{{size}}}{{{size+2}}}\selectfont,align=center] at ({x:.5f},{y:.5f}) {{{t}}};'
def point(x,y):return rf'\fill[otNavy] ({x:.5f},{y:.5f}) circle (.085);'

def add(name,fn,*args):
 global CURRENT
 CURRENT=name
 FIGURES[name]=r'\begin{tikzpicture}'+fn(*args)+r'\end{tikzpicture}'





def grouping(total,fixed,mode,unit,cor=False):
 q,r=divmod(total,fixed);used=q*fixed
 left=fixed if mode=='partage' else q
 right=q if mode=='partage' else fixed
 t=label(3.2,1.1,f'Collection : {total} {unit}',B,12)
 t+=r'\draw[otNavy,rounded corners=3pt] (0,-.4) rectangle (2.8,.7);'
 t+=r'\draw[otNavy,rounded corners=3pt] (3.6,-.4) rectangle (6.4,.7);'
 t+=label(1.4,.15,(str(left) if cor or mode=='partage' else '?')+r'\\groupes',G if cor and mode!='partage' else B,11)
 t+=label(5,.15,(str(right) if cor or mode!='partage' else '?')+r'\\par groupe',G if cor and mode=='partage' else B,11)
 t+=label(3.2,.15,r'$\times$',B,13)
 t+=r'\draw[otNavy,->] (1.4,-.65)--(1.4,-1.2);'
 t+=r'\draw[otNavy,->] (5,-.65)--(5,-1.2);'
 t+=label(3.2,-1.65,'Objets groupés : '+(str(used) if cor else '?'),G if cor else B,11)
 t+=label(3.2,-2.5,'Objets restants : '+(str(r) if cor else '?'),G if cor else B,11)
 t+=label(3.2,-3.3,f'{used} + {r} = {total}' if cor else 'Groupés + restants = collection',G if cor else B,11)
 t+=label(3.2,-4.1,'Organisation, sans échelle',B,9)
 SPECS[CURRENT]=dict(total=total,fixed=fixed,mode=mode,unit=unit,q=q,r=r,used=used,left=left,right=right,cor=cor)
 return t
CASES=[(36,4,'partage','cartes'),(54,6,'groupes','enfants'),(80,10,'partage','perles'),(120,10,'groupes','cartes'),(25,10,'tout','photos'),(41,6,'groupes','œufs'),(150,5,'partage','cartes'),(189,10,'tout','images'),(75,6,'groupes','œufs'),(27,4,'partage','billes')]
for name,k in [('c_partage',0),('c_equipes',1),('c_oeufs',5),('c_photos',4),('f_partage',0)]:add(name,grouping,*CASES[k],True)
for k,data in enumerate(CASES,1):
 for cor,s in [(False,'en'),(True,'cor')]:add(f'ex{k}_{s}',grouping,*data,cor)
