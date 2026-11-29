FIGURES={};SPECS={};CURRENT=''
B='otNavy';G='otGreenDark'
def label(x,y,t,c=B,size=11):
 return rf'\node[text={c},font=\otRegular\fontsize{{{size}}}{{{size+2}}}\selectfont,align=center] at ({x:.5f},{y:.5f}) {{{t}}};'
def point(x,y):return rf'\fill[otNavy] ({x:.5f},{y:.5f}) circle (.085);'

def add(name,fn,*args):
 global CURRENT
 CURRENT=name
 FIGURES[name]=r'\begin{tikzpicture}'+fn(*args)+r'\end{tikzpicture}'

def ranks(n,cor=False):
 c,d=divmod(n,10);total=n*10
 t=label(2,1.4,f'{n} × 10 : lire les rangs')
 for k,head in enumerate(['Centaines','Dizaines','Unités']):t+=label(k*2,0.5,head,B,10)
 for k,val in enumerate(['',str(c),str(d)]):
  t+=label(k*2,-.2,val,B,14)
 for k,val in enumerate([str(c),str(d),'0']):
  t+=label(k*2,-2.0,val if cor else '?',G if cor else B,14)
 t+=r'\draw[otNavy,->] (2,-.6)--(0,-1.6);\draw[otNavy,->] (4,-.6)--(2,-1.6);'
 t+=label(2,-2.9,f'{n} dizaines = {total} unités' if cor else 'Rangs et total à compléter',G if cor else B,10)
 SPECS[CURRENT]=dict(kind='ranks',n=n,total=total,c=c,d=d,cor=cor)
 return t

def split(a,b,cor=False):
 r=a-10;t='';coords=[]
 # Une colonne par groupe ; deux bandes conservent tous les points.
 for band,count in enumerate([10,r]):
  top=-band*(b*.34+1.45)
  t+=label(1.8,top+.55,f'{count} groupes de {b}',B,10)
  for j in range(count):
   for k in range(b):
    x=j*.4;y=top-k*.34;coords.append((x,y));t+=point(x,y)
  bottom=top-(b-1)*.34-.65
  t+=label(1.8,bottom,f'{count} × {b} = {count*b}' if cor else f'{count} × {b} = ?',G if cor else B,10)
 t+=label(1.8,bottom-.85,f'{10*b} + {r*b} = {a*b}' if cor else 'Réunir les deux parties',G if cor else B,11)
 SPECS[CURRENT]=dict(kind='split',a=a,b=b,r=r,coords=coords,cor=cor,total=a*b)
 return t

add('c_rangs',ranks,37,True)
add('c_dizaines',ranks,45,True)
add('c_parties',split,13,4,True)
add('c_crayons',split,14,8,True)
add('f_parties',split,13,4,True)
for k,n in [(1,37),(2,24),(6,45),(7,25)]:
 for cor,s in [(False,'en'),(True,'cor')]:add(f'ex{k}_{s}',ranks,n,cor)
for k,a,b in [(3,13,4),(4,18,5),(5,15,7),(8,14,8),(9,17,3),(10,12,6)]:
 for cor,s in [(False,'en'),(True,'cor')]:add(f'ex{k}_{s}',split,a,b,cor)
