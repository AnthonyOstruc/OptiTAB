from pathlib import Path
from math import sin,cos,radians
import json
B='otNavy';G='otGreenDark';FIGURES={}
def node(x,y,t,c=B):return rf'\node[text={c}] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,xx,yy,c=B,opts=''):return rf'\draw[{c},line width=.85pt{","+opts if opts else ""}] ({x:.6f},{y:.6f})--({xx:.6f},{yy:.6f});'
def box(x,y,w,h,c=B):return rf'\draw[{c},fill={c}!9,line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def polar(cx,cy,a,r):return cx+r*cos(radians(a)),cy+r*sin(radians(a))
def dial(h=None,m=None,cx=0,cy=0,c=B):
 L=[rf'\draw[{B},line width=1pt] ({cx:.6f},{cy:.6f}) circle (1.8);']
 for k in range(60):
  a=90-6*k;L.append(line(*polar(cx,cy,a,1.64 if k%5==0 else 1.72),*polar(cx,cy,a,1.8)))
 for n in range(1,13):L.append(node(*polar(cx,cy,90-30*n,1.42),str(n)))
 if h is not None:
  for a,length,width in [(90-30*(h%12)-m*.5,.82,1.4),(90-6*m,1.18,1.05)]:
   xx,yy=polar(cx,cy,a,length);L.append(rf'\draw[{c},line width={width}pt,->] ({cx:.6f},{cy:.6f})--({xx:.6f},{yy:.6f});')
  L.append(rf'\fill[{c}] ({cx:.6f},{cy:.6f}) circle (.055);')
 return L
def clock(corr=False,course=False,place=False):
 h,m=(14,40) if course and place else (6,35) if course else (17,50) if place else (9,25)
 title='Placer les aiguilles' if place else 'Lire les deux aiguilles';L=[node(0,2.55,title)]
 L += dial(None if place and not corr else h,None if place and not corr else m,c=G if place and corr else B)
 if corr:
  L += [node(0,-2.5,f'{h:02d} h {m:02d}',G)]
  if not place:L += [node(0,-3.2,'18 h 35 le soir' if course else '21 h 25 le soir',G)]
 return pic(L)
def clocks():
 L=[node(0,5.65,'Départ, le matin')]+dial(8,52,0,3)
 L += [node(0,.1,'Arrivée, le même matin')]+dial(11,37,0,-2.5)
 return pic(L)
def conversion(corr=False,course=False):
 total=130 if course else 185;n=total//60;rem=total%60;L=[node(3,2.2,str(total)+' min')]
 if corr:
  x=0
  for j in range(n):
   w=6*60/total;L += [box(x,0,w,.75,G),node(x+w/2,.375,'60 min',G)];x+=w
  w=6*rem/total;L += [box(x,0,w,.75,G),line(x+w/2,.78,x+w/2,1.05,G),node(x+w/2,1.45,str(rem)+' min',G),node(3,-1,f'{n} h {rem:02d} min',G)]
 else:L += [box(0,0,6,.75),node(3,.375,'Heures et minutes à trouver')]
 return pic(L)
def compare(corr=False):
 L=[node(2.8,4,'Comparer dans la même unité')]
 for j,(label,mins) in enumerate([('A : 1 h 25 min',85),('B : 95 min',95),('C : 1 h 40 min',100)]):
  y=2.4-j*1.25;w=6*mins/100 if corr else 5.6;c=G if corr else B
  L += [box(0,y,w,.75,c),node(w/2,y+.375,(f'{chr(65+j)} : {mins} min' if corr else label),c)]
 if corr:L += [node(3,-1.15,'85 < 95 < 100',G)]
 return pic(L)
