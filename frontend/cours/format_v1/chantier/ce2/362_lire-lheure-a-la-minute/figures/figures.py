"""Cadrans exacts : 60 graduations, heures progressives, aucune réponse initiale."""
from pathlib import Path
from math import sin,cos,pi
import json
B='otNavy';G='otGreenDark';SPECS={}
def n(x,y,t,c=B,size=18):return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,width=.8):return rf'\draw[{c},line width={width}pt,line cap=round] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def pt(mins,r,cx=3.6,cy=0):
 angle=pi/2-mins*pi/30
 return cx+r*cos(angle),cy+r*sin(angle)
def hourtext(h,m):return f'{h} h {m:02d}'
def clock(cx,cy,h=None,m=None,corr=False,blank=False,wrong=False,minute_only=False,highlight=False):
 L=[rf'\draw[{B},line width=1pt] ({cx:.6f},{cy:.6f}) circle (3);']
 for k in range(60):
  a=pt(k,2.72 if k%5==0 else 2.85,cx,cy);b=pt(k,3,cx,cy)
  color=G if highlight and 1<=k<=m else B
  L += [line(*a,*b,color,1 if k%5==0 else .6)]
 for k in range(1,13):
  x,y=pt(k*5,2.4,cx,cy);L += [n(x,y,str(k),B,19)]
 if not blank:
  color=G if corr else B
  if not minute_only:
   x,y=pt((h%12)*5+(0 if wrong else m/12),1.25,cx,cy)
   L += [line(cx,cy,x,y,color,3)]
  x,y=pt(m,2,cx,cy);L += [line(cx,cy,x,y,color,1.4)]
  L += [rf'\fill[{color}] ({cx:.6f},{cy:.6f}) circle (.075);']
 return L
def group(name,entries,title=None):
 L=[]
 for j,e in enumerate(entries):
  cy=-12.5*j;cx=3.6;e=dict(e,cx=cx,cy=cy)
  L += [n(cx,cy+4.6,e.get('top',title or ''),B,17)]
  L += clock(cx,cy,e.get('h'),e.get('m'),e.get('corr',False),e.get('blank',False),e.get('wrong',False),e.get('minute_only',False),e.get('highlight',False))
  if e.get('answer'):L += [n(cx,cy-4.5,e['answer'],G if e.get('corr') else B,23)]
  if e.get('words'):L += [n(cx,cy-6,e['words'],G if e.get('corr') else B,17)]
  SPECS.setdefault(name,[]).append(e)
 return pic(L)
FIGURES={}
def add(name,entries,title=None):FIGURES[name]=group(name,entries,title)
add('cours_deux_aiguilles',[dict(h=8,m=20,corr=True,answer=hourtext(8,20))],'Deux aiguilles pour lire l’heure')
add('cours_minutes',[dict(h=6,m=18,corr=True,minute_only=True,highlight=True,answer='18 min',words='Trois graduations après le 3')],'Compter les minutes')
add('cours_apres_midi',[dict(h=15,m=42,corr=True,answer=hourtext(15,42),words='Affichage digital : 15:42')],'Une heure de l’après-midi')
add('cours_placer',[dict(h=6,m=18,corr=True,answer=hourtext(6,18))],'Placer les deux aiguilles')
VERBAL=[(7,15,'Sept heures et quart'),(9,30,'Neuf heures et demie'),(11,45,'Midi moins le quart')]
add('cours_mots',[dict(h=h,m=m,corr=True,top=word,answer=hourtext(h,m)) for h,m,word in VERBAL])
add('cours_contexte',[
 dict(h=3,m=15,corr=True,top='Même cadran, deux moments',answer='3 h 15 ou 15 h 15',words='Matin ou après-midi'),
 dict(h=12,m=0,corr=True,top='Distinguer midi et minuit',answer='12 h 00 ou 0 h 00',words='Le contexte est nécessaire')])
add('fiche_lecture',[dict(h=6,m=18,corr=True,answer=hourtext(6,18))],'Lire puis placer à la minute près')
for corr,suffix in [(False,'enonce'),(True,'corrige')]:
 add('ex4869_'+suffix,[dict(h=h,m=m,corr=corr,top=letter,answer=hourtext(h,m) if corr else None) for letter,h,m in [('A',8,20),('B',10,35)]])
 add('ex4870_'+suffix,[dict(h=15,m=42,corr=corr,top='Horloge de l’après-midi',answer=hourtext(15,42) if corr else None,words='15:42' if corr else None)])
 add('ex4871_'+suffix,[dict(h=13,m=25,corr=corr,blank=not corr,top='Représenter 13 h 25',answer=hourtext(13,25) if corr else None)])
 add('ex4872_'+suffix,[dict(h=6,m=18,corr=corr,blank=not corr,top='Représenter 6 h 18',answer=hourtext(6,18) if corr else None)])
 add('ex4873_'+suffix,[
  dict(h=8,m=45,corr=corr,blank=not corr,top='A : neuf heures moins le quart',answer=hourtext(8,45) if corr else None),
  dict(h=3,m=40,corr=corr,blank=not corr,top='B : quatre heures moins vingt',answer=hourtext(3,40) if corr else None)])
 add('ex4874_'+suffix,[
  dict(h=14,m=10,corr=corr,top='A : l’après-midi',answer=hourtext(14,10) if corr else None),
  dict(h=19,m=50,corr=corr,top='B : le soir',answer=hourtext(19,50) if corr else None),
  dict(h=12,m=0,corr=corr,blank=not corr,top='C : midi ou minuit',answer='12 h 00 ou 0 h 00' if corr else None)])
 add('ex4875_'+suffix,[dict(h=11,m=55,corr=corr,top='Peu avant midi',answer=hourtext(11,55) if corr else None,words='Midi moins cinq' if corr else None)])
 add('ex4876_'+suffix,[dict(h=h,m=m,corr=corr,top=letter+' : '+hourtext(h,m),words=word if corr else None) for letter,(h,m,word) in zip('ABC',VERBAL)])
 add('ex4877_'+suffix,[dict(h=4,m=50,corr=corr,wrong=not corr,top='Le cadran corrigé' if corr else 'Brouillon de Lina à vérifier',answer=hourtext(4,50) if corr else None)])
