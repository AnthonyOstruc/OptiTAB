# -*- coding: utf-8 -*-
"""Opérations, échanges, parties-tout et transformations CM1."""
from pathlib import Path
import json
BLUE='otNavy';GREEN='otGreenDark';FIGURES={}
def num(n):return f'{n:,}'.replace(',','~')
def node(x,y,t,c=BLUE,small=False):return rf'\node[text={c}{",font=\\footnotesize" if small else ""}] at ({x:.7f},{y:.7f}) {{{t}}};'
def line(a,b,c=BLUE,opt=''):return rf'\draw[{c},line width=1pt{","+opt if opt else ""}] ({a[0]:.7f},{a[1]:.7f})--({b[0]:.7f},{b[1]:.7f});'
def rect(x,y,w,h,c=BLUE):return rf'\draw[{c},fill={c}!4,line width=.9pt] ({x:.7f},{y:.7f}) rectangle ({x+w:.7f},{y+h:.7f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def column(a,b,op,corr=False):
 result=a+b if op=='+' else a-b;n=max(len(str(a)),len(str(b)),len(str(result)));xs=[i*.85 for i in range(n)];center=xs[-1]/2
 A=[int(v) for v in str(a).zfill(n)];B=[int(v) for v in str(b).zfill(n)];top=A[:];carry=[0]*n
 if corr and op=='+':
  c=0
  for j in range(n-1,-1,-1):
   c=(A[j]+B[j]+c)//10
   if j:carry[j-1]=c
 if corr and op=='-':
  for j in range(n-1,-1,-1):
   if top[j]<B[j]:
    k=j-1
    while top[k]==0:k-=1
    top[k]-=1
    for z in range(k+1,j):top[z]+=9
    top[j]+=10
 L=[node(center,3.1,f'{num(a)} ${op}$ {num(b)}'),node(center,2.35,('Quantités après échanges' if op=='-' else 'Retenues au-dessus des rangs') if corr else 'À compléter')]
 names=['CM','DM','M','C','D','U'][-n:]
 for x,h in zip(xs,names):L.append(node(x,1.65,h))
 for j,x in enumerate(xs):
  if corr and carry[j]:L.append(node(x,1.0,str(carry[j]),GREEN,True))
  L.append(node(x,.3,str(top[j]),GREEN if corr and op=='-' else BLUE))
  if j>=n-len(str(b)):L.append(node(x,-.6,str(B[j])))
 L += [node(-.65,-.6,f'${op}$'),line((-.55,-1.1),(xs[-1]+.45,-1.1))]
 if corr:
  for x,d in zip(xs,str(result).zfill(n)):L.append(node(x,-1.75,d,GREEN))
 else:L.append(node(center,-1.75,'?'))
 return pic(L)
def bars(total,values,names,corr=False,footer=()):
 L=[node(2.9,2.05,'Total : '+num(total)),line((0,1.5),(5.8,1.5)),line((0,1.38),(0,1.62)),line((5.8,1.38),(5.8,1.62))];x=0
 for v,name,known in zip(values,names,[True]*(len(values)-1)+[False]):
  w=5.8*v/total;c=GREEN if corr and not known else BLUE
  L += [rect(x,0,w,.9,c),node(x+w/2,.45,num(v) if known or corr else '?',c),node(x+w/2,-.5,name,BLUE,True)];x+=w
 for k,t in enumerate(footer):L.append(node(2.9,-1.4-k*.7,t,GREEN))
 return pic(L)
def course_parts():return bars(360,[134,226],['Rouges','Bleus'],True)
def seats(corr=False):return bars(1200,[478,356,366],['Matin','Après-midi','Libres'],corr,['Vendus : 834','Après le groupe : 16 places libres'] if corr else [])
def rally(corr=False):
 L=[node(2.9,2.8,'Parcours : 1~800 km')];x=0
 for j,v in enumerate([625,540,635]):
  w=5.8*v/1800;c=GREEN if corr and j>0 else BLUE
  L += [rect(x,0,w,.9,c),node(x+w/2,.45,num(v) if corr or j==0 else '?',c),node(x+w/2,-.5,f'Étape {j+1}',BLUE,True)];x+=w
 L += [line((0,1.5),(5.8,1.5)),line((0,1.38),(0,1.62)),line((5.8,1.38),(5.8,1.62)),node(2.9,2.1,'Les trois étapes forment le tout')]
 if corr:L += [node(2.9,-1.4,'Deux premières : 1~165 km',GREEN),node(2.9,-2.1,'Troisième : 10 km de plus que la première',GREEN)]
 return pic(L)