def timeline(points,labels,incs,corr=False,mask=(),title='Une frise chronologique',footer='',width=6.4,stagger=False):
 first,last=points[0],points[-1];xs=[width*(v-first)/(last-first) for v in points];L=[node(width/2,1.8,title),line(0,0,width+.3,0,opts='->')]
 for j,(x,label) in enumerate(zip(xs,labels)):
  c=G if corr and j in mask else B;yy=-1.3 if stagger and j==1 else -.65
  L += [line(x,-.15,x,.15,c),node(x,yy,'?' if not corr and j in mask else label,c)]
  if stagger and j==1:L.append(line(x,-.2,x,-1.0,c,opts='dotted'))
 for j,t in enumerate(incs):L.append(node((xs[j]+xs[j+1])/2,.65,t,G if corr else B))
 if corr and footer:L.append(node(width/2,-2.15 if stagger else -1.6,footer,G))
 return pic(L)
TL={
 'cours_duree':([465,480,540,560],['7 h 45','8 h 00','9 h 00','9 h 20'],['15 min','1 h','20 min'],(), 'Durée : 1 h 35 min'),
 'cours_arrivee':([625,660,675],['10 h 25','11 h 00','11 h 15'],['35 min','15 min'],(1,2),'Fin : 11 h 15'),
 'cours_minuit':([1425,1440,1450],['23 h 45','00 h 00','00 h 10'],['15 min','10 min'],(2,),'00 h 10 le lendemain'),
 'voyage':([466,554,602],['7 h 46','9 h 14','10 h 02'],['1 h 28 min','48 min'],(1,2),'Durée totale : 2 h 16 min'),
 'depart':([503,540,550],['8 h 23','9 h 00','9 h 10'],['Trajet : 37 min','10 min'],(0,1),'Départ : 8 h 23'),
 'bus':([430,450,470,490,510],['7 h 10','7 h 30','7 h 50','8 h 10','8 h 30'],['20 min']*4,(1,2,3),'5 départs, 4 intervalles'),
 'minuit':([1420,1440,1455],['23 h 40','Minuit','00 h 15'],['20 min','15 min'],(2,),'00 h 15 le lendemain')}
def tline(key,corr=False):
 points,labels,incs,mask,footer=TL[key]
 # Les durées intermédiaires de la synthèse ne sont pas encore connues dans l'énoncé.
 if key=='minuit' and not corr:incs=['? min','? min']
 return timeline(points,labels,incs,corr,mask,'Passage par minuit' if 'minuit' in key else 'Une frise chronologique',footer,stagger=key=='cours_duree')
def paliers(corr=False,cinema=False):
 labels=['14 h 50','16 h 35','16 h 50'] if cinema else ['8 h 52','9 h 00','11 h 00','11 h 37'];incs=['1 h 45 min','15 min'] if cinema else ['8 min','2 h','37 min'];L=[node(2.45 if cinema else 3.325,2.25,'Paliers de calcul, sans échelle')]
 for j,t in enumerate(labels):
  x=j*1.75;c=G if corr and (j>0 or not cinema) else B
  L += [box(x,0,1.4,.75,c),node(x+.7,.375,t if corr or cinema and j==0 else '?',c)]
  if j<len(labels)-1:L += [line(x+1.4,.375,x+1.75,.375,opts='->'),node(x+1.575,1.2,incs[j] if corr or cinema else '?',G if corr else B)]
 if corr:L += [node(2.45 if cinema else 3.325,-1.1,'Bus de 16 h 45 : manqué' if cinema else 'Durée : 2 h 45 min',G)]
 elif cinema:L += [node(2.45,-1.1,'Bus annoncé à 16 h 45')]
 return pic(L)
def clock2(h,m,title,lines):
 L=[node(0,2.55,title)]+dial(h,m,c=G)
 for j,s in enumerate(lines):L.append(node(0,-2.5-.7*j,s,G))
 return pic(L)
def quarters_fig():
 L=[node(0,3.2,'Les quarts d’heure')]+dial()
 for a in [90,0,-90,180]:L.append(line(0,0,*polar(0,0,a,1.3),G))
 L += [node(*polar(0,0,0,2.55),'15 min',G),node(0,-2.2,'30 min',G),node(*polar(0,0,180,2.55),'45 min',G),node(0,2.25,'60 min = 1 h',G)]
 return pic(L)
