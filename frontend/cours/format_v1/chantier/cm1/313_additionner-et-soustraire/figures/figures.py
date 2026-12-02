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
def bars(total,values,names,corr=False,footer=(),unit='',known=None):
 L=[node(2.9,2.05,'Total : '+num(total)+unit),line((0,1.5),(5.8,1.5)),line((0,1.38),(0,1.62)),line((5.8,1.38),(5.8,1.62))];x=0
 for v,name,known in zip(values,names,known or [True]*(len(values)-1)+[False]):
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
def comparison(big,delta,big_name,small_name,corr=False,footer=None):
 little=big-delta;w=5.8*little/big
 L=[node(2.9,1.6,big_name+' : '+num(big)),rect(0,0,5.8,.8),line((w,0),(w,.8)),node((w+5.8)/2,.4,str(delta)),rect(0,-1.55,w,.8,GREEN if corr else BLUE),node(w/2,-1.15,num(little) if corr else '?',GREEN if corr else BLUE),node(w/2,-2.1,small_name)]
 if corr:L.append(node(2.9,-3.,footer or 'Ensemble : '+num(big+little),GREEN))
 return pic(L)
def changes(start,removed,added,corr=False):
 vals=[start,start-removed,start-removed+added];L=[node(1.25,1.15,'Stock de départ')]
 for j,v in enumerate(vals):
  y=-j*2.;c=GREEN if corr and j else BLUE
  L += [rect(0,y-.35,2.5,.7,c),node(1.25,y,num(v) if corr or j==0 else '?',c)]
  if j<2:
   L += [line((1.25,y-.45),(1.25,y-1.55),BLUE,'->'),node(3.25,y-1.,('− '+num(removed)) if j==0 else ('+ '+num(added)))]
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
def sauts():
 xs=[0,1.6,5.2,6.8];vals=[1988,2000,10000,10004];jumps=['+ 12','+ 8~000','+ 4']
 L=[node(3.4,2.15,r'Calculer $10\,004-1\,988$ en avançant')]
 L.append(line((-.3,0),(7.3,0),BLUE,'->'))
 for x,v in zip(xs,vals):
  L.append(line((x,-.12),(x,.12),BLUE))
  L.append(node(x,-.45,num(v)))
 for k in range(3):
  a,b=xs[k],xs[k+1];m=(a+b)/2;h=.55 if k!=1 else .9
  L.append(rf'\draw[{GREEN},line width=1pt,->] ({a+.08:.3f},.18) .. controls ({a+.3:.3f},{h+.25:.3f}) and ({b-.3:.3f},{h+.25:.3f}) .. ({b-.08:.3f},.18);')
  L.append(node(m,h+.42,jumps[k],GREEN))
 L.append(node(3.4,-1.15,r'$12+8\,000+4=8\,016$, donc $10\,004-1\,988=8\,016$',GREEN))
 L.append(node(3.4,-1.7,r'\small Schéma non à l’échelle'))
 return pic(L)

def sauts_gen(title,vals,jumps,caption):
 n=len(vals);xs=[0]
 for k in range(1,n):xs.append(xs[-1]+(2.2 if k!=2 or n<4 else 2.6))
 W=xs[-1];L=[node(W/2,2.15,title)]
 L.append(line((-.3,0),(W+.4,0),BLUE,'->'))
 for x,v in zip(xs,vals):
  L.append(line((x,-.12),(x,.12),BLUE))
  L.append(node(x,-.45,num(v)))
 for k in range(n-1):
  a,b=xs[k],xs[k+1];m=(a+b)/2;h=.75
  L.append(rf'\draw[{GREEN},line width=1pt,->] ({a+.08:.3f},.18) .. controls ({a+.3:.3f},{h+.25:.3f}) and ({b-.3:.3f},{h+.25:.3f}) .. ({b-.08:.3f},.18);')
  L.append(node(m,h+.42,jumps[k],GREEN))
 L.append(node(W/2,-1.1,caption,GREEN))
 L.append(node(W/2,-1.65,r'\small Schéma non à l’échelle'))
 return pic(L)
