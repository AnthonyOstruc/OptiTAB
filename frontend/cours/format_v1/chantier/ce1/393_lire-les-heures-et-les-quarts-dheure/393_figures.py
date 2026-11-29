from pathlib import Path
D=Path(__file__).resolve().parent;(D/'figures').mkdir(exist_ok=True)
source=(D.parent/'384_comparer-deux-quantites/figures/figures.py').read_text(encoding='utf-8').split('def comparison(')[0]
source+=r'''
import math,textwrap

def xy(angle,radius,cy=0):
 a=math.radians(angle);return radius*math.cos(a),cy+radius*math.sin(a)

def clock(h,m,cor=False,blank=False,wrong=False,cy=0,name=''):
 t=rf'\draw[otNavy,line width=.8pt] (0,{cy}) circle (1.65);'
 for k in range(60):
  a=90-6*k;u=xy(a,1.5 if k%5==0 else 1.57,cy);v=xy(a,1.65,cy)
  t+=rf'\draw[otNavy] ({u[0]:.6f},{u[1]:.6f})--({v[0]:.6f},{v[1]:.6f});'
 for k in range(1,13):
  x,y=xy(90-30*k,2,cy);t+=label(x,y,str(k),B,10)
 minute_angle=90-6*m;hour_angle=90-30*((h%12)+(0 if wrong else m/60))
 minute=xy(minute_angle,1.32,cy);hour=xy(hour_angle,.9,cy)
 if not blank:
  t+=rf'\draw[{G if cor else B},line width=1.3pt,->] (0,{cy})--({minute[0]:.6f},{minute[1]:.6f});'
  t+=rf'\draw[{G if cor else "otOrange"},line width=1.8pt,->] (0,{cy})--({hour[0]:.6f},{hour[1]:.6f});'
 t+=point(0,cy)
 if name:t+=label(0,cy+2.75,name,B,12)
 if cor:t+=label(0,cy-2.65,f'{h} h {m:02d}',G,13)
 return t,dict(h=h,m=m,minute_angle=minute_angle,hour_angle=hour_angle,minute=list(minute),hour=list(hour),cy=cy,blank=blank,wrong=wrong,minute_length=1.32,hour_length=.9)

def clocks(times,task='read',cor=False,caption=''):
 t='';clocks_data=[]
 for i,(h,m) in enumerate(times):
  blank=task=='construct' and not cor;wrong=task=='error' and not cor
  title=('Dessin de Noé à corriger' if wrong else 'Dessin corrigé' if task=='error' else ('Horloge '+chr(65+i) if len(times)>1 else 'Horloge corrigée' if cor else 'Cadran à compléter' if blank else 'Lire le cadran'))
  body,data=clock(h,m,cor,blank,wrong,-6.0*i,title);t+=body;clocks_data.append(data)
 bottom=-6.0*(len(times)-1)-3.5
 if task=='construct' and not cor:t+=label(0,bottom,'Deux aiguilles à placer',B,11)
 elif task=='error' and not cor:t+=label(0,bottom,'Consigne : 7 h 30',B,11)
 elif not cor:t+=label(0,bottom,caption if len(times)>1 else 'Repérer l’heure et les minutes',B,11)
 elif caption:t+=label(0,bottom,r'\\'.join(textwrap.wrap(caption,28,break_long_words=False)),G,10)
 SPECS[CURRENT]=dict(kind='clocks',times=[list(v) for v in times],clocks=clocks_data,task=task,caption=caption,cor=cor)
 return t

def quarters(cor=False):
 W=6.4;part=W/4;t=label(3.2,1.4,'Une heure : 60 minutes',B,13)
 for k in range(4):
  x=k*part;t+=rf'\draw[otNavy,fill=otNavy!5] ({x:.6f},0) rectangle ({x+part:.6f},.7);'
  t+=label(x+part/2,.35,'15 min' if cor else '?',G if cor else B,10)
 t+=label(3.2,-.8,'Quatre parts de même durée',B,11)
 if cor:
  t+=r'\draw[otNavy] (0,-1.4)--(0,-1.6)--(3.2,-1.6)--(3.2,-1.4);'
  t+=label(1.6,-2.2,'Deux quarts : 30 min',G,11)
  t+=label(3.2,-3.15,'Trois quarts : 45 min',G,11)
 SPECS[CURRENT]=dict(kind='quarters',whole=60,count=4,part=15,W=W,widths=[part]*4,cor=cor)
 return t

add('c_quart',clocks,[(9,15)],'read',True,'Neuf heures et quart du matin')
add('c_demie',clocks,[(11,30)],'read',True,'Onze heures et demie du matin')
add('c_apresmidi',clocks,[(17,45)],'read',True,'Six heures moins le quart, après-midi')
add('c_construire',clocks,[(20,30)],'construct',True,'Huit heures et demie du soir')
add('f_demie',clocks,[(11,30)],'read',True,'Grande : 30 min ; petite : entre 11 et 12')
CASES=[([(9,15),(11,30)],'read','Le matin'), ([(6,45)],'construct','Sept heures moins le quart'), ([(16,0)],'construct','Quatre heures de l’après-midi'), ([(14,15),(17,45)],'read','L’après-midi'), (None,'quarters',''), ([(20,30)],'construct','Huit heures et demie du soir'), ([(10,45)],'read','Onze heures moins le quart du matin'), ([(7,30)],'error','Sept heures et demie'), ([(18,15)],'construct','Six heures et quart du soir'), ([(21,45)],'construct','Dix heures moins le quart du soir')]
for k,(times,task,caption) in enumerate(CASES,1):
 for cor,s in [(False,'en'),(True,'cor')]:
  if task=='quarters':add(f'ex{k}_{s}',quarters,cor)
  else:add(f'ex{k}_{s}',clocks,times,task,cor,caption)
'''
(D/'figures/figures.py').write_text(source,encoding='utf-8')
code=(D.parent/'392_euros-centimes-et-prix-a-virgule/392_compiler.py').read_text(encoding='utf-8').replace('392','393')
code=code.replace("'393':['c_pieces','c_places','c_compositions','c_monnaie']","'394':['c_quart','c_demie','c_apresmidi','c_construire']").replace("'331':['f_places']","'332':['f_demie']").replace("ids=[5155,5156,5157,5158,5159,5160,5161,5162,5163,'nouveau-1']","ids=[5164,5165,5166,5167,5168,5169,5170,5171,5172,'nouveau-1']")
a=code.index(' descriptions=');b=code.index(" plan['alt']",a)
code=code[:a]+" descriptions={'clocks':'Cadran à douze nombres : lire les aiguilles ou construire l’heure demandée ; la petite avance avec les minutes.','quarters':'Une heure de soixante minutes partagée en quatre durées égales ; durées à rechercher.'}\n"+code[b:]
(D/'393_compiler.py').write_text(code,encoding='utf-8')
for n in ['qa.py','capturer.mjs']:
 code=(D.parent/f'392_euros-centimes-et-prix-a-virgule/392_{n}').read_text(encoding='utf-8').replace('392_','393_').replace('c393-','c394-').replace('f331-','f332-')
 (D/f'393_{n}').write_text(code,encoding='utf-8')
print('25 figures et outils locaux préparés.')