def digital_fig():
 L=[node(2.4,1.6,'Affichage à 24 heures')]
 for x,v,lab in [(0,'06:35','le matin'),(3.0,'18:35','le soir')]:
  L += [box(x,0,1.8,.8),node(x+.9,.4,v),node(x+.9,-.45,lab,G)]
 L.append(node(2.4,-1.2,'Même cadran, deux horaires',G))
 return pic(L)
def paliers2(labels,incs,caption,title='Paliers de calcul, sans échelle'):
 n=len(labels);L=[node(1.75*(n-1)/2+.7,2.25,title)]
 for j,tx in enumerate(labels):
  x=j*1.75;c=B if j==0 else G
  L += [box(x,0,1.4,.75,c),node(x+.7,.375,tx,c)]
  if j<n-1:L += [line(x+1.4,.375,x+1.75,.375,opts='->'),node(x+1.575,1.2,incs[j],G)]
 L.append(node(1.75*(n-1)/2+.7,-1.1,caption,G))
 return pic(L)
def conversion2(total):
 n=total//60;rem=total%60;L=[node(3,2.2,str(total)+' min')];x=0
 for j in range(n):
  w=6*60/total;L += [box(x,0,w,.75,G),node(x+w/2,.375,'60 min',G)];x+=w
 w=6*rem/total;L += [box(x,0,w,.75,G),line(x+w/2,.78,x+w/2,1.05,G),node(x+w/2,1.45,str(rem)+' min',G),node(3,-1,f'{n} h {rem:02d} min',G)]
 return pic(L)
def bars2(items,res):
 L=[node(2.8,1.6+.0,'Comparer dans la même unité')]
 mx=max(v for _,v in items)
 for j,(label,v) in enumerate(items):
  y=.4-j*1.25;w=6*v/mx;L += [box(0,y,w,.75,G),node(w/2,y+.375,label,G)]
 L.append(node(3,.4-len(items)*1.25+.3,res,G))
 return pic(L)

FIGURES={'cours_lire':clock(True,True),'cours_placer':clock(True,True,True),'cours_conversion':conversion(True,True),'cours_duree':tline('cours_duree',True),'cours_arrivee':tline('cours_arrivee',True),'cours_minuit':tline('cours_minuit',True),'fiche_conversion':conversion(True,True)}
for stem,fun in [('lire',clock),('placer',lambda corr=False:clock(corr,False,True)),('convertir',conversion),('comparer',compare),('duree',lambda corr=False:paliers(True) if corr else clocks()),('voyage',lambda corr=False:tline('voyage',corr)),('depart',lambda corr=False:tline('depart',corr)),('cinema',lambda corr=False:paliers(corr,True)),('bus',lambda corr=False:tline('bus',corr)),('minuit',lambda corr=False:tline('minuit',corr))]:
 for corr in [False,True]:FIGURES[stem+('_corrige' if corr else '_enonce')]=fun(corr)
