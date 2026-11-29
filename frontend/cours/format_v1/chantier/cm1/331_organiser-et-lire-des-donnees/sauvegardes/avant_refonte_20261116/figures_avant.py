from pathlib import Path
import json
B='otNavy';G='otGreenDark';O='otOrange'
def n(x,y,t,c=B):return rf'\node[text={c}] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(a,b,c=B,opt=''):return rf'\draw[{c},line width=.85pt{","+opt if opt else ""}] ({a[0]:.6f},{a[1]:.6f})--({b[0]:.6f},{b[1]:.6f});'
def rect(x,y,w,h,c=B):return rf'\draw[{c},fill={c}!12,line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def dot(x,y,c=B,square=False):return rf'\draw[{c},line width=.9pt] ({x-.085:.6f},{y-.085:.6f}) rectangle ({x+.085:.6f},{y+.085:.6f});' if square else rf'\fill[{c}] ({x:.6f},{y:.6f}) circle (.055);'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def xpos(i,count):return .75+i*4.35/(count-1)
def ypos(v,top):return v/top*4.2
def axes(title,cats,unit,top,step,xunit):
 L=[n(2.5,6.1,title),n(2.5,5.4,unit),line((0,0),(0,4.8),opt='->'),line((0,0),(5.7,0),opt='->')]
 for v in range(0,top+1,step):
  y=ypos(v,top);L += [line((-.08,y),(0,y)),n(-.45,y,str(v))]
 for i,lab in enumerate(cats):
  x=xpos(i,len(cats));L += [line((x,0),(x,-.1)),n(x,-.5,lab)]
 L += [n(2.6,-1.15,xunit)]
 return L
SPECS={
 'cours_barres':dict(title='Présences à l’atelier',cats=['Lun.','Mar.','Mer.'],unit='Nombre de personnes',vals=[5,15,10],top=20,step=5,xunit='Jour'),
 'fiche_barres':dict(title='Lire une échelle',cats=['Lun.','Mar.','Mer.'],unit='Nombre de personnes',vals=[5,15,10],top=20,step=5,xunit='Jour'),
 'enquete':dict(title='Trajet principal vers l’école',cats=['Pied','Vélo','Bus'],unit='Nombre d’élèves',vals=[5,3,2],top=6,step=1,xunit='Moyen de transport'),
 'prets':dict(title='Prêts de la bibliothèque',cats=['Lun.','Mar.','Mer.','Jeu.'],unit='Nombre de prêts',vals=[6,10,4,12],top=14,step=2,xunit='Jour'),
 'fruits':dict(title='Fruit préféré',cats=['Pomme','Fraise','Cerise','Banane'],unit='Nombre d’élèves',vals=[7,9,5,4],top=10,step=1,xunit='Fruit'),
 'tickets':dict(title='Tickets vendus',cats=['Lun.','Mar.','Mer.'],unit='Nombre de tickets',vals=[8,12,6],top=14,step=2,xunit='Jour'),
 'classes':dict(title='Élèves participant à la sortie',cats=['CM1A','CM1B','CM1C'],unit='Nombre d’élèves',vals=[18,20,22],top=24,step=2,xunit='Classe'),
 'collecte':dict(title='Collecte de livres',cats=['Lun.','Mar.','Mer.','Jeu.'],unit='Nombre de livres',vals=[15,25,10,20],top=30,step=5,xunit='Jour'),
 'cours_points':dict(title='Hauteur d’une plante',cats=['1','2','3','4'],unit='Hauteur en cm',vals=[3,5,9,11],top=12,step=1,xunit='Semaine'),
 'chiot':dict(title='Masse du chiot',cats=['2','4','6','8'],unit='Masse en kg',vals=[2,3,5,6],top=7,step=1,xunit='Âge en semaines'),
 'plante':dict(title='Hauteur de la plante',cats=['1','2','3','4','5'],unit='Hauteur en cm',vals=[4,6,8,10,14],top=16,step=2,xunit='Semaine')}
def graph(key,corr=False,blank=False,points=False,connect=False,wrong=False,notes=()):
 spec=SPECS[key];s={k:v for k,v in spec.items() if k!='vals'};L=axes(**s);vs=spec['vals'];col=G if corr else B;pts=[]
 if not blank:
  for i,v in enumerate(vs):
   if wrong and i==1:v=10
   x=xpos(i,len(vs));y=ypos(v,spec['top']);pts.append((x,y))
   if not points:L += [rect(x-.27,0,.54,y,col)]
   else:L += [dot(x,y,col)]
   if corr and not points:L += [n(x,y+.3,str(v),G)]
  if connect:
   for a,b in zip(pts,pts[1:]):L += [line(a,b,col)]
 for j,t in enumerate(notes):L += [n(2.5,-2-j*.65,t,G)]
 return pic(L)
