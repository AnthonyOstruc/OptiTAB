B='otNavy';G='otGreenDark';FIGURES={};SPECS={};CURRENT=''
def rec(kind,**kw):SPECS[CURRENT]=dict(kind=kind,**kw)
def note(x,y,t,c=B,size=10):return rf'\node[text={c},font=\otRegular\fontsize{{{size}}}{{{size+2}}}\selectfont,align=center] at ({x:.5f},{y:.5f}) {{{t}}};'
def pic(t):return '\\begin{tikzpicture}\n'+t+'\n\\end{tikzpicture}'
def flow(start,steps,cor=False,title='Étapes de calcul'):
 values=[start]
 for n in steps:values.append(values[-1]+n)
 t=note(1.3,1.0,title)
 for j,v in enumerate(values):
  y=-j*1.7;c=G if cor and j else B
  t+=rf'\draw[otNavy,line width=.75pt] (-.85,{y-.35:.5f}) rectangle (.85,{y+.35:.5f});'
  t+=note(0,y,str(v) if cor or j==0 else '?',c,12)
  if j:
   old=-(j-1)*1.7
   t+=rf'\draw[otNavy,line width=.8pt,-{{Stealth[length=2mm]}}] (0,{old-.42:.5f})--(0,{y+.42:.5f});'
   t+=note(1.2,(old+y)/2,('+' if steps[j-1]>0 else '−')+str(abs(steps[j-1])),B,11)
 t+=note(1.1,-len(steps)*1.7-.95,'Chaque flèche indique une opération.',B,9)
 rec('flow',start=start,steps=list(steps),values=values,cor=cor)
 return pic(t)

def roundcut(start,removed):
 kept=10-removed;prefix=start-10
 t=note(2.5,2.25,f'{start} = {prefix} + 10')
 t+=note(2.5,1.5,f'Partie gardée : {prefix}',B,10)
 t+=note(2.5,.8,'Zoom : les dix dernières unités',B,10)
 for j in range(10):
  x=j*.55
  t+=rf'\draw[otNavy,line width=.7pt] ({x-.22:.5f},-.25) rectangle ({x+.22:.5f},.25);'
  if j>=kept:
   t+=rf'\draw[otNavy,line width=.7pt] ({x-.15:.5f},-.15)--({x+.15:.5f},.15);\draw[otNavy,line width=.7pt] ({x-.15:.5f},.15)--({x+.15:.5f},-.15);'
  else:t+=note(x,0,r'$\bullet$',G,11)
 t+=note(2.5,-.9,f'{removed} unités prises ; {kept} unités restantes',B,10)
 t+=note(2.5,-1.7,f'{prefix} + {kept} = {start-removed}',G,11)
 rec('round',start=start,removed=removed,prefix=prefix,kept=kept,slots=10,cor=True)
 return pic(t)
def missing(start,end,cor=False):
 removed=start-end;t=note(1.3,1.2,'Retrouver la quantité retirée')
 for y,v in [(0,start),(-2,end)]:
  t+=rf'\draw[otNavy,line width=.75pt] (-.85,{y-.35:.5f}) rectangle (.85,{y+.35:.5f});'+note(0,y,str(v),B,12)
 t+=r'\draw[otNavy,line width=.8pt,-{Stealth[length=2mm]}] (0,-.43)--(0,-1.57);'
 t+=note(1.1,-1,'−'+str(removed) if cor else '− ?',G if cor else B,11)
 t+=note(1.3,-3,'Départ et reste sont connus.',B,10)
 rec('missing',start=start,end=end,removed=removed,cor=cor)
 return pic(t)
def add(name,fn):
 global CURRENT
 CURRENT=name;FIGURES[name]=fn()
add('c_dizaines',lambda:flow(541,[-20],True))
add('c_franchir',lambda:flow(523,[-3,-4],True))
add('c_neuf',lambda:flow(375,[-10,1],True))
add('c_rond',lambda:roundcut(600,4))
add('f_neuf',lambda:flow(375,[-10,1],True))
for cor in [False,True]:
 suf='cor' if cor else 'en'
 add('ex1_'+suf,lambda cor=cor:flow(541,[-20],cor))
 add('ex2_'+suf,lambda cor=cor:flow(157,[-5],cor))
 add('ex3_'+suf,lambda cor=cor:flow(432,[-2,-5],cor))
 add('ex4_'+suf,lambda cor=cor:flow(450,[-30],cor))
 add('ex5_'+suf,lambda cor=cor:flow(375,[-10,1],cor))
 add('ex6_'+suf,lambda cor=cor:missing(700,695,cor))
 add('ex7_'+suf,lambda cor=cor:flow(402,[-2,-5],cor))
 add('ex8_'+suf,lambda cor=cor:flow(624,[-4,-4],cor))
 add('ex9_'+suf,lambda cor=cor:flow(389,[-10,1],cor))
 add('ex10_'+suf,lambda cor=cor:flow(500,[-7],cor))