FIGURES['325_cours_quarts']=quarters_fig()
FIGURES['325_cours_digital']=digital_fig()
FIGURES['325_cours_reculer']=paliers2(['12 h 25','13 h 00','13 h 05'],['35 min','5 min'],'On recule : départ à 12 h 25')
FIGURES['325_q4_4482']=clock2(3,50,'Une autre horloge',['03 h 50 le matin','15 h 50 l’après-midi'])
FIGURES['325_q4_4487']=clock2(8,15,'Placer 8 h 15',['Grande aiguille sur 3','Petite : juste après 8'])
FIGURES['325_q4_4483']=conversion2(250)
FIGURES['325_q4_4488']=bars2([('D : 2 h 05 min = 125 min',125),('E : 120 min',120)],'125 − 120 = 5 min')
FIGURES['325_q4_4484']=paliers2(['10 h 48','11 h 00','12 h 00','12 h 15'],['12 min','1 h','15 min'],'Durée : 1 h 27 min = 87 min')
FIGURES['325_q4_4489']=paliers2(['15 h 35','17 h 35','18 h 00','18 h 15'],['2 h','25 min','15 min'],'Arrivée : 18 h 15')
FIGURES['325_q4_4494']=paliers2(['13 h 35','14 h 00','14 h 05'],['25 min','5 min'],'On recule : départ à 13 h 35')
FIGURES['325_q4_4495']=paliers2(['20 h 30','22 h 20','22 h 28'],['1 h 50 min','8 min'],'Bus de 22 h 30 : pris, 2 min d’avance')
FIGURES['325_q4_4491']=timeline([540,555,570,585,600],['9 h 00','9 h 15','9 h 30','9 h 45','10 h 00'],['15 min']*4,True,(1,2,3),'Une frise chronologique','5 départs, 4 intervalles')
FIGURES['325_q4_4496']=timeline([1370,1380,1440,1465],['22 h 50','23 h 00','Minuit','00 h 25'],['10 min','1 h','25 min'],True,(1,2,3),'Passage par minuit','00 h 25 le lendemain',stagger=True)