M={'cours':{'363':{}},'fiches':{'301':{}},'exercices':{}}
alts=['Deux aiguilles à huit heures vingt : petite aiguille entre huit et neuf, lecture complétée en vert.','Dix-huit graduations de minutes mises en vert depuis le douze, jusqu’à trois graduations après le trois.','Quinze heures quarante-deux l’après-midi ; l’affichage digital correspondant est indiqué.','Six heures dix-huit avec les deux aiguilles à leur position exacte.','Trois cadrans relient et quart, et demie et midi moins le quart aux heures et minutes.','Les mêmes positions des aiguilles peuvent désigner matin ou après-midi, midi ou minuit.']
for j,name in enumerate(list(FIGURES)[:6],1):M['cours']['363'][str(j)]={'fichier':name+'.png','alt':alts[j-1]}
M['fiches']['301']['1']={'fichier':'fiche_lecture.png','alt':alts[3]}
titles=['Lire deux horloges du matin','Lire une heure de l’après-midi','Placer les aiguilles demandées','Placer une heure à la minute','Comprendre les heures avec moins','Préciser le moment de la journée','Lire avant midi','Dire l’heure autrement','Vérifier le brouillon de Lina']
for i,title in zip(range(4869,4878),titles):
 M['exercices'][str(i)]={str(j):{'fichier':f'ex{i}_{s}.png','alt':title+(' : cadran ou données à observer ; lecture ou placement à chercher.' if j==1 else ' : aiguilles et lecture complétées ou corrigées en vert.')} for j,s in [(1,'enonce'),(2,'corrige')]}
if __name__ == '__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
add('cours_lire2',[dict(h=10,m=7,corr=True,answer=hourtext(10,7))],'Lire 10 h 07')
add('cours_compter2',[dict(h=4,m=37,corr=True,minute_only=True,highlight=True,answer='37 min',words='Deux graduations après le 7')],'Compter 37 minutes')
add('cours_placer2',[dict(h=2,m=40,corr=True,answer=hourtext(2,40))],'Placer 2 h 40')
add('cours_moins',[dict(h=5,m=50,corr=True,answer=hourtext(5,50),words='Six heures moins dix')],'Une heure avec moins')
add('cours_soir',[dict(h=21,m=5,corr=True,answer=hourtext(21,5),words='Affichage digital : 21:05')],'Une heure du soir')
add('fiche_quart',[dict(h=4,m=15,corr=True,answer=hourtext(4,15),words='Quatre heures et quart')],'Et quart')
add('fiche_moins',[dict(h=7,m=40,corr=True,answer=hourtext(7,40),words='Huit heures moins vingt')],'Moins vingt')
add('fiche_soir',[dict(h=18,m=30,corr=True,answer=hourtext(18,30),words='Six heures et demie du soir')],'Le soir')
add('ex4869_q4_corrige',[dict(h=7,m=52,corr=True,top='C',answer=hourtext(7,52))])
add('ex4870_q4_corrige',[dict(h=16,m=27,corr=True,top='Une autre horloge de l’après-midi',answer=hourtext(16,27),words='16:27')])
add('ex4871_q4_corrige',[dict(h=14,m=35,corr=True,top='Représenter 14 h 35',answer=hourtext(14,35))])
add('ex4872_q4_corrige',[dict(h=9,m=43,corr=True,top='Représenter 9 h 43',answer=hourtext(9,43))])
add('ex4873_q4_corrige',[dict(h=10,m=50,corr=True,top='C : onze heures moins dix',answer=hourtext(10,50))])
add('ex4874_q4_corrige',[dict(h=20,m=35,corr=True,top='D : le soir',answer=hourtext(20,35))])
add('ex4875_q4_corrige',[dict(h=23,m=50,corr=True,top='Peu avant minuit',answer=hourtext(23,50),words='Minuit moins dix')])
add('ex4876_q4_corrige',[dict(h=6,m=45,corr=True,top='D : 6 h 45',words='Sept heures moins le quart')])
add('ex4877_q4_corrige',[dict(h=7,m=30,corr=True,top='Sept heures et demie',answer=hourtext(7,30))])


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