def arrondi():
 L=[node(3,2.0,'Arrondir pour estimer')]
 for y,(lo,v,hi,pos) in [(1.0,(5000,5982,6000,.982)),(-.6,(2000,2067,3000,.067))]:
  L.append(line((0,y),(6,y),BLUE))
  for x,val in [(0,lo),(3,(lo+hi)//2),(6,hi)]:
   L.append(line((x,y-.1),(x,y+.1),BLUE));L.append(node(x,y-.4,num(val),r'otMuted' if x==3 else BLUE,True))
  L.append(rf'\fill[{GREEN}] ({6*pos:.3f},{y:.3f}) circle (2.4pt);')
  L.append(node(6*pos,y+.38,num(v),GREEN))
 L.append(node(3,-1.6,r'$5\,982\approx6\,000$ et $2\,067\approx2\,000$ : somme $\approx8\,000$',GREEN))
 return pic(L)
def parentheses():
 L=[node(2.6,2.75,'Les parenthèses changent le calcul')]
 def row(y,a,op,b,col):
  L.append(rect(-.55,y-.28,1.1,.56));L.append(node(0,y,num(a)))
  L.append(line((.6,y),(2.0,y),BLUE,'->'));L.append(node(1.3,y+.38,op,BLUE,True))
  L.append(rect(2.05,y-.28,1.1,.56,col));L.append(node(2.6,y,num(b),col))
 L.append(node(-.55,1.75,r'$(900-280)-120$ :',BLUE,True))
 row(1.15,900,'− 280',620,BLUE)
 L.append(line((3.2,1.15),(4.6,1.15),BLUE,'->'));L.append(node(3.9,1.53,'− 120',BLUE,True))
 L.append(rect(4.65,.87,1.1,.56,GREEN));L.append(node(5.2,1.15,'500',GREEN))
 L.append(node(-.55,.15,r'$900-(280-120)$ :',BLUE,True))
 row(-.45,280,'− 120',160,BLUE)
 row(-1.55,900,'− 160',740,GREEN)
 L.append(node(2.6,-2.45,'On calcule d’abord entre parenthèses : 500 et 740',GREEN))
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
 (6,'comparaison',comparison(214,37,'Léa','Yan',True),'Léa deux cent quatorze images, trente-sept de plus que Yan, quantité cent soixante-dix-sept et total trois cent quatre-vingt-onze en vert'),
 (8,'arrondi',arrondi(),'Deux portions de droite : cinq mille neuf cent quatre-vingt-deux proche de six mille, deux mille soixante-sept proche de deux mille, somme estimée huit mille'),
 (9,'parentheses',parentheses(),'Deux chaînes de calcul : neuf cents moins deux cent quatre-vingts puis moins cent vingt donne cinq cents ; neuf cents moins cent soixante donne sept cent quarante'),
 (7,'sauts',sauts(),'Ligne non à l’échelle de mille neuf cent quatre-vingt-huit à dix mille quatre : sauts de douze, huit mille et quatre, total huit mille seize')]:declare('cours',314,pos,'313_cours_'+name,t,alt)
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
for eid,pos,name,fig,alt in [
 (4302,5,'313_4302_q4',column(4658,3495,'+',True),'Addition en colonnes quatre mille six cent cinquante-huit plus trois mille quatre cent quatre-vingt-quinze, trois retenues et résultat huit mille cent cinquante-trois en vert'),
 (4303,5,'313_4303_q4',column(7000,3456,'-',True),'Soustraction en colonnes sept mille moins trois mille quatre cent cinquante-six, quantités après échanges et résultat trois mille cinq cent quarante-quatre en vert'),
 (4305,3,'313_4305_q4',sauts_gen(r'$478+99$ en passant par $500$',[478,500,577],['+ 22','+ 77'],r'$22+77=99$, donc $478+99=577$'),'Sauts de quatre cent soixante-dix-huit à cinq cents puis cinq cent soixante-dix-sept : plus vingt-deux puis plus soixante-dix-sept'),
 (4307,3,'313_4307_q4',sauts_gen(r'Compléter $2\,860$ jusqu’à $5\,000$',[2860,2900,3000,5000],['+ 40','+ 100','+ 2~000'],r'$40+100+2\,000=2\,140$'),'Sauts de deux mille huit cent soixante à cinq mille : plus quarante, plus cent, plus deux mille, complément deux mille cent quarante'),
 (4306,3,'313_4306_q4',sauts_gen(r'Vérifier $8\,049-2\,067$',[2067,2100,8000,8049],['+ 33','+ 5~900','+ 49'],r'$33+5\,900+49=5\,982$'),'Sauts de deux mille soixante-sept à huit mille quarante-neuf pour retrouver cinq mille neuf cent quatre-vingt-deux'),
 (4311,3,'313_4311_q4',column(5274,1896,'-',True),'Soustraction en colonnes cinq mille deux cent soixante-quatorze moins mille huit cent quatre-vingt-seize, résultat trois mille trois cent soixante-dix-huit en vert'),
 (4310,3,'313_4310_q4',bars(1200,[980,220],['Vendues','Libres'],True),'Tout de mille deux cents places partagé en neuf cent quatre-vingts vendues et deux cent vingt libres en vert'),
 (4313,3,'313_4313_q4',comparison(486,128,'Mila','Lou',True,'Noé : 407 ; Lou : 358 ; Noé en a 49 de plus'),'Mila quatre cent quatre-vingt-six cartes, cent vingt-huit de plus que Lou, collection de Lou trois cent cinquante-huit en vert'),
 (4312,3,'313_4312_q4',changes(12480,2675,3000,True),'Stock de douze mille quatre cent quatre-vingts cahiers diminué de deux mille six cent soixante-quinze puis augmenté de trois mille, étapes en vert'),
 (4315,3,'313_4315_q4',bars(2000,[700,580,720],['Étape 1','Étape 2','Étape 3'],True,unit=' km',known=[True,False,False]),'Parcours de deux mille kilomètres partagé en sept cents, cinq cent quatre-vingts et sept cent vingt kilomètres')]:
 declare('exercices',eid,pos,name,fig,alt)
C['fiches']={'252':{'1':{'fichier':'313_cours_soustraction.png','alt':'Soustraction posée avec les quantités après échanges, six mille vingt-quatre moins mille cinq cent quatre-vingt-sept'},'2':{'fichier':'313_cours_sauts.png','alt':'Soustraction par sauts sur une ligne : douze, huit mille et quatre'}}}
if __name__ == '__main__':
    (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