DUAL={'cours_deux':dict(cats=['1','2','3'],a=[4,8,10],b=[6,6,10],top=12,step=2,title='Jeunes pousses des deux groupes',unit='Nombre de pousses',xunit='Semaine',legend=['Groupe A','Groupe B']), 'villes':dict(cats=['Hiver','Print.','Été','Autom.'],a=[8,12,18,12],b=[4,14,24,12],top=28,step=4,title='Températures des deux villes',unit=r'Température en $^\circ$C',xunit='Saison',legend=['Rive','Mont'])}
def dual(key,corr=False):
 d=DUAL[key];L=axes(d['title'],d['cats'],d['unit'],d['top'],d['step'],d['xunit'])
 for vs,col,square in [(d['a'],B,False),(d['b'],O,True)]:
  pts=[(xpos(i,len(vs)),ypos(v,d['top'])) for i,v in enumerate(vs)]
  for a,b in zip(pts,pts[1:]):L.append(line(a,b,col))
  for x,y in pts:L.append(dot(x,y,col,square))
 for j,(lab,col,square) in enumerate(zip(d['legend'],[B,O],[False,True])):
  y=-1.9-j*.75;L += [line((.7,y),(1.5,y),col),dot(1.1,y,col,square),n(3,y,lab,col)]
 if corr:
  notes=['Semaine 2 : A 8, B 6 ; écart 2','Semaine 3 : 10 dans chaque groupe'] if key=='cours_deux' else [r'Été : Mont 24, Rive 18 $^\circ$C',r'Hiver : Rive 8, Mont 4 $^\circ$C','Écarts : Rive 10, Mont 20 degrés']
  for j,t in enumerate(notes):L += [n(2.5,-3.6-j*.65,t,G)]
 return pic(L)
def count():
 L=[n(2.2,6,'Huit réponses, une par personne')]
 for y,count,lab in [(4,3,'Dessin'),(2,1,'Théâtre'),(0,4,'Musique')]:
  L += [n(2.2,y+.8,lab)]
  for i in range(count):L += [dot(1+i*.7,y,G)]
 L += [n(2.2,-.9,'3 + 1 + 4 = 8 réponses',G)]
 return pic(L)
FIGURES={'cours_comptage':count(),'cours_barres':graph('cours_barres',True),'cours_points':graph('cours_points',True,points=True,connect=True,notes=['Mesures : 3, 5, 9 et 11 cm','Augmentation : 8 cm']),'cours_deux':dual('cours_deux',True),'fiche_barres':graph('fiche_barres',True,notes=['Un intervalle : 5 personnes'])}
for corr in [False,True]:
 suf='_corrige' if corr else '_enonce'
 FIGURES['enquete'+suf]=graph('enquete',corr,blank=not corr,notes=['Total : 10 réponses'] if corr else [])
 FIGURES['prets'+suf]=graph('prets',corr,notes=['Total : 32 prêts ; écart jeudi-lundi : 6'] if corr else [])
 FIGURES['fruits'+suf]=graph('fruits',corr,blank=not corr,notes=['25 réponses ; fraise en tête','9 choix : moins de la moitié'] if corr else [])
 FIGURES['chiot'+suf]=graph('chiot',corr,blank=not corr,points=True,notes=['Mesures : 2, 3, 5 et 6 kg','Augmentation : 4 kg'] if corr else [])
 FIGURES['tickets'+suf]=graph('tickets',corr,wrong=not corr,notes=['Mardi : 12 ; total : 26 tickets'] if corr else [])
 FIGURES['plante'+suf]=graph('plante',corr,points=True,connect=True,notes=['Mesures : 4, 6, 8, 10 et 14 cm','Plus grand gain : 4 cm, semaines 4–5'] if corr else [])
 FIGURES['villes'+suf]=dual('villes',corr)
 FIGURES['classes'+suf]=graph('classes',corr,notes=['60 élèves ; billets : 240 euros','CM1C : 11 élèves n’ont pas payé'] if corr else [])
 FIGURES['collecte'+suf]=graph('collecte',corr,notes=['70 collectés ; 63 en bon état','6 cartons complets ; reste 3 livres'] if corr else [])
if __name__=='__main__':
 C={'cours':{'332':{}},'fiches':{'270':{}},'exercices':{}}
 course=[('cours_comptage','Comptage de huit réponses représentées par des points : dessin 3, théâtre 1, musique 4.'),('cours_barres','Diagramme de présences à l’atelier, 5 lundi, 15 mardi, 10 mercredi ; graduation de cinq en cinq.'),('cours_points','Courbe reliant les mesures hebdomadaires de plante 3, 5, 9 et 11 cm ; augmentation de 8 cm.'),('cours_deux','Deux courbes de jeunes pousses, A 4, 8, 10 et B 6, 6, 10 ; légende ronds bleus et carrés orange.')]
 for i,(stem,alt) in enumerate(course,1):C['cours']['332'][str(i)]={'fichier':stem+'.png','alt':alt}
 C['fiches']['270']['1']={'fichier':'fiche_barres.png','alt':'Barres des présences 5, 15 et 10 ; une graduation verticale représente cinq personnes.'}
 for oid,stem,description in [(4576,'enquete','Trajets principaux pied, vélo, bus ; axes d’effectifs'),(4574,'prets','Prêts par jour, lundi à jeudi ; échelle de deux prêts'),(4572,'fruits','Fruits préférés, pomme, fraise, cerise, banane ; axe de un en un'),(4575,'chiot','Masse d’un chiot selon son âge de deux à huit semaines ; points à placer'),(4579,'tickets','Tickets vendus : copie du diagramme incorrecte à comparer au tableau'),(4580,'plante','Courbe des mesures de hauteur d’une plante aux semaines une à cinq'),(4584,'villes','Deux courbes de températures saisonnières, Rive en ronds bleus et Mont en carrés orange'),(4583,'classes','Effectifs des CM1A, CM1B et CM1C pour une sortie ; axe gradué de deux en deux'),(4586,'collecte','Livres collectés du lundi au jeudi ; axe gradué de cinq en cinq')]:
  C['exercices'][str(oid)]={str(i):{'fichier':stem+suf+'.png','alt':description+(' ; compléments de correction en vert.' if i==2 else ' ; sans ajout de réponse aux questions.')} for i,suf in [(1,'_enonce'),(2,'_corrige')]}
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