def comparison(big,delta,big_name,small_name,corr=False):
 little=big-delta;w=5.8*little/big
 L=[node(2.9,1.6,big_name+' : '+num(big)),rect(0,0,5.8,.8),line((w,0),(w,.8)),node((w+5.8)/2,.4,str(delta)),rect(0,-1.55,w,.8,GREEN if corr else BLUE),node(w/2,-1.15,num(little) if corr else '?',GREEN if corr else BLUE),node(w/2,-2.1,small_name)]
 if corr:L.append(node(2.9,-3.,'Ensemble : '+num(big+little),GREEN))
 return pic(L)
def changes(start,removed,added,corr=False):
 vals=[start,start-removed,start-removed+added];L=[node(1.25,1.15,'Stock de départ')]
 for j,v in enumerate(vals):
  y=-j*2.;c=GREEN if corr and j else BLUE
  L += [rect(0,y-.35,2.5,.7,c),node(1.25,y,num(v) if corr or j==0 else '?',c)]
  if j<2:
   L += [line((1.25,y-.45),(1.25,y-1.55),BLUE,'->'),node(3.25,y-1.,('- '+num(removed)) if j==0 else ('+ '+num(added)))]
 L.append(node(1.25,-4.9,'Stock final'))
 return pic(L)
def mental(course=False,corr=False):
 data=[(374,30,-1),(582,-40,2)] if course else [(256,10,-2),(643,-40,2)]
 L=[node(2.7,1.4,'Deux chemins de calcul')]
 for j,(a,step,fix) in enumerate(data):
  y=-j*2.1;vals=[a,a+step,a+step+fix]
  for k,v in enumerate(vals):
   x=k*2.2;c=GREEN if corr and k else BLUE
   L += [rect(x,y-.35,1.1,.7,c),node(x+.55,y,str(v) if corr or k==0 else '?',c)]
  for k,amount in enumerate([step,fix]):
   x=k*2.2;L += [line((x+1.2,y),(x+2.1,y),BLUE,'->'),node(x+1.65,y+.6,f'${amount:+d}$')]
 return pic(L)
def complement(corr=False):
 L=[node(2.7,1.4,'Compléter par deux ajouts')]
 for k,v in enumerate([745,750,1000]):
  x=k*2.2;L += [rect(x,-.35,1.1,.7),node(x+.55,0,num(v))]
 for k,a in enumerate([5,250]):
  x=k*2.2;L += [line((x+1.2,0),(x+2.1,0),BLUE,'->'),node(x+1.65,.6,'+ '+(str(a) if corr else '?'),GREEN if corr else BLUE)]
 if corr:L.append(node(2.7,-1.3,'Complément total : 255',GREEN))
 return pic(L)
def estimation(corr=False):
 L=[node(2.5,1.6,'Deux ordres de grandeur')]
 for j,op in enumerate(['5~982 + 2~067','10~004 $-$ 1~988']):
  y=-j*2.1;L += [node(2.5,y+.5,op),node(2.5,y-.3,'Environ : '+('8~000' if corr else '?'),GREEN if corr else BLUE)]
 if corr:L += [node(2.5,-4.1,'Somme exacte : 8~049',GREEN),node(2.5,-4.8,'Différence exacte : 8~016',GREEN)]
 return pic(L)
C={'cours':{'314':{}},'exercices':{}}
def declare(cat,eid,pos,name,t,alt):
 FIGURES[name]=t;C[cat].setdefault(str(eid),{})[str(pos)]={'fichier':name+'.png','alt':alt}
