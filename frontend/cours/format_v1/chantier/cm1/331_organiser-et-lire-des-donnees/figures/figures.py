from pathlib import Path
import json
B='otNavy';G='otGreenDark';O='otOrange'
def n(x,y,t,c=B):return rf'\node[text={c}] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(a,b,c=B,opt=''):return rf'\draw[{c},line width=.85pt{","+opt if opt else ""}] ({a[0]:.6f},{a[1]:.6f})--({b[0]:.6f},{b[1]:.6f});'
def rect(x,y,w,h,c=B):return rf'\draw[{c},fill={c}!12,line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def dot(x,y,c=B,square=False):return rf'\draw[{c},line width=.9pt] ({x-.085:.6f},{y-.085:.6f}) rectangle ({x+.085:.6f},{y+.085:.6f});' if square else rf'\fill[{c}] ({x:.6f},{y:.6f}) circle (.09);'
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
SPECS.update({
 'cours_echelle':dict(title='Lire une barre',cats=['Équipe A','Équipe B'],unit='Nombre de points',vals=[14,8],top=16,step=2,xunit='Équipe'),
 'q_enquete':dict(title='Une autre enquête',cats=['Pied','Vélo','Bus'],unit='Nombre d’élèves',vals=[4,5,3],top=6,step=1,xunit='Moyen de transport'),
 'q_prets':dict(title='Prêts sur cinq jours',cats=['Lun.','Mar.','Mer.','Jeu.','Ven.'],unit='Nombre de prêts',vals=[6,10,4,12,8],top=14,step=2,xunit='Jour'),
 'q_fruits':dict(title='Après trois choix de plus',cats=['Pomme','Fraise','Cerise','Banane'],unit='Nombre d’élèves',vals=[7,9,5,7],top=10,step=1,xunit='Fruit'),
 'q_chiot':dict(title='Masse du chiot',cats=['2','4','6','8','10'],unit='Masse en kg',vals=[2,3,5,6,7],top=8,step=1,xunit='Âge en semaines'),
 'q_tickets':dict(title='Tickets sur quatre jours',cats=['Lun.','Mar.','Mer.','Jeu.'],unit='Nombre de tickets',vals=[8,12,6,10],top=14,step=2,xunit='Jour'),
 'q_plante':dict(title='Hauteur de la plante',cats=['1','2','3','4','5','6'],unit='Hauteur en cm',vals=[4,6,8,10,14,16],top=18,step=2,xunit='Semaine'),
 'q_printemps':dict(title='Températures au printemps',cats=['Rive','Mont'],unit=r'Température en $^\circ$C',vals=[12,14],top=16,step=2,xunit='Ville'),
 'q_paye':dict(title='Classe CM1A : 18 élèves',cats=['Ont payé','À payer'],unit='Nombre d’élèves',vals=[9,9],top=12,step=2,xunit='Situation'),
 'q_collecte':dict(title='Collecte sur cinq jours',cats=['Lun.','Mar.','Mer.','Jeu.','Ven.'],unit='Nombre de livres',vals=[15,25,10,20,15],top=30,step=5,xunit='Jour')})
def table_fig(heads,rows,hl,notes,title):
 w=1.6;h=.65;L=[n(len(heads)*w/2,(len(rows)+1)*h+.7,title)]
 for j,hd in enumerate(heads):L += [rect(j*w,len(rows)*h,w,h),n(j*w+w/2,len(rows)*h+h/2,hd)]
 for i,row in enumerate(rows):
  y=(len(rows)-1-i)*h
  for j,v in enumerate(row):
   c=G if (i,j) in hl else B;L += [rect(j*w,y,w,h,c),n(j*w+w/2,y+h/2,str(v),c)]
 for k,tx in enumerate(notes):L.append(n(len(heads)*w/2,-.6-k*.6,tx,G))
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
FIGURES['331_cours_double']=table_fig(['Groupe','Dessin','Théâtre'],[['A',12,6],['B',9,8]],[(1,1)],['Ligne B et colonne Dessin : 9 personnes'],'Croiser une ligne et une colonne')
FIGURES['331_cours_echelle']=graph('cours_echelle',True,notes=['Un intervalle : 2 points','A : 7 intervalles, soit 14 points'])
FIGURES['331_cours_points_seuls']=graph('cours_points',True,points=True,notes=['Quatre mesures, une par semaine','Entre deux points : pas de mesure'])
FIGURES['331_q4_4576']=graph('q_enquete',True,notes=['Total : 4 + 5 + 3 = 12 réponses'])
FIGURES['331_q4_4573']=table_fig(['Classe','Menu A','Menu B','Menu C'],[['CM1',17,8,5],['CM2',14,12,4]],[(0,3),(1,3)],['Menu C : 5 + 4 = 9','Total : 51 + 9 = 60 élèves'],'Avec un menu C')
FIGURES['331_q4_4574']=graph('q_prets',True,notes=['Total : 32 + 8 = 40 prêts'])
FIGURES['331_q4_4572']=graph('q_fruits',True,notes=['Banane : 4 + 3 = 7, autant que la pomme'])
FIGURES['331_q4_4575']=graph('q_chiot',True,points=True,notes=['Semaine 10 : 7 kg','Depuis la semaine 8 : 7 − 6 = 1 kg'])
FIGURES['331_q4_4579']=graph('q_tickets',True,notes=['Total : 26 + 10 = 36 tickets'])
FIGURES['331_q4_4580']=graph('q_plante',True,points=True,connect=True,notes=['Semaine 6 : 16 cm','Gain semaines 5–6 : 2 cm'])
FIGURES['331_q4_4584']=graph('q_printemps',True,notes=['Écart : 14 − 12 = 2 degrés'])
FIGURES['331_q4_4583']=graph('q_paye',True,notes=['9 élèves × 4 euros = 36 euros'])
FIGURES['331_q4_4586']=graph('q_collecte',True,notes=['63 + 15 = 78 livres en bon état','7 cartons complets ; reste 8 livres'])

