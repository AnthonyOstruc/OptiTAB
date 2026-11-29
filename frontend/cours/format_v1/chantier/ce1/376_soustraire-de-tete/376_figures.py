from pathlib import Path
D=Path(__file__).resolve().parent;(D/'figures').mkdir(exist_ok=True)
base=(D.parent/'374_additionner-avec-une-strategie/figures/figures.py').read_text(encoding='utf-8')
head=base[:base.index('def parts')]
extra=r'''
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
'''
(D/'figures/figures.py').write_text(head+extra,encoding='utf-8')
print('25 figures calculées.')
