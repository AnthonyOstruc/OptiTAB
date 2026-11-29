FIGURES={};SPECS={};CURRENT=''
B='otNavy';G='otGreenDark'
SERIES={'votes':(['Lecture','Dessin','Ballon'],[4,3,6],'Votes pour une activité'),'ajout':(['Lecture','Dessin','Ballon'],[4,5,6],'Après deux votes Dessin')}
def xy(p):return f'({p[0]:.5f},{p[1]:.5f})'
def label(x,y,t,c=B,size=11):return rf'\node[text={c},font=\otRegular\fontsize{{{size}}}{{{size+2}}}\selectfont,align=center] at {xy((x,y))} {{{t}}};'
def add(name,fn,*args):
 global CURRENT
 CURRENT=name;FIGURES[name]=r'\begin{tikzpicture}'+fn(*args)+r'\end{tikzpicture}'
def chart(key,cor=False):
 names,values,title=SERIES[key];xs=[1.2,3.4,5.6];limit=7
 t=r'\begin{scope}[x=.95cm,y=.55cm]'
 t+=label(3.1,9.8,title,B,12)+label(3.1,8.4,'Nombre de votes',B,11)
 for y in range(limit+1):
  t+=rf'\draw[otMuted!30,line width=.4pt] (0,{y})--(6.7,{y});\draw[otNavy] (-.08,{y})--(0,{y});'+label(-.45,y,str(y),B,10)
 t+=r'\draw[->,otNavy] (0,0)--(0,7.6);\draw[otNavy] (0,0)--(6.7,0);'
 for x,n,v in zip(xs,names,values):
  t+=label(x,-1,n,B,11)
  if v:t+=rf'\fill[otNavy!5] ({x-.48},0) rectangle ({x+.48},{v});\draw[otNavy,line width=.9pt] ({x-.48},0) rectangle ({x+.48},{v});'
  if cor:t+=label(x,v+.5,str(v),G,11)
 t+=label(3.1,-2.5,'Une graduation = un vote',G if cor else B,10)+r'\end{scope}'
 SPECS[CURRENT]=dict(type='chart',cor=cor,key=key,names=names,values=values,xs=xs,limit=limit,unit=1,width=.96)
 return t

TABLES={
 'transport':dict(rows=['À pied','À vélo'],columns=['Lundi','Mardi'],values=[[8,10],[5,7]],title='Élèves à pied ou à vélo',target=(1,1)),
 'livres':dict(rows=['BD','Albums'],columns=['Équipe A','Équipe B'],values=[[3,5],[4,2]],title='Livres empruntés par les élèves',target=(0,1))}
def double(key='transport',cor=False,mode='case'):
 data=TABLES[key];xs=[0,2.5];ys=[1,-.5];t=label(0,4.2,data['title'],B,12)
 if cor:
  r,c=data['target'];x=xs[c];y=ys[r]
  t+=rf'\fill[otGreenDark!7] ({x-1.25},{y-.75}) rectangle ({x+1.25},{y+.75});'
 for x in [-3.8,-1.25,1.25,3.8]:t+=rf'\draw[otMuted!50] ({x},-1.25)--({x},3.25);'
 for y in [-1.25,.25,1.75,3.25]:t+=rf'\draw[otMuted!50] (-3.8,{y})--(3.8,{y});'
 t+=label(-2.5,2.5,'Transport' if key=='transport' else 'Livre',B,11)
 for j,n in enumerate(data['columns']):t+=label(xs[j],2.5,n,B,11)
 for i,n in enumerate(data['rows']):
  t+=label(-2.5,ys[i],n,B,11)
  for j,v in enumerate(data['values'][i]):t+=label(xs[j],ys[i],str(v),G if cor and (i,j)==data['target'] else B,11)
 if cor:
  totals=[sum(row[j] for row in data['values']) for j in range(2)]
  t+=label(0,-2.3,(r'Lundi : 13 ; mardi : 17\\Écart des totaux : 4 élèves' if mode=='totals' else r'À vélo mardi : 7 élèves\\Lire la ligne et la colonne') if key=='transport' else r'Équipe A : 7 ; équipe B : 7\\BD : deux élèves de plus en B',G,11)
 else:t+=label(0,-2.5,'Données à lire avec leurs en-têtes',B,11)
 SPECS[CURRENT]=dict(type='double',cor=cor,key=key,rows=data['rows'],columns=data['columns'],values=data['values'],target=data['target'],xs=xs,ys=ys,mode=mode)
 return t
add('c_case',double,'transport',True)
add('c_totaux',double,'transport',True,'totals')
add('c_barres',chart,'votes',True)
add('c_ajout',chart,'ajout',True)
add('f_case',double,'transport',True)
for k in range(1,11):
 for cor,suffix in [(False,'en'),(True,'cor')]:
  if k in [1,2,3,8,9,10]:add(f'ex{k}_{suffix}',double,'livres' if k==10 else 'transport',cor,'totals' if k!=10 else 'case')
  else:add(f'ex{k}_{suffix}',chart,'votes',cor)
