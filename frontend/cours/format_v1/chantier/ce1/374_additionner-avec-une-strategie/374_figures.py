from pathlib import Path
D=Path(__file__).resolve().parent;(D/'figures').mkdir(exist_ok=True)
(D/'figures/figures.py').write_text(r'''B='otNavy';G='otGreenDark';FIGURES={};SPECS={};CURRENT=''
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
def parts(a,b,cor=False):
 total=a+b;scale=7/total;cut=a*scale
 t=note(3.5,1.6,'Réunir deux quantités')
 # Les longueurs sont calculées proportionnellement aux quantités.
 t+=rf'\draw[otNavy,line width=.8pt] (0,0) rectangle (7,.6);\draw[otNavy,line width=.8pt] ({cut:.6f},0)--({cut:.6f},.6);'
 for center,value,y in [(cut/2,a,-.65),((cut+7)/2,b,1.05)]:
  end=.68 if y>0 else -.08
  t+=rf'\draw[otNavy,line width=.6pt] ({center:.6f},{end:.5f})--({center:.6f},{y+(.25 if y<0 else -.25):.5f});'
  t+=note(center,y,str(value),B,11)
 t+=rf'\draw[otNavy,line width=.6pt] (0,-1.2)--(0,-1.45)--(7,-1.45)--(7,-1.2);'
 t+=note(3.5,-2,'Total : '+(str(total) if cor else '?'),G if cor else B,11)
 rec('parts',a=a,b=b,total=total,scale=scale,cut=cut,cor=cor)
 return pic(t)
def complement(start,mid,end,cor=False):
 vals=[start,mid,end];scale=7/(end-start);xmid=(mid-start)*scale
 t=note(3.5,1.8,'Rejoindre le total')
 t+=rf'\draw[otNavy,line width=.8pt,-{{Stealth[length=2mm]}}] (-.3,0)--(7.45,0);'
 for j,v in enumerate(vals):
  x=(v-start)*scale
  t+=rf'\draw[otNavy,line width=.7pt] ({x:.6f},-.12)--({x:.6f},.12);'
  t+=note(x,-.5 if j!=1 else -.95,str(v),G if cor and j==1 else B,10)
 for x1,x2,n in [(0,xmid,mid-start),(xmid,7,end-mid)]:
  t+=rf'\draw[otNavy,line width=.7pt,-{{Stealth[length=1.6mm]}}] ({x1:.6f},.2) .. controls ({x1:.6f},.85) and ({x2:.6f},.85) .. ({x2:.6f},.2);'
  t+=note((x1+x2)/2,1.0,'+'+str(n) if cor else '+ ?',G if cor else B,10)
 t+=note(3.5,-1.7,'Ajout total : '+str(end-start) if cor else 'Ajout total : ?',G if cor else B,11)
 rec('complement',start=start,mid=mid,end=end,values=vals,scale=scale,cor=cor)
 return pic(t)
def table():
 t=note(2.4,1.3,'Ajouter six dizaines')
 for j,h in enumerate(['Centaines','Dizaines','Unités']):t+=note(j*2.4,.6,h,B,10)
 for k,row in enumerate([[2,3,4],[2,9,4]]):
  y=-k*1.2
  for j,v in enumerate(row):
   x=j*2.4;t+=rf'\draw[otNavy,line width=.7pt] ({x-.55:.5f},{y-.35:.5f}) rectangle ({x+.55:.5f},{y+.35:.5f});'+note(x,y,str(v),G if k else B,11)
 t+=note(2.4,-2.1,'234 + 60 = 294',G,11)
 rec('table',start=234,add=60,total=294,rows=[[2,3,4],[2,9,4]])
 return pic(t)
def add(name,fn):
 global CURRENT
 CURRENT=name;FIGURES[name]=fn()
add('c_dizaines',table)
add('c_decomposition',lambda:flow(246,[100,30,2],True))
add('c_detour',lambda:flow(246,[20,-1],True))
add('c_complement',lambda:complement(275,280,300,True))
add('f_detour',lambda:flow(246,[20,-1],True))
for cor in [False,True]:
 suf='cor' if cor else 'en'
 add('ex1_'+suf,lambda cor=cor:flow(234,[60],cor))
 add('ex2_'+suf,lambda cor=cor:flow(168,[10,-1],cor))
 add('ex3_'+suf,lambda cor=cor:flow(175,[20,-1],cor))
 add('ex4_'+suf,lambda cor=cor:flow(60,[30,-1],cor))
 add('ex5_'+suf,lambda cor=cor:complement(275,280,300,cor))
 add('ex6_'+suf,lambda cor=cor:flow(246,[100,30,2],cor))
 add('ex7_'+suf,lambda cor=cor:parts(287,80,cor))
 add('ex8_'+suf,lambda cor=cor:flow(327,[30,-1],cor))
 add('ex9_'+suf,lambda cor=cor:parts(456,19,cor))
 add('ex10_'+suf,lambda cor=cor:flow(238,[40,7],cor))
''',encoding='utf-8')
print('25 figures calculées.')