for pos,name,t,alt in [
 (1,'parties',course_parts(),'Tout de trois cent soixante jetons partagé en cent trente-quatre rouges et deux cent vingt-six bleus, partie trouvée en vert'),
 (2,'addition',column(2867,1548,'+',True),'Addition en colonnes avec trois retenues, deux mille huit cent soixante-sept plus mille cinq cent quarante-huit égale quatre mille quatre cent quinze'),
 (3,'soustraction',column(6024,1587,'-',True),'Soustraction en quantités après échanges, cinq milliers neuf centaines onze dizaines quatorze unités moins mille cinq cent quatre-vingt-sept, résultat vert quatre mille quatre cent trente-sept'),
 (4,'mental',mental(True,True),'Deux calculs par dizaine ronde puis compensation, trois cent soixante-quatorze plus vingt-neuf et cinq cent quatre-vingt-deux moins trente-huit'),
 (5,'changements',changes(684,127,58,True),'Stock de six cent quatre-vingt-quatre cahiers diminué de cent vingt-sept puis augmenté de cinquante-huit, étapes cinq cent cinquante-sept et six cent quinze en vert'),
 (6,'comparaison',comparison(214,37,'Léa','Yan',True),'Léa deux cent quatorze images, trente-sept de plus que Yan, quantité cent soixante-dix-sept et total trois cent quatre-vingt-onze en vert')]:declare('cours',314,pos,'313_cours_'+name,t,alt)
for eid,ops in [(4302,[(4876,3587,'+'),(62435,8976,'+')]),(4303,[(5003,1768,'-'),(80000,24657,'-')])]:
 for j,(a,b,op) in enumerate(ops,1):
  for corr in [False,True]:
   pos=j+2 if corr else j;name=f'313_{eid}_{j}_'+('corrige' if corr else 'enonce')
   declare('exercices',eid,pos,name,column(a,b,op,corr),f'Opération en colonnes {a} {op} {b}, '+('retenues ou échanges et résultat complétés en vert' if corr else 'opérandes seuls, résultat inconnu'))
for eid,name,en,co,alt in [
 (4305,'mental',mental(),mental(corr=True),'Deux chemins passant par une dizaine ronde puis compensation, ajout à deux cent cinquante-six et retrait à six cent quarante-trois'),
 (4307,'complement',complement(),complement(True),'Schéma de deux ajouts de sept cent quarante-cinq à sept cent cinquante puis à mille'),
 (4306,'estimation',estimation(),estimation(True),'Deux opérations à estimer, somme de cinq mille neuf cent quatre-vingt-deux et deux mille soixante-sept, différence de dix mille quatre et mille neuf cent quatre-vingt-huit'),
 (4311,'audit',column(3856,2467,'+'),column(3856,2467,'+',True),'Addition en colonnes à vérifier, trois mille huit cent cinquante-six et deux mille quatre cent soixante-sept'),
 (4310,'places',seats(),seats(True),'Tout de mille deux cents places partagé en quatre cent soixante-dix-huit billets du matin, trois cent cinquante-six de l’après-midi et places libres'),
 (4313,'comparaison',comparison(486,79,'Mila','Noé'),comparison(486,79,'Mila','Noé',True),'Comparaison de la collection de Mila, quatre cent quatre-vingt-six cartes, avec celle de Noé et écart de soixante-dix-neuf'),
 (4312,'stock',changes(12480,2675,1380),changes(12480,2675,1380,True),'Stock initial de douze mille quatre cent quatre-vingts cahiers, retrait de deux mille six cent soixante-quinze puis ajout de mille trois cent quatre-vingts'),
 (4315,'parcours',rally(),rally(True),'Parcours de mille huit cents kilomètres partagé en trois étapes dont la première mesure six cent vingt-cinq kilomètres')]:
 declare('exercices',eid,1,'313_'+name+'_enonce',en,alt+', sans réponse ajoutée')
 declare('exercices',eid,2,'313_'+name+'_corrige',co,alt+', réponses complétées en vert')
(Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')
