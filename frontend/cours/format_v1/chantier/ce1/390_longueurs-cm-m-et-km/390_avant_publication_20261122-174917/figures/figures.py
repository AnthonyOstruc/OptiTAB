FIGURES={};SPECS={};CURRENT=''
B='otNavy';G='otGreenDark'
def label(x,y,t,c=B,size=11):
 return rf'\node[text={c},font=\otRegular\fontsize{{{size}}}{{{size+2}}}\selectfont,align=center] at ({x:.5f},{y:.5f}) {{{t}}};'
def point(x,y):return rf'\fill[otNavy] ({x:.5f},{y:.5f}) circle (.085);'

def add(name,fn,*args):
 global CURRENT
 CURRENT=name
 FIGURES[name]=r'\begin{tikzpicture}'+fn(*args)+r'\end{tikzpicture}'





def ruler(start,end,task='read',cor=False):
 W=6.4;U=W/10;t=''
 t+=r'\draw[otNavy] (0,0)--(6.4,0);'
 for k in range(11):
  x=k*U;t+=rf'\draw[otNavy] ({x:.6f},0)--({x:.6f},-.18);'+label(x,-.5,str(k),B,9)
 t+=label(3.2,-1.05,'Graduations en centimètres',B,10)
 visible=task!='construct' or cor
 if visible:
  t+=rf'\draw[{G if cor else B},line width=1.2pt] ({start*U:.6f},.8)--({end*U:.6f},.8);'
 for x,name in [(start,'A'),(end,'B')]:
  if name=='B' and not visible:continue
  t+=point(x*U,.8)+label(x*U,1.3,name,G if cor else B,11)
  t+=rf'\draw[otMuted,dashed] ({x*U:.6f},.6)--({x*U:.6f},.1);'
 if cor:
  t+=rf'\draw[otNavy,<->] ({start*U:.6f},2)--({end*U:.6f},2);'
  t+=label((start+end)*U/2,2.55,f'{end-start} cm',G,12)
 else:t+=label(3.2,2.3,'Tracer le segment demandé' if task=='construct' else 'Longueur du segment à trouver',B,11)
 t+=label(3.2,-1.8,'Lire les repères, sans mesurer l’écran',B,9)
 SPECS[CURRENT]=dict(kind='ruler',start=start,end=end,length=end-start,U=U,cor=cor,task=task,visible=visible,ticks=[k*U for k in range(11)])
 return t

def convert(m,cm,cor=False):
 total=m*100+cm;given=f'{m} m'+(f' et {cm} cm' if cm else '')
 t=label(3.2,1.3,given,B,13)
 t+=r'\draw[otNavy,rounded corners=4pt] (0,0) rectangle (6.4,.7);'
 t+=label(3.2,.35,'Même longueur',B,11)
 t+=r'\draw[otNavy,->] (3.2,-.2)--(3.2,-.8);'
 t+=label(3.2,-1.35,(str(total) if cor else '?')+' cm',G if cor else B,13)
 if cor:t+=label(3.2,-2.25,f'{m} × 100 + {cm} = {total}',G,11)
 SPECS[CURRENT]=dict(kind='convert',m=m,cm=cm,total=total,cor=cor)
 return t

def compare(small,large,cor=False):
 W=6.4;L=W*small/large;gap=large-small
 t=label(3.2,1.2,'A : '+(f'{large} cm' if cor else '1 m et 8 cm'),G if cor else B,11)
 t+=rf'\draw[otNavy] (0,0) rectangle ({W},.5);'
 t+=label(3.2,-.65,f'B : {small} cm',B,11)
 t+=rf'\draw[otNavy] (0,-1.8) rectangle ({L:.6f},-1.3);'
 t+=rf'\draw[otMuted,dashed] ({L:.6f},-1.8)--({L:.6f},.5);'
 t+=label(3.2,-2.5,'Écart : '+(str(gap) if cor else '?')+' cm',G if cor else B,12)
 t+=label(3.2,-3.3,'Même échelle, débuts alignés',B,10)
 SPECS[CURRENT]=dict(kind='compare',small=small,large=large,gap=gap,W=W,L=L,cor=cor)
 return t

