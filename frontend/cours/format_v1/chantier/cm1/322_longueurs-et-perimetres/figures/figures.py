from pathlib import Path
import json
B='otNavy';G='otGreenDark';FIGURES={}
def node(x,y,t,c=B):return rf'\node[text={c}] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,xx,yy,c=B,opts=''):return rf'\draw[{c},line width=.85pt{","+opts if opts else ""}] ({x:.6f},{y:.6f})--({xx:.6f},{yy:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def box(x,y,w,h,c=B):return rf'\draw[{c},fill={c}!8,line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def units(corr=False):
 L=[node(0,1.2,'km'),node(2,1.2,'hm'),node(4,1.2,'dam'),node(6,1.2,'m'),node(0,-1,'dm'),node(2,-1,'cm'),node(4,-1,'mm')]
 for a,b in [(0,2),(2,4),(4,6)]:L += [line(a+.4,1.2,b-.5,1.2,opts='->'),node((a+b)/2,1.85,r'$\times10$')]
 L += [line(6,.8,6,-.3),line(6,-.3,0,-.3),line(0,-.3,0,-.65,opts='->'),node(3,.2,r'$\times10$'),line(.4,-1,1.5,-1,opts='->'),line(2.4,-1,3.5,-1,opts='->'),node(1,-1.7,r'$\times10$'),node(3,-1.7,r'$\times10$')]
 if corr:L += [node(3,-2.7,'1 m = 10 dm = 100 cm = 1 000 mm',G)]
 return pic(L)
def band(corr=False,course=False):
 if course:
  L=[node(2.6,1.65,'Une même longueur : 2,35 m'),box(0,0,5.64,.65),line(2.4,0,2.4,.65),line(4.8,0,4.8,.65),node(1.2,.325,'1 m'),node(3.6,.325,'1 m'),node(5.22,1.0,'35 cm'),node(2.8,-.85,'200 cm + 35 cm = 235 cm',G)]
 else:
  L=[node(2.8,1.1,'Une bande entière : 1 m')]
  for j in range(4):L += [box(j*1.4,0,1.4,.65,G if corr and j<3 else B),node(j*1.4+.7,.325,'25 cm' if corr else '?',G if corr else B)]
  if corr:L += [node(2.8,-.85,'Trois quarts : 75 cm',G)]
 return pic(L)
def ruler(corr=False,course=False):
 start,end=(12,64) if course else (13,68);scale=.095;L=[node(3.3,2.1,'Lire les graduations, sans mesurer l’écran')]
 L += [line(0,0,70*scale,0)]
 for mm in range(71):
  h=.38 if mm%10==0 else (.26 if mm%5==0 else .15)
  L.append(line(mm*scale,0,mm*scale,h))
  if mm%10==0:L.append(node(mm*scale,-.4,str(mm//10)))
 L += [node(7.2,-.4,'cm'),line(start*scale,.95,end*scale,.95,'red!70!black'),line(start*scale,.78,start*scale,1.12,'red!70!black'),line(end*scale,.78,end*scale,1.12,'red!70!black'),line(start*scale,.7,start*scale,.04,opts='dashed'),line(end*scale,.7,end*scale,.04,opts='dashed'),node(start*scale,1.45,'1,2' if course else '1,3'),node(end*scale,1.45,'6,4' if course else '6,8')]
 if corr:L += [node(3.3,-1.2,'64 − 12 = 52 mm = 5,2 cm' if course else '6,8 − 1,3 = 5,5 cm',G)]
 return pic(L)
def rectangle(w,h,corr=False,kind='ordinary',course=False):
 # Géométrie proportionnelle sauf le jardin, annoncé sans échelle.
 scale=min(5.0/w,3.2/h);ww=w*scale;hh=h*scale
 fw=lambda v:str(v).replace('.',',').removesuffix(',0')
 a=fw(w)+' cm';b=fw(h)+' cm';title='Suivre les quatre côtés';res='Contour : '+' + '.join([fw(w),fw(h),fw(w),fw(h)])+' = '+fw(2*(w+h))+' cm'
 if kind=='garden':a='12,5 m';b='8 m';title='Croquis sans échelle';res='Grillage : 39,5 m'
 if kind=='unknown':a='7 cm';b='4,5 cm' if corr else '?';title='Contour imposé : 23 cm';res='7 + 4,5 + 7 + 4,5 = 23 cm'
 L=[node(ww/2,hh+1.45,title)]
 if kind=='garden':
  gap=ww*1.5/w;xx=ww*.36
  L += [line(0,0,xx,0,G if corr else B),line(xx+gap,0,ww,0,G if corr else B),line(xx,0,xx+gap,0,opts='dashed'),node(xx+gap/2,-.7,'Portail : 1,5 m')]
 else:L += [line(0,0,ww,0,G if corr else B),node(ww/2,-.55,a)]
 L += [line(ww,0,ww,hh,G if corr else B),line(ww,hh,0,hh,G if corr else B),line(0,hh,0,0,G if corr else B),node(ww/2,hh+.5,a),node(ww+.85,hh/2,b,G if corr and kind=='unknown' else B),node(-.85,hh/2,b,G if corr and kind=='unknown' else B)]
 if kind=='unknown':L += [node(-.2,-.2,'A'),node(ww+.2,-.2,'B'),node(ww+.2,hh+.2,'C'),node(-.2,hh+.2,'D')]
 if corr:L.append(node(ww/2,-1.5,res,G))
 return pic(L)
def triangle(corr=False):
 L=[node(1.7,4.5,'Construire et mesurer sur papier'),line(0,0,3,0),line(3,0,3,4),line(3,4,0,0,G if corr else B),line(2.7,0,2.7,.3),line(2.7,.3,3,.3),node(1.5,-.5,'3 cm'),node(3.75,2,'4 cm'),node(.65,2.3,'5 cm' if corr else '?',G if corr else B),node(-.3,-.15,'A'),node(3.3,-.25,'B'),node(3.35,4.15,'C')]
 if corr:L.append(node(1.5,-1.4,'Contour : 3 + 4 + 5 = 12 cm',G))
 return pic(L)
def reports(corr=False,course=False):
 vals1=[2,2.5,3] if course else [3,4,5];vals2=[2.5,1,2.5,1] if course else [3.5,2,3.5,2];s=.65 if course else .42
 L=[node(2.6,2,'Reporter les côtés bout à bout')]
 for y,vals,label in [(0,vals1,'Triangle'),(-2.3,vals2,'Rectangle')]:
  L += [node(2.6,y+1.05,label),line(0,y,5.5,y,opts='->'),node(0,y-.5,'O' if y==0 else "O'")]
  if corr:
   x=0
   for v in vals:
    xx=x+v*s;L += [line(x,y,xx,y,G),line(x,y-.15,x,y+.15,G),line(xx,y-.15,xx,y+.15,G),node((x+xx)/2,y+.55,str(v).replace('.',',')+' cm',G)];x=xx
   L += [node(x,y-.6,str(sum(vals)).replace('.',',').removesuffix(',0')+' cm',G)]
  else:L += [node(2.6,y+.5,'Reports à construire sur papier')]
 return pic(L)
def tags(corr=False):
 L=[node(2,2.7,'Comparer après conversion')]
 for j,(a,b) in enumerate([('A : 0,6 m','A : 60 cm'),('B : 58 cm','B : 58 cm'),('C : 0,05 dam','C : 50 cm'),('D : 0,7 m','D : 70 cm')]):
  y=1.65-j*.95;L += [box(0,y-.28,4.2,.65,G if corr else B),node(2.1,y+.045,b if corr else a,G if corr else B)]
 if corr:L += [node(2.1,-2.25,'C < B < A < D',G)]
 return pic(L)
def equal(corr=False):
 s=.75;L=[node(1.125,2.85,'Carré'),node(4.9,2.85,'Rectangle'),box(0,0,3*s,3*s),box(3.4,0,4*s,2*s),node(1.125,-.5,'3 cm'),node(-.6,1.125,'3 cm'),node(4.9,-.5,'4 cm'),node(7.0,.75,'2 cm')]
 if corr:L += [node(1.125,-1.25,'Contour : 12 cm',G),node(4.9,-1.25,'Contour : 12 cm',G),node(3.2,-2.1,'Même périmètre, formes différentes',G)]
 return pic(L)
def chain_fig():
 L=[node(3,1.9,'Du kilomètre au mètre')]
 for j,(u,v) in enumerate([('km','1 km'),('hm','10 hm'),('dam','100 dam'),('m','1 000 m')]):
  L += [node(j*2,0,u),node(j*2,-.75,v,G)]
  if j<3:L += [line(j*2+.4,0,j*2+1.5,0,opts='->'),node(j*2+1,.65,r'$\times10$')]
 L.append(node(3,-1.6,'Une même longueur, quatre écritures',G))
 return pic(L)
def ruler2(start,end,a,b,res):
 scale=.095;L=[node(3.3,2.1,'Lire les graduations, sans mesurer l’écran'),line(0,0,70*scale,0)]
 for mm in range(71):
  h=.38 if mm%10==0 else (.26 if mm%5==0 else .15)
  L.append(line(mm*scale,0,mm*scale,h))
  if mm%10==0:L.append(node(mm*scale,-.4,str(mm//10)))
 L += [node(7.2,-.4,'cm'),line(start*scale,.95,end*scale,.95,G),line(start*scale,.78,start*scale,1.12,G),line(end*scale,.78,end*scale,1.12,G),line(start*scale,.7,start*scale,.04,opts='dashed'),line(end*scale,.7,end*scale,.04,opts='dashed'),node(start*scale,1.45,a),node(end*scale,1.45,b),node(3.3,-1.2,res,G)]
 return pic(L)
def band_fig(parts,title,res):
 tot=sum(w for w,l in parts);k=5.6/tot;L=[node(2.8,1.1,title)];x=0
 for w,l in parts:
  L += [box(x,0,w*k,.65,G),node(x+w*k/2,.325,l,G)];x+=w*k
 L.append(node(2.8,-.85,res,G))
 return pic(L)
def tags2(items,res):
 L=[node(2.1,2.7,'Comparer après conversion')]
 for j,(a,b) in enumerate(items):
  y=1.65-j*.95;L += [box(0,y-.28,4.2,.65,G),node(2.1,y+.045,a if a.endswith(b) else a+' = '+b,G)]
 L.append(node(2.1,1.65-len(items)*.95+.05,res,G))
 return pic(L)
def rect_fig(w,h,top,side,title,res,gate=None,side_green=False):
 scale=min(4.6/w,3.0/h);ww=w*scale;hh=h*scale;L=[node(ww/2,hh+1.45,title)]
 if gate:
  gap=max(ww*gate/w,.9);xx=ww*.36
  L += [line(0,0,xx,0,G),line(xx+gap,0,ww,0,G),line(xx,0,xx+gap,0,opts='dashed'),node(xx+gap/2,-.6,'Portail : '+str(gate).replace('.',',')+' m')]
 else:L += [line(0,0,ww,0,G),node(ww/2,-.5,top)]
 L += [line(ww,0,ww,hh,G),line(ww,hh,0,hh,G),line(0,hh,0,0,G),node(ww/2,hh+.5,top),node(ww+.85,hh/2,side,G if side_green else B),node(-.85,hh/2,side,G if side_green else B),node(ww/2,-1.35,res,G)]
 return pic(L)
def reports2(rows,s,title='Reporter les côtés bout à bout'):
 m=max(sum(v) for _,v in rows)*s+.5;L=[node(m/2,2,title)]
 for i,(label,vals) in enumerate(rows):
  y=-2.3*i;L += [node(m/2,y+1.05,label),line(0,y,m,y,opts='->'),node(0,y-.5,'O' if i==0 else "O'")];x=0
  for v in vals:
   xx=x+v*s;L += [line(x,y,xx,y,G),line(x,y-.15,x,y+.15,G),line(xx,y-.15,xx,y+.15,G),node((x+xx)/2,y+.55,str(v).replace('.',',')+' cm',G)];x=xx
  L.append(node(x,y-.6,str(sum(vals)).replace('.',',').removesuffix(',0')+' cm',G))
 return pic(L)
def equal2():
 s=.55;L=[node(1.1,2.8,'Carré'),node(5.05,2.8,'Rectangle'),box(0,0,4*s,4*s),box(3.4,0,6*s,2*s),node(1.1,-.5,'4 cm'),node(-.6,1.1,'4 cm'),node(5.05,-.5,'6 cm'),node(7.25,.55,'2 cm'),node(1.1,-1.25,'Contour : 16 cm',G),node(5.05,-1.25,'Contour : 16 cm',G),node(3.3,-2.1,'Même périmètre, formes différentes',G)]
 return pic(L)

FIGURES={'cours_unites':units(),'cours_bande':band(True,True),'cours_regle':ruler(True,True),'cours_contour':rectangle(6,2.5,True,course=True),'cours_compas':reports(True,True),'fiche_compas':reports(True,True)}
for stem,fun in [('unites',units),('regle',ruler),('conversions',band),('comparer',tags),('mesurer',triangle),('compas',reports),('jardin',lambda corr=False:rectangle(12.5,8,corr,'garden')),('photo',lambda corr=False:rectangle(18,12,corr)),('formes',equal),('cadre',lambda corr=False:rectangle(7,4.5,corr,'unknown'))]:
 for corr in [False,True]:FIGURES[stem+('_corrige' if corr else '_enonce')]=fun(corr)
FIGURES['322_cours_demi_km']=band_fig([(1,'500 m'),(1,'500 m')],'Un kilomètre partagé en deux','Un demi-kilomètre : 500 m')
FIGURES['322_cours_carre']=rect_fig(4,4,'4 cm','4 cm','Un carré : quatre côtés égaux','4 + 4 + 4 + 4 = 16 cm')
FIGURES['322_cours_retrouver']=rect_fig(5,4,'5 cm','4 cm','Contour imposé : 18 cm','18 − 10 = 8 ; 8 ÷ 2 = 4 cm',side_green=True)
FIGURES['322_q4_4437']=chain_fig()
FIGURES['322_q4_4438']=ruler2(7,43,'0,7','4,3','4,3 − 0,7 = 3,6 cm = 36 mm')
FIGURES['322_q4_4439']=band_fig([(1,'1 m = 100 cm'),(.5,'50 cm')],'Une même longueur : 1,5 m','100 cm + 50 cm = 150 cm')
FIGURES['322_q4_4442']=tags2([('E : 1,2 m','120 cm'),('F : 115 cm','115 cm'),('G : 0,13 dam','130 cm')],'F < E < G')
FIGURES['322_q4_4443']=rect_fig(3.5,3.5,'3,5 cm','3,5 cm','Un carré à mesurer','Contour : 14 cm')
FIGURES['322_q4_4440']=reports2([('Triangle',[3,4,5]),('Carré',[2.5,2.5,2.5,2.5])],.6)
FIGURES['322_q4_4451']=rect_fig(9,9,'9 m','9 m','Croquis sans échelle','Grillage : 36 − 1,2 = 34,8 m',gate=1.2)
FIGURES['322_q4_4444']=rect_fig(13,13,'13 cm','13 cm','Une photo carrée','Contour : 52 cm')
FIGURES['322_q4_4450']=equal2()
FIGURES['322_q4_4449']=rect_fig(9,6,'9 cm','6 cm','Contour imposé : 30 cm','9 + 6 + 9 + 6 = 30 cm',side_green=True)

if __name__=='__main__':
 C={'cours':{'323':{}},'fiches':{'261':{}},'exercices':{}}
 labels={'cours_unites':'Frise des unités de longueur, du kilomètre au millimètre, avec les échanges par dix.','cours_bande':'Bande représentant 2,35 mètres décomposés en deux mètres et 35 centimètres, soit 235 centimètres.','cours_regle':'Règle graduée en millimètres : segment de 12 à 64 millimètres, longueur 52 millimètres en vert.','cours_contour':'Rectangle proportionné de 6 cm sur 2,5 cm ; contour complété en vert, périmètre 17 cm.','cours_compas':'Reports successifs des côtés : triangle de périmètre 7,5 cm et rectangle de périmètre 7 cm.','fiche_compas':'Comparaison des périmètres avec des reports bout à bout depuis la même origine : 7,5 cm contre 7 cm.'}
 for j,k in enumerate(['cours_unites','cours_bande','cours_regle','cours_contour','cours_compas'],1):C['cours']['323'][str(j)]={'fichier':k+'.png','alt':labels[k]}
 C['fiches']['261']['1']={'fichier':'fiche_compas.png','alt':labels['fiche_compas']}
 descriptions={'unites':'Unités de longueur classées du kilomètre au millimètre et relations successives par dix.','regle':'Segment entre les graduations 1,3 cm et 6,8 cm, sur une règle graduée au millimètre.','conversions':'Bande d’un mètre partagée en quatre parts égales pour chercher les quarts de mètre.','comparer':'Quatre étiquettes A, B, C, D avec des longueurs dans des unités différentes.','mesurer':'Croquis du triangle ABC rectangle en B : AB mesure 3 cm, BC mesure 4 cm, AC reste à mesurer sur papier.','compas':'Deux lignes de même origine O pour reporter les côtés du triangle et du rectangle sur papier.','jardin':'Jardin rectangulaire de 12,5 m sur 8 m avec une ouverture de 1,5 m pour le portail ; croquis sans échelle.','photo':'Photo rectangulaire proportionnée de 18 cm sur 12 cm, contour à décorer.','formes':'Carré de côté 3 cm et rectangle de 4 cm sur 2 cm dessinés à la même échelle.','cadre':'Rectangle ABCD de périmètre imposé 23 cm, avec deux côtés de 7 cm et deux côtés à trouver.'}
 answers={'unites':'Équivalences en vert : 1 mètre, 10 décimètres, 100 centimètres et 1 000 millimètres.','regle':'Longueur ajoutée en vert : 6,8 moins 1,3 font 5,5 centimètres.','conversions':'Chaque quart vaut 25 centimètres ; trois quarts valent 75 centimètres, indiqués en vert.','comparer':'Conversions en vert : A 60 cm, B 58 cm, C 50 cm, D 70 cm ; ordre C, B, A, D.','mesurer':'AC mesuré environ 5 cm, ajouté en vert ; périmètre du triangle environ 12 cm.','compas':'Reports verts : triangle 3 + 4 + 5 = 12 cm, rectangle 3,5 + 2 + 3,5 + 2 = 11 cm.','jardin':'Grillage en vert sur le contour sauf l’ouverture ; longueur nécessaire 39,5 mètres.','photo':'Contour complété en vert ; périmètre 60 centimètres.','formes':'Les deux périmètres valent 12 centimètres, résultat indiqué en vert pour deux formes différentes.','cadre':'Côtés inconnus complétés en vert : 4,5 cm chacun ; contour 7 + 4,5 + 7 + 4,5 = 23 cm.'}
 C['fiches']['261']['1']['alt']='Comparaison de deux périmètres par reports bout à bout, avec les départs O et O prime alignés verticalement : 7,5 cm contre 7 cm.'
 descriptions['compas']='Deux lignes parallèles avec les départs O et O prime alignés verticalement, pour reporter les côtés du triangle et du rectangle sur papier.'
 for id,stem in {4437:'unites',4438:'regle',4439:'conversions',4442:'comparer',4443:'mesurer',4440:'compas',4451:'jardin',4444:'photo',4450:'formes',4449:'cadre'}.items():
  C['exercices'][str(id)]={str(j):{'fichier':stem+suffix+'.png','alt':descriptions[stem] if j==1 else answers[stem]} for j,suffix in [(1,'_enonce'),(2,'_corrige')]}
 for k,(n,a) in {'6':('322_cours_demi_km','Bande d’un kilomètre partagée en deux moitiés de cinq cents mètres'),'7':('322_cours_carre','Carré de quatre centimètres de côté, contour vert de seize centimètres'),'8':('322_cours_retrouver','Rectangle de périmètre dix-huit centimètres : deux côtés de cinq centimètres et deux côtés verts de quatre centimètres')}.items():C['cours']['323'][k]={'fichier':n+'.png','alt':a}
 for k,a in {4437:'Chaîne des unités du kilomètre au mètre : un kilomètre égale dix hectomètres, cent décamètres, mille mètres',4438:'Règle graduée : segment vert de zéro virgule sept à quatre virgule trois centimètres, longueur trois virgule six centimètres',4439:'Bande d’un mètre cinquante : un mètre et cinquante centimètres, soit cent cinquante centimètres',4442:'Trois étiquettes converties en centimètres : cent vingt, cent quinze et cent trente ; ordre F, E, G',4443:'Carré de trois virgule cinq centimètres de côté, contour vert de quatorze centimètres',4440:'Reports bout à bout : triangle douze centimètres, carré dix centimètres',4451:'Jardin carré de neuf mètres de côté avec un portail de un virgule deux mètre ; grillage trente-quatre virgule huit mètres',4444:'Photo carrée de treize centimètres de côté, contour vert de cinquante-deux centimètres',4450:'Carré de quatre centimètres et rectangle de six centimètres sur deux : même périmètre de seize centimètres',4449:'Rectangle de périmètre trente centimètres : deux côtés de neuf centimètres et deux côtés verts de six centimètres'}.items():C['exercices'][str(k)]['3']={'fichier':f'322_q4_{k}.png','alt':a}
 C['fiches']['261']['2']={'fichier':'cours_unites.png','alt':'Frise des unités de longueur, du kilomètre au millimètre, avec les échanges par dix'}
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2)+'\n',encoding='utf8')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