if __name__=='__main__':
 C={'cours':{'332':{}},'fiches':{'270':{}},'exercices':{}}
 course=[('cours_comptage','Comptage de huit réponses représentées par des points : dessin 3, théâtre 1, musique 4.'),('cours_barres','Diagramme de présences à l’atelier, 5 lundi, 15 mardi, 10 mercredi ; graduation de cinq en cinq.'),('cours_points','Courbe reliant les mesures hebdomadaires de plante 3, 5, 9 et 11 cm ; augmentation de 8 cm.'),('cours_deux','Deux courbes de jeunes pousses, A 4, 8, 10 et B 6, 6, 10 ; légende ronds bleus et carrés orange.')]
 for i,(stem,alt) in enumerate(course,1):C['cours']['332'][str(i)]={'fichier':stem+'.png','alt':alt}
 C['fiches']['270']['1']={'fichier':'fiche_barres.png','alt':'Barres des présences 5, 15 et 10 ; une graduation verticale représente cinq personnes.'}
 for oid,stem,description in [(4576,'enquete','Trajets principaux pied, vélo, bus ; axes d’effectifs'),(4574,'prets','Prêts par jour, lundi à jeudi ; échelle de deux prêts'),(4572,'fruits','Fruits préférés, pomme, fraise, cerise, banane ; axe de un en un'),(4575,'chiot','Masse d’un chiot selon son âge de deux à huit semaines ; points à placer'),(4579,'tickets','Tickets vendus : copie du diagramme incorrecte à comparer au tableau'),(4580,'plante','Courbe des mesures de hauteur d’une plante aux semaines une à cinq'),(4584,'villes','Deux courbes de températures saisonnières, Rive en ronds bleus et Mont en carrés orange'),(4583,'classes','Effectifs des CM1A, CM1B et CM1C pour une sortie ; axe gradué de deux en deux'),(4586,'collecte','Livres collectés du lundi au jeudi ; axe gradué de cinq en cinq')]:
  C['exercices'][str(oid)]={str(i):{'fichier':stem+suf+'.png','alt':description+(' ; compléments de correction en vert.' if i==2 else ' ; sans ajout de réponse aux questions.')} for i,suf in [(1,'_enonce'),(2,'_corrige')]}
 ck=list(C['cours'])[0]
 for k,(nm,a) in {'5':('331_cours_double','Tableau à double entrée : la case de la ligne B et de la colonne Dessin, en vert, vaut neuf'),'6':('331_cours_echelle','Diagramme gradué de deux en deux : la barre de l’équipe A atteint quatorze points'),'7':('331_cours_points_seuls','Quatre points de mesure de la hauteur d’une plante, sans ligne entre eux')}.items():C['cours'][ck][k]={'fichier':nm+'.png','alt':a}
 for k,a in {4576:'Barres vertes de quatre, cinq et trois élèves : douze réponses',4573:'Tableau avec une colonne Menu C verte : cinq et quatre, total soixante élèves',4574:'Diagramme des prêts sur cinq jours, vendredi huit prêts : total quarante',4572:'Diagramme des fruits avec la banane à sept, autant que la pomme',4575:'Cinq points de la masse du chiot, sept kilogrammes à dix semaines',4579:'Diagramme des tickets sur quatre jours, jeudi dix : total trente-six',4580:'Courbe de la plante prolongée par une mesure de seize centimètres à la semaine six',4584:'Barres des températures de printemps : Rive douze, Mont quatorze degrés',4583:'Barres de la classe CM1A : neuf élèves ont payé, neuf restent à payer',4586:'Collecte sur cinq jours avec quinze livres le vendredi : sept cartons et huit livres restants'}.items():
  E=C['exercices'].setdefault(str(k),{});E[str(len(E)+1)]={'fichier':f'331_q4_{k}.png','alt':a}
 C['fiches'][list(C['fiches'])[0]]['2']={'fichier':'331_cours_double.png','alt':'Tableau à double entrée : croiser une ligne et une colonne'}
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2)+'\n',encoding='utf8')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
