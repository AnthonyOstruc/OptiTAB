FIGURES={};SPECS={};CURRENT=''
B='otNavy';G='otGreenDark'
def label(x,y,t,c=B,size=11):
 return rf'\node[text={c},font=\otRegular\fontsize{{{size}}}{{{size+2}}}\selectfont,align=center] at ({x:.5f},{y:.5f}) {{{t}}};'
def point(x,y):return rf'\fill[otNavy] ({x:.5f},{y:.5f}) circle (.085);'

def add(name,fn,*args):
 global CURRENT
 CURRENT=name
 FIGURES[name]=r'\begin{tikzpicture}'+fn(*args)+r'\end{tikzpicture}'





NAMES={2:'demi',3:'tiers',4:'quart',5:'cinquième',6:'sixième',8:'huitième',10:'dixième'}
def band(n,kind='read',cor=False):
 W=6.4;H=.8;boundaries=[W*j/n for j in range(n+1)]
 segments=cor or kind not in ['half','unequal']
 colored=cor or kind=='read'
 widths=[W/n]*n
 if kind=='unequal' and not cor:widths=[W*j/10 for j in [1,2,3,4]];boundaries=[0]+[sum(widths[:j]) for j in range(1,5)];segments=True
 t=label(W/2,1.5,'La bande entière = le tout',B,11)
 if colored:t+=rf'\fill[{G if cor else "otOrange"}!20] (0,0) rectangle ({W/n:.6f},{H});'
 t+=rf'\draw[otNavy] (0,0) rectangle ({W},{H});'
 if segments:
  for x in boundaries[1:-1]:t+=rf'\draw[otNavy] ({x:.6f},0)--({x:.6f},{H});'
 if cor:
  t+=label(W/2,-.7,rf'$\frac{{1}}{{{n}}}$ : un '+NAMES[n],G,13)
  t+=label(W/2,-1.5,f'{n} parts égales, une choisie',G,10)
 else:
  text='Morceaux de tailles différentes' if kind=='unequal' else 'Bande à partager et à colorier' if kind=='half' else 'Une part coloriée à nommer' if colored else 'Bande à colorier selon la consigne'
  t+=label(W/2,-.7,text,B,10)
 SPECS[CURRENT]=dict(n=n,kind=kind,cor=cor,W=W,H=H,boundaries=boundaries,widths=widths,segments=segments,colored=colored)
 return t

def unequal_course():
 W=6.4;H=.8;t=label(3.2,1.4,'Quatre morceaux inégaux',B,11)
 for offset,equal in [(0,False),(-2.4,True)]:
  if equal:t+=rf'\fill[otGreenDark!20] (0,{offset}) rectangle (1.6,{offset+H});'
  t+=rf'\draw[otNavy] (0,{offset}) rectangle ({W},{offset+H});'
  bounds=[W*j/4 for j in range(5)] if equal else [0,.64,1.92,3.84,6.4]
  for x in bounds[1:-1]:t+=rf'\draw[otNavy] ({x},{offset})--({x},{offset+H});'
 t+=label(3.2,-1.0,'Nouvelle bande : quatre parts égales',G,10)
 t+=label(3.2,-3.1,r'Une part choisie : $\frac{1}{4}$',G,12)
 SPECS[CURRENT]=dict(kind='comparison',W=W,H=H,bad=[.64,1.28,1.92,2.56],good=[1.6]*4,cor=True)
 return t

def glasses(cor=False):
 count=4;cw=1.;ch=1.5;lh=.8;t=label(3.2,2.3,'Tout : contenu initial de la bouteille',B,10)
 t+=label(3.2,1.8,'Quatre verres identiques',B,10)
 for j in range(count):
  x=.3+j*1.6
  if cor:t+=rf'\fill[otGreenDark!20] ({x},0) rectangle ({x+cw},{lh});'
  t+=rf'\draw[otNavy] ({x},{ch})--({x},0)--({x+cw},0)--({x+cw},{ch});'
  if cor:t+=label(x+cw/2,-.55,r'$\frac{1}{4}$',G,12)
 t+=label(3.2,-1.3,'Même quantité dans chaque verre' if cor else 'Avant le partage équitable',G if cor else B,10)
 if cor:t+=label(3.2,-2.1,'Les quatre parts donnent le tout',G,10)
 t+=label(3.2,-2.9 if cor else -2.1,'Verres de section constante',B,9)
 SPECS[CURRENT]=dict(kind='glasses',count=count,cw=cw,ch=ch,lh=lh,cor=cor,volumes=[cw*lh]*count,total=count*cw*lh)
 return t

def disk(cor=False):
 R=1.3;n=4;t=label(0,2.0,'Le disque entier = le tout',B,11)
 t+=rf'\fill[{G if cor else "otOrange"}!20] (0,0)--({R},0) arc (0:90:{R})--cycle;'
 t+=rf'\draw[otNavy] (0,0) circle ({R});'
 for angle in [0,90,180,270]:t+=rf'\draw[otNavy] (0,0)--({angle}:{R});'
 t+=label(0,-2.0,r'$\frac{1}{4}$ : un quart' if cor else 'Une part coloriée à nommer',G if cor else B,12 if cor else 10)
 SPECS[CURRENT]=dict(kind='disk',R=R,n=n,angle=360/n,colored=1,cor=cor)
 return t

add('c_inegal',unequal_course)
add('c_demi',band,2,'half',True)
add('c_cinquieme',band,5,'read',True)
add('c_verres',glasses,True)
add('f_cinquieme',band,5,'read',True)
CASES=[(5,'read'),(2,'half'),(3,'color'),(5,'read'),(10,'read'),(6,'read'),(4,'unequal'),(4,'glasses'),(8,'color'),(4,'disk')]
for k,(n,kind) in enumerate(CASES,1):
 for cor,s in [(False,'en'),(True,'cor')]:
  if kind=='glasses':add(f'ex{k}_{s}',glasses,cor)
  elif kind=='disk':add(f'ex{k}_{s}',disk,cor)
  else:add(f'ex{k}_{s}',band,n,kind,cor)