def cut(total,removed,cor=False):
 W=6.4;X=W*removed/total;rest=total-removed
 t=label(3.2,1.4,f'Au départ : {total} cm',B,12)
 t+=rf'\fill[otOrange!20] (0,0) rectangle ({X:.6f},.6);'
 if cor:t+=rf'\fill[otGreenDark!18] ({X:.6f},0) rectangle ({W},.6);'
 t+=rf'\draw[otNavy] (0,0) rectangle ({W},.6);\draw[otNavy] ({X:.6f},0)--({X:.6f},.6);'
 t+=label(X/2,-.6,f'{removed} cm',B,10)+label((X+W)/2,-.6,(str(rest) if cor else '?')+' cm',G if cor else B,11)
 t+=label(3.2,-1.5,'Morceau coupé et longueur restante',B,10)
 if cor:t+=label(3.2,-2.35,f'{removed} + {rest} = {total}',G,12)
 SPECS[CURRENT]=dict(kind='cut',total=total,removed=removed,rest=rest,W=W,X=X,cor=cor)
 return t

def route(a,b,cor=False):
 W=6.4;X=W*a/(a+b);positions=[0,X,W];t=''
 for x,name in zip(positions,['École','Mairie','Piscine']):t+=point(x,0)+label(x,.65,name,B,10)
 for x1,x2,n in [(0,X,a),(X,W,b)]:
  t+=rf'\draw[otNavy,->] ({x1+.12:.6f},0)--({x2-.12:.6f},0);'+label((x1+x2)/2,-.65,f'{n} m',B,11)
 t+=label(3.2,-1.6,'Total : '+(str(a+b) if cor else '?')+' m',G if cor else B,12)
 if cor:t+=label(3.2,-2.5,f'Pour atteindre 1 km : {1000-a-b} m',G,10)
 t+=label(3.2,-3.3 if cor else -2.4,'Trajet choisi par la mairie',B,10)
 SPECS[CURRENT]=dict(kind='route',a=a,b=b,total=a+b,missing=1000-a-b,W=W,X=X,cor=cor)
 return t

def interval(cor=False):
 lo=6;hi=7;example=6.5;U=.8;t=r'\draw[otNavy] (0,0)--(6.4,0);'
 for k in range(9):
  x=k*U;t+=rf'\draw[otNavy] ({x},0)--({x},-.18);'+label(x,-.5,str(k),B,9)
 t+=rf'\draw[{G if cor else B},line width=1.2pt] (0,.85)--({example*U},.85);'
 t+=point(0,.85)+point(example*U,.85)
 t+=rf'\draw[otMuted,dashed] ({lo*U},-.15)--({lo*U},1.25);\draw[otMuted,dashed] ({hi*U},-.15)--({hi*U},1.25);'
 t+=label(3.2,1.9,'Un exemple entre 6 cm et 7 cm',G if cor else B,10)
 t+=label(3.2,-1.15,'Graduations en centimètres',B,10)
 t+=label(3.2,-2.0,'Aucune mesure exacte supplémentaire',B,9)
 SPECS[CURRENT]=dict(kind='interval',lo=lo,hi=hi,example=example,U=U,cor=cor)
 return t

def units(cor=False):
 t=r'\draw[otNavy] (0,0) rectangle (1.2,1.7);\draw[otNavy] (.1,.1)--(1.1,.1);'
 t+=r'\draw[otNavy] (2.5,0) rectangle (3.7,2.6);\fill[otNavy] (3.45,1.2) circle (.04);'
 t+=r'\draw[otNavy,->] (4.8,.2)--(5.2,1.1)--(5.7,.7)--(6.4,1.8);'
 for x,name,unit in [(.6,'Livre','cm'),(3.1,'Porte','m'),(5.6,'Deux villes','km')]:
  t+=label(x,-.65,name,B,10)+label(x,-1.45,unit if cor else '?',G if cor else B,12)
 t+=label(3.2,-2.3,'Objets schématiques, sans échelle',B,9)
 SPECS[CURRENT]=dict(kind='units',units=['cm','m','km'],cor=cor)
 return t

add('c_regle',ruler,1,8,'read',True)
add('c_metre',convert,1,0,True)
add('c_comparaison',compare,98,108,True)
add('c_trajet',route,450,350,True)
add('f_regle',ruler,1,8,'read',True)
for k,fn,args in [(1,ruler,[1,8,'read']),(2,convert,[2,0]),(3,ruler,[0,8,'construct']),(4,convert,[3,5]),(5,compare,[98,108]),(6,interval,[]),(7,cut,[136,48]),(8,route,[450,350]),(9,units,[])]:
 for cor,s in [(False,'en'),(True,'cor')]:add(f'ex{k}_{s}',fn,*args,cor)
add('ex10_en',ruler,2,9,'read',False)
add('ex10_cor',cut,125,7,True)