if __name__=='__main__':
 C={'cours':{'326':{}},'fiches':{'264':{}},'exercices':{}}
 co={'cours_lire':'Cadran indiquant 6 h 35 le matin, ou 18 h 35 le soir ; petite aiguille avancée entre 6 et 7.','cours_placer':'Cadran complété en vert pour 14 h 40 : grande aiguille sur 8, petite avancée entre 2 et 3.','cours_conversion':'Bande proportionnelle de 130 minutes, partagée en deux heures de 60 minutes et 10 minutes restantes, en vert.','cours_duree':'Frise proportionnelle de 7 h 45 à 9 h 20, avec étapes à 8 h et 9 h ; total 1 h 35 min.','cours_arrivee':'Frise proportionnelle d’un atelier de 10 h 25 à 11 h 15, partagé en 35 minutes et 15 minutes.','cours_minuit':'Frise proportionnelle de 23 h 45 à 00 h 10 le lendemain, en passant par minuit.'}
 for j,(k,alt) in enumerate(co.items(),1):C['cours']['326'][str(j)]={'fichier':k+'.png','alt':alt}
 C['fiches']['264']['1']={'fichier':'fiche_conversion.png','alt':co['cours_conversion']}
 ds={'lire':'Horloge du matin à deux aiguilles, avec soixante graduations de minutes, horaire à lire.','placer':'Cadran sans aiguilles à compléter pour l’horaire demandé, sans réponse dessinée.','convertir':'Bande indiquant une durée totale de 185 minutes, sans décomposition donnée.','comparer':'Trois étiquettes sans échelle : A 1 h 25 min, B 95 min, C 1 h 40 min.','duree':'Deux cadrans du même matin, départ puis arrivée, avec les minutes à lire sur les petites graduations.','voyage':'Frise proportionnelle d’un départ à 7 h 46 et deux durées de 1 h 28 min puis 48 min, arrivées inconnues.','depart':'Frise proportionnelle avec trajet de 37 minutes et marge de 10 minutes avant le rendez-vous de 9 h 10, horaires à trouver.','cinema':'Paliers sans échelle : début du film 14 h 50, durée 1 h 45 min et marche 15 min ; bus annoncé 16 h 45.','bus':'Cinq positions de départ espacées de vingt minutes, entre les horaires connus 7 h 10 et 8 h 30 ; horaires intermédiaires à trouver.','minuit':'Frise proportionnelle d’un documentaire commençant à 23 h 40 et franchissant minuit ; fin et durées intermédiaires à trouver.'}
 rs={'lire':'Réponses en vert : 09 h 25 le matin et 21 h 25 le soir, pour la même position des aiguilles.','placer':'Aiguilles ajoutées en vert : 17 h 50, grande aiguille sur 10 et petite proche de 6.','convertir':'Bande de 185 minutes décomposée en vert : trois heures de 60 minutes et 5 minutes restantes, soit 3 h 05 min.','comparer':'Barres proportionnelles et valeurs vertes : A 85 min, B 95 min, C 100 min, ordre croissant A, B, C.','duree':'Paliers corrigés en vert : 8 h 52, 9 h 00, 11 h 00 et 11 h 37 ; durée totale 2 h 45 min.','voyage':'Arrivées ajoutées en vert sur la frise : 9 h 14 à la première gare, 10 h 02 à la seconde ; durée totale 2 h 16 min.','depart':'Départ 8 h 23 et arrivée souhaitée 9 h 00 ajoutés en vert, avant le rendez-vous de 9 h 10.','cinema':'Paliers complétés en vert : fin du film 16 h 35, arrivée à l’arrêt 16 h 50 ; le bus de 16 h 45 est manqué.','bus':'Planning complété en vert : 7 h 10, 7 h 30, 7 h 50, 8 h 10, 8 h 30 ; cinq départs et quatre intervalles.','minuit':'Frise complétée en vert : vingt minutes jusqu’à minuit, puis quinze minutes ; fin 00 h 15 le lendemain.'}
 for id,stem in {4482:'lire',4487:'placer',4483:'convertir',4488:'comparer',4484:'duree',4489:'voyage',4494:'depart',4495:'cinema',4491:'bus',4496:'minuit'}.items():C['exercices'][str(id)]={str(j):{'fichier':stem+suf+'.png','alt':ds[stem] if j==1 else rs[stem]} for j,suf in [(1,'_enonce'),(2,'_corrige')]}
 for k,(n,a) in {'7':('325_cours_quarts','Cadran partagé en quatre quarts d’heure : quinze, trente, quarante-cinq et soixante minutes'),'8':('325_cours_digital','Affichages 06:35 le matin et 18:35 le soir pour la même position des aiguilles'),'9':('325_cours_reculer','Paliers sans échelle : douze heures vingt-cinq, treize heures, treize heures cinq ; on recule de cinq puis de trente-cinq minutes')}.items():C['cours']['326'][k]={'fichier':n+'.png','alt':a}
 for k,a in {4482:'Horloge verte indiquant trois heures cinquante le matin ou quinze heures cinquante',4487:'Cadran avec la grande aiguille sur 3 et la petite un peu après 8 : huit heures quinze',4483:'Bande de deux cent cinquante minutes : quatre heures de soixante minutes et dix minutes',4488:'Barres de cent vingt-cinq et cent vingt minutes : écart de cinq minutes',4484:'Paliers de dix heures quarante-huit à douze heures quinze : douze minutes, une heure, quinze minutes',4489:'Paliers de quinze heures trente-cinq à dix-huit heures quinze : deux heures, vingt-cinq minutes, quinze minutes',4494:'Paliers sans échelle : départ treize heures trente-cinq, arrivée quatorze heures, rendez-vous quatorze heures cinq',4495:'Paliers : film de vingt heures trente à vingt-deux heures vingt, marche jusqu’à vingt-deux heures vingt-huit, bus de vingt-deux heures trente pris',4491:'Frise de neuf heures à dix heures : cinq départs espacés de quinze minutes, quatre intervalles',4496:'Frise passant par minuit : de vingt-deux heures cinquante à zéro heure vingt-cinq le lendemain'}.items():C['exercices'][str(k)]['3']={'fichier':f'325_q4_{k}.png','alt':a}
 C['fiches']['264']['2']={'fichier':'325_cours_quarts.png','alt':'Cadran partagé en quarts d’heure : quinze, trente, quarante-cinq et soixante minutes'}
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2)+'\n',encoding='utf8')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
