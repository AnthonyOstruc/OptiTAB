FIGURES={};SPECS={};CURRENT=''
B='otNavy';G='otGreenDark'
def label(x,y,t,c=B,size=11):
 return rf'\node[text={c},font=\otRegular\fontsize{{{size}}}{{{size+2}}}\selectfont,align=center] at ({x:.5f},{y:.5f}) {{{t}}};'
def point(x,y):return rf'\fill[otNavy] ({x:.5f},{y:.5f}) circle (.085);'

def add(name,fn,*args):
 global CURRENT
 CURRENT=name
 FIGURES[name]=r'\begin{tikzpicture}'+fn(*args)+r'\end{tikzpicture}'





def hour(m):
 h,mm=divmod(m,60)
 return str(h)+r' h\\'+f'{mm:02d}'+' min'

def timeline(times,cor=False,hidden=(),title='Compter le temps',back=False):
 W=6.4;start=times[0];end=times[-1]
 xs=[W*(v-start)/(end-start) for v in times];deltas=[b-a for a,b in zip(times,times[1:])]
 t=label(W/2,2.1,title,B,12)
 t+=rf'\draw[otNavy,line width=.8pt,->] (-.2,0)--({W+.35},0);'
 for i,(x,v) in enumerate(zip(xs,times)):
  t+=rf'\draw[otNavy] ({x:.6f},-.12)--({x:.6f},.12);'
  t+=label(x,-.75,'?' if i in hidden and not cor else hour(v),G if cor and i in hidden else B,10)
 for i,(a,b) in enumerate(zip(xs,xs[1:])):
  c=G if cor else B
  t+=rf'\draw[{c},->] ({a:.6f},.38)--({a:.6f},.65)--({b:.6f},.65)--({b:.6f},.38);'
  t+=label((a+b)/2,1.15,str(deltas[i])+' min' if cor else '? min',c,11)
 if back:
  if cor:t+=rf'\draw[{G},->] ({W},-1.5)--(0,-1.5);'
  t+=label(W/2,-2.1,'Reculer : 1 h' if cor else 'Durée du film : 1 h',G if cor else B,11)
 else:t+=label(W/2,-1.9,'Durée totale : '+(str(end-start)+' min' if cor else '?'),G if cor else B,11)
 SPECS[CURRENT]=dict(kind='timeline',times=times,cor=cor,hidden=hidden,back=back,width=W,xs=xs,deltas=deltas,total=end-start)
 return t

def compare(cor=False):
 W=6.4;short=W*120/130
 t=label(W/2,2.1,'Comparer les durées',B,12)
 for y,w,txt in [(0,short,'2 h'+(' : 120 min' if cor else '')) ,(-1.8,W,'130 min')]:
  t+=rf'\draw[otNavy] (0,{y}) rectangle ({w:.6f},{y+.4});'
  t+=label(W/2,y+.95,txt,G if cor else B,11)
 t+=rf'\draw[otMuted,dashed] ({short:.6f},-1.8)--({short:.6f},-1.4);'
 t+=label(W/2,-2.55,'Écart : '+('10 min' if cor else '?'),G if cor else B,11)
 if cor:t+=label(W/2,-3.35,'130 min = 2 h 10 min',G,11)
 SPECS[CURRENT]=dict(kind='compare',short=120,long=130,width=W,shortwidth=short,cor=cor)
 return t

def games(cor=False):
 W=6.4;split=W/3
 t=label(W/2,2.1,'Deux jeux sans pause',B,12)
 t+=rf'\draw[otNavy] (0,0) rectangle ({W},.5);\draw[otNavy] ({split:.6f},0)--({split:.6f},.5);'
 t+=label(split/2,1.15,'15 min' if cor else 'Un quart',G if cor else B,11)
 t+=label((split+W)/2,1.15,'30 min' if cor else 'Une demi-heure',G if cor else B,11)
 t+=label(W/2,-.8,'Total : '+('45 min' if cor else '? min'),G if cor else B,11)
 if cor:t+=label(W/2,-1.6,'Trois quarts ; reste 15 min',G,11)
 SPECS[CURRENT]=dict(kind='games',first=15,second=30,total=45,width=W,split=split,cor=cor)
 return t

def conversions(cor=False):
 W=6.4;t=label(W/2,1.5,'Heures et minutes',B,12);rows=[]
 for i,(minutes,text,parts) in enumerate([(60,'1 h',[60]),(120,'2 h',[60,60]),(90,'1 h 30 min',[60,30])]):
  y=-2*i;w=W*minutes/120
  t+=rf'\draw[otNavy] (0,{y}) rectangle ({w:.6f},{y+.4});'
  if len(parts)>1:
   x=W*60/120;t+=rf'\draw[otNavy] ({x:.6f},{y})--({x:.6f},{y+.4});'
  t+=label(W/2,y+.95,text+(' : '+str(minutes)+' min' if cor else ' : ? min'),G if cor else B,11)
  rows.append(dict(minutes=minutes,parts=parts,width=w))
 t+=label(W/2,-4.8,'Même durée, autre unité',G if cor else B,10)
 SPECS[CURRENT]=dict(kind='conversions',rows=rows,width=W,cor=cor)
 return t

add('c_comparer',compare,True)
add('c_frise',timeline,[570,600,615],True,(), 'De 9 h 30 à 10 h 15')
add('c_jeux',games,True)
add('c_lina',timeline,[855,900,930],True,(),'Lecture puis dessin')
add('f_frise',timeline,[570,600,615],True,(),'Deux bonds qui se suivent')
for k in range(1,11):
 for cor,suffix in [(False,'en'),(True,'cor')]:
  name=f'ex{k}_{suffix}'
  if k==2:add(name,conversions,cor)
  elif k==3:add(name,compare,cor)
  elif k==5:add(name,games,cor)
  else:
   times,hidden,title,back={1:([570,600,615],(1,),'La frise de l’activité',False),4:([945,960,975],(1,),'Passer une heure entière',False),6:([630,660],(1,),'Avancer depuis le début',False),7:([855,900,930],(2,),'Lecture puis dessin',False),8:([990,1050],(0,),'Retrouver le début',True),9:([510,540,555],(1,),'Corriger le calcul de Noé',False),10:([945,960,990],(1,),'L’atelier de l’après-midi',False)}[k]
   add(name,timeline,times,cor,hidden,title,back)
