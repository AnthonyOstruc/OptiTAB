FIGURES={};SPECS={};CURRENT=''
B='otNavy';G='otGreenDark'
def label(x,y,t,c=B,size=11):
 return rf'\node[text={c},font=\otRegular\fontsize{{{size}}}{{{size+2}}}\selectfont,align=center] at ({x:.5f},{y:.5f}) {{{t}}};'
def point(x,y):return rf'\fill[otNavy] ({x:.5f},{y:.5f}) circle (.085);'

def add(name,fn,*args):
 global CURRENT
 CURRENT=name
 FIGURES[name]=r'\begin{tikzpicture}'+fn(*args)+r'\end{tikzpicture}'


def bars(n,kind,parts,cor=False):
 total=n*2 if kind=='double' else n
 h=total//2
 t=label(3.2,1.35,('Réunir deux parts égales' if kind=='double' else 'Partager en deux parts égales'),B,11)
 t+=r'\draw[otNavy,rounded corners=2pt] (0,0) rectangle (6.4,.5);'
 t+=label(3.2,.8,('Total : '+str(total)) if cor or kind=='half' else 'Total : ?',G if cor else B,11)
 for j in range(2):
  x=j*3.2
  t+=rf'\draw[otNavy,rounded corners=2pt] ({x},-.85) rectangle ({x+3.2},-.35);'
  t+=label(x+1.6,-1.25,str(h) if cor or kind=='double' else '?',G if cor else B,12)
 if cor:t+=label(3.2,-2.0,f'{h} + {h} = {total}',G,12)
 else:t+=label(3.2,-2.0,'Quantités à vérifier',B,10)
 if parts:
  t+=label(3.2,-2.8,'Décomposer : '+' + '.join(map(str,parts)),B,10)
  if cor:
   vals=[p*2 if kind=='double' else p//2 for p in parts]
   t+=label(3.2,-3.5,('Doubles : ' if kind=='double' else 'Moitiés : ')+' ; '.join(map(str,vals)),G,10)
 SPECS[CURRENT]=dict(kind=kind,n=n,total=total,h=h,parts=parts,cor=cor,whole=(0,0,6.4,.5),halves=[(0,-.85,3.2,-.35),(3.2,-.85,6.4,-.35)])
 return t

def twentyfive(cor=False):
 t=label(2.4,1.,'De 25 en 25',B,12)
 for j in range(4):
  x=j*1.6
  t+=rf'\draw[otNavy] ({x-.55},-.3) rectangle ({x+.55},.3);'
  t+=label(x,0,'25',B,11)
  if cor:t+=label(x,-1.0,str((j+1)*25),G,11)
 t+=label(2.4,-1.8,'Totaux successifs' if cor else 'Totaux successifs à chercher',G if cor else B,10)
 SPECS[CURRENT]=dict(kind='groups',size=25,groups=4,totals=[25,50,75,100],cor=cor)
 return t

add('c_double',bars,25,'double',[20,5],True)
add('c_moitie',bars,26,'half',[20,6],True)
add('c_decomposer',bars,470,'half',[400,70],True)
add('c_vingtcinq',twentyfive,True)
add('f_decomposer',bars,470,'half',[400,70],True)
for k,n,kind,parts in [(1,12,'double',[10,2]),(2,560,'half',[500,60]),(3,26,'half',[20,6]),(4,150,'double',[100,50]),(5,300,'half',[200,100]),(7,135,'double',[100,30,5]),(8,486,'half',[400,80,6]),(9,738,'half',[600,120,18]),(10,470,'half',[400,70])]:
 for cor,s in [(False,'en'),(True,'cor')]:add(f'ex{k}_{s}',bars,n,kind,parts,cor)
for cor,s in [(False,'en'),(True,'cor')]:add(f'ex6_{s}',twentyfive,cor)
