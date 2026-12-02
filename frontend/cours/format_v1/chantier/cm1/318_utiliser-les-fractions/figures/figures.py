from pathlib import Path
import json
FIGURES={};B='otNavy';G='otGreenDark'
def node(x,y,t,c=B):return rf'\node[text={c}] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,xx,yy,c=B,opts=''):return rf'\draw[{c},line width=.9pt{","+opts if opts else ""}] ({x:.6f},{y:.6f})--({xx:.6f},{yy:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def cells(n,k=0,y=0,w=5.2,h=.6,c=B,green=None):
 L=[];green=set() if green is None else set(green)
 for i in range(n):
  a=w*i/n;b=w*(i+1)/n;cc=G if i in green else c
  if i<k:L.append(rf'\fill[{cc}!23] ({a:.6f},{y:.6f}) rectangle ({b:.6f},{y+h:.6f});')
  L.append(rf'\draw[{B},line width=.75pt] ({a:.6f},{y:.6f}) rectangle ({b:.6f},{y+h:.6f});')
 return L
def axis(start,end,d,points=(),corr=False,y=0):
 L=[line(0,y,5.85,y,B,'->')];u=5.6/(end-start)
 for k in range((end-start)*d+1):
  x=k*u/d;major=k%d==0
  L.append(line(x,y-.12 if major else y-.075,x,y+.12 if major else y+.075))
  if major:L.append(node(x,y-.43,str(start+k//d)))
 for label,num,den,given in points:
  x=(num/den-start)*u;c=G if corr else B
  if corr or given:
   L += [rf'\fill[{c}] ({x:.6f},{y:.6f}) circle (2.2pt);',node(x,y+.5,'$'+label+'$',c)]
   if corr:L.append(node(x,y-1.03,rf'$\frac{{{num}}}{{{den}}}$',G))
 return L
def read(corr=False,course=False):
 L=[node(2.8,1.5,'Chaque unité est partagée en quatre' if corr or course else 'Des intervalles réguliers')]
 pts=[('A',7,4,True)] if course else [('A',3,4,True),('B',9,4,True)]
 L+=axis(0,3,4,pts,corr)
 if course:L.append(node(2.8,-1.9,r'$\frac{7}{4}=1+\frac{3}{4}=2-\frac{1}{4}$',G))
 return pic(L)
def placing(corr=False):
 L=[node(2.8,1.45,'Première portion : des tiers')]
 L+=axis(0,3,3,[('C',2,3,False),('D',8,3,False)],corr)
 L.append(node(2.8,-2.2,'Deuxième portion : des dixièmes'))
 L+=axis(5,6,10,[('E',57,10,False)],corr,-3.6)
 L.append(node(2.8,-5.8,'Troisième portion : des dixièmes'))
 L+=axis(3,4,10,[('F',37,10,False)],corr,-7.2)
 return pic(L)
def equiv(corr=False,course=False):
 L=[node(2.6,1.4,'Deux bandes de même longueur unité')]
 L+=cells(4,3 if corr else 0,c=G)
 L+=cells(8,6 if corr else 0,y=-1.6,c=G)
 if corr:L.append(node(2.6,-2.45,r'$\frac{3}{4}=\frac{6}{8}$',G))
 return pic(L)
def compare(corr=False,course=False):
 a,b=(6,8) if course else (12,8)
 L=[node(2.6,1.5,'Même unité, cinq parts prises')]
 L+=cells(a,5);L+=cells(b,5,y=-1.6)
 L+=[node(2.6,-.55,rf'$\frac{{5}}{{{a}}}$'),node(2.6,-2.15,rf'$\frac{{5}}{{{b}}}$')]
 if corr:L.append(node(2.6,-3.,rf'$\frac{{5}}{{{a}}}{">" if course else "<"}\frac{{5}}{{{b}}}$',G))
 return pic(L)
def addition(corr=False,course=False,mixed=False):
 n,a,b=(8,4,3) if mixed else ((9,4,2) if course else (8,3,2))
 L=[node(2.6,1.5,'Une bande entière = une unité')]
 L+=cells(n,a+b if corr else 0,green=range(a,a+b))
 if corr:
  formula=r'$\frac{1}{2}+\frac{3}{8}=\frac{7}{8}$' if mixed else rf'$\frac{{{a}}}{{{n}}}+\frac{{{b}}}{{{n}}}=\frac{{{a+b}}}{{{n}}}$'
  L.append(node(2.6,-.8,formula,G))
 return pic(L)
def subtract(corr=False):
 L=[node(2.6,1.5,'Une unité partagée en douze')]
 L+=cells(12,10 if corr else 0,green=range(9))
 if corr:
  L+=[line(5.2*9/12+.06,.08,5.2*10/12-.06,.52,G),line(5.2*9/12+.06,.52,5.2*10/12-.06,.08,G),node(2.6,-.85,r'$\frac{10}{12}-\frac{1}{12}=\frac{9}{12}$',G)]
 return pic(L)
def collection(course=False,corr=False):
 groups,each=(5,6) if course else (3,4);L=[node(2.7,1.4,'Cinq groupes égaux de billes' if course else 'Douze œufs, trois groupes égaux')]
 w=.86 if course else 1.3;step=1.12 if course else 1.85
 for j in range(groups):
  x=j*step;h=.95 if course else .85
  L.append(rf'\draw[{G if corr and j==0 else B},line width=.8pt] ({x:.6f},{-h:.6f}) rectangle ({x+w:.6f},.35);')
  for k in range(each):
   xx=x+w/2+(k%2-.5)*.32;yy=.12-(k//2)*.32;c=G if corr and j==0 else B
   L.append(rf'\fill[{c}] ({xx:.6f},{yy:.6f}) circle (2.5pt);')
 if corr:L.append(node(2.7,-1.65,'Un cinquième : 6 billes' if course else 'Un tiers : 4 œufs',G))
 return pic(L)
def measure(corr=False):
 u=1.84;L=[node(2.6,1.65,'Une bande unité divisée en quatre')]
 L+=cells(4,w=u)
 L+=[node(2.6,-.8,'Segment à mesurer avec le même pas'),line(0,-1.6,11*u/4,-1.6)]
 for j in range(12):L.append(line(j*u/4,-1.72,j*u/4,-1.48))
 L += [node(0,-2.15,'$A$'),node(11*u/4,-2.15,'$B$')]
 if corr:
  L+=[line(0,-2.8,11*u/4,-2.8,G),node(2.6,-3.45,r'$\frac{11}{4}=2+\frac{3}{4}$ d’unité',G)]
 return pic(L)
def tarts(corr=False):
 L=[node(2.6,1.5,'Chaque bande représente une tarte')]
 L+=cells(6,0);L+=cells(6,3 if corr else 0,y=-1.5,c=G)
 if corr:
  # seven first portions, then two more served; first whole tart is empty,
  # final three sixths shown on second tart.
  L.append(node(2.6,-2.35,r'Reste : $\frac{3}{6}=\frac{1}{2}$ tarte',G))
  L.append(node(2.6,-3.15,'Blanc : servi ; vert : reste'))
 return pic(L)
def ribbon(corr=False):
 L=[node(2.6,1.6,'Ruban initial : 24 m')]
 L += [line(0,1.05,5.2,1.05),line(0,.95,0,1.15),line(5.2,.95,5.2,1.15)]
 L+=cells(4,4 if corr else 0,c=G)
 if corr:
  L += [node(1.3,-.65,'Nadia : 12 m',G),node(3.25,-1.25,'Sam : 6 m',G),node(4.55,-1.85,'Chloé : 6 m',G)]
  # separated labels linked below their own middle, no text crossing a line
  L += [line(1.3,-.15,1.3,-.35,G),line(3.25,-.15,3.25,-.95,G),line(4.55,-.15,4.55,-1.55,G)]
 return pic(L)


def two_bars(title,n1,k1,l1,n2,k2,l2,caption,c1=G,c2=G):
 L=[node(2.6,1.55,title)]+cells(n1,k1,y=.5,c=c1)+[node(5.9,.8,l1,c1)]+cells(n2,k2,y=-.5,c=c2)+[node(5.9,-.2,l2,c2)]
 L.append(node(2.6,-1.15,caption,G))
 return pic(L)
def one_bar(title,n,k,caption,green=None,c=G,crossed=()):
 L=[node(2.6,1.2,title)]+cells(n,k,y=0,c=c,green=green)
 for i in crossed:
  a=5.2*i/n;b=5.2*(i+1)/n;L.append(rf'\draw[{G},line width=.8pt] ({a:.4f},0)--({b:.4f},.6) ({a:.4f},.6)--({b:.4f},0);')
 L.append(node(2.6,-.55,caption,G))
 return pic(L)
def axis_fig(title,start,end,d,points,caption=''):
 L=[node(2.8,1.35,title)]+axis(start,end,d,points,True)
 if caption:L.append(node(2.8,-1.6,caption,G))
 return pic(L)
def groupes_fig(title,ng,per,caption):
 L=[node(3.0,1.5,title)]
 for g in range(ng):
  cx=g*1.3+.5;col=G if g==0 else B
  L.append(rf'\draw[{col},line width=.8pt] ({cx-.5:.2f},-.1) rectangle ({cx+.5:.2f},.9);')
  for k in range(per):L.append(rf'\fill[{col}] ({cx-.2+(k%2)*.4:.2f},{.65-(k//2)*.35:.2f}) circle (2.4pt);')
 L.append(node(3.0,-.55,caption,G))
 return pic(L)
def mesure_fig(n,d,caption):
 u=2.0;L=[node(2.6,2.3,'Bande unité et segment')]+[rf'\draw[{B},line width=.75pt] ({i*u/d:.4f},1.2) rectangle ({(i+1)*u/d:.4f},1.65);' for i in range(d)]
 L.append(node(u/2,1.95,r'\small 1 unité',B))
 L.append(line(0,.3,n*u/d,.3,G))
 for i in range(n+1):L.append(line(i*u/d,.18,i*u/d,.42,G))
 L += [node(0,-.05,'$A$'),node(n*u/d,-.05,'$B$'),node(2.6,-.65,caption,G)]
 return pic(L)
def ruban_fig(total,parts,caption):
 L=[node(2.6,1.45,f'Ruban initial : {total} m')];x=0
 for name,frac_num,frac_den,col in parts:
  w=5.2*frac_num/frac_den
  L.append(rf'\filldraw[draw={B},fill={col}!22,line width=.8pt] ({x:.3f},0) rectangle ({x+w:.3f},.6);')
  L.append(node(x+w/2,.3,rf'\small {total*frac_num//frac_den} m',B))
  L.append(node(x+w/2,-.35,rf'\small {name}',col));x+=w
 L.append(node(2.6,-1.0,caption,G))
 return pic(L)

FIGURES['cours_droite']=read(True,True)
FIGURES['cours_equivalence']=equiv(True,True)
FIGURES['cours_comparer']=compare(True,True)
FIGURES['cours_ajouter']=addition(True,True)
FIGURES['cours_changer']=addition(True,mixed=True)
FIGURES['cours_quantite']=collection(True,True)
FIGURES['fiche_droite']=read(True,True)
for stem,fun in [('lire',read),('placer',placing),('equivalence',equiv),('comparer',compare),('ajouter',addition),('retirer',subtract),('quantite',collection),('mesurer',measure),('tartes',tarts),('ruban',ribbon)]:
 # collection has course first; pass corr explicitly to keep twelve eggs
 FIGURES[stem+'_enonce']=fun(corr=False);FIGURES[stem+'_corrige']=fun(corr=True)

FIGURES['cours_meme_den']=two_bars('Même unité, parts de même taille',7,3,r'$\frac{3}{7}$',7,5,r'$\frac{5}{7}$',r'$\frac{3}{7}<\frac{5}{7}$ : moins de parts prises',B,G)
FIGURES['cours_complement']=one_bar('Compléter jusqu’à 1',9,9,r'$\frac{2}{9}+\frac{7}{9}=1$, donc $1-\frac{2}{9}=\frac{7}{9}$',green=set(range(2,9)))
FIGURES['cours_quart10']=one_bar('Une corde de 10 m en quatre longueurs égales',4,4,r'$10\div4$ : 2 m 50 cm par longueur',c=G)
FIGURES['318_q4_4377']=axis_fig('Placer des quarts',0,3,4,[('G',5,4,False),('H',11,4,False)])
FIGURES['318_q4_4378']=axis_fig('Une portion en dixièmes',4,5,10,[('K',43,10,False)],r'$4+\frac{3}{10}$ : trois pas après 4')
FIGURES['318_q4_4390']=two_bars('Deux tiers en sixièmes',3,2,r'$\frac{2}{3}$',6,4,r'$\frac{4}{6}$',r'$\frac{2}{3}=\frac{4}{6}$')
FIGURES['318_q4_4386']=two_bars('Trois parts prises',5,3,r'$\frac{3}{5}$',10,3,r'$\frac{3}{10}$',r'$\frac{3}{5}>\frac{3}{10}$ : les cinquièmes sont plus grands',G,B)
FIGURES['318_q4_4382']=one_bar('Une moitié et un quart',4,3,r'$\frac{1}{2}+\frac{1}{4}=\frac{2}{4}+\frac{1}{4}=\frac{3}{4}$',green={2},c=B)
FIGURES['318_q4_4383']=one_bar('Retirer trois huitièmes',8,8,r'$1-\frac{3}{8}=\frac{5}{8}$',green=set(range(3,8)),c=B,crossed=(0,1,2))
FIGURES['318_q4_4381']=groupes_fig('Vingt bonbons en cinq groupes égaux',5,4,r'Un cinquième : $20\div5=4$ bonbons')
FIGURES['318_q4_4387']=mesure_fig(7,4,r'$\frac{7}{4}=1+\frac{3}{4}$ : moins de 2 unités')
FIGURES['318_q4_4389']=one_bar('Une tarte en six parts : 4 servies',6,2,r'Reste $\frac{2}{6}=\frac{1}{3}$ de tarte')
FIGURES['318_q4_4391']=ruban_fig(20,[('moitié',1,2,'otNavy'),('quart',1,4,'otOrange'),('reste',1,4,'otGreenDark')],'Moitié 10 m, quart 5 m, reste 5 m')

if __name__=='__main__':
 pairs={4377:'lire',4378:'placer',4390:'equivalence',4386:'comparer',4382:'ajouter',4383:'retirer',4381:'quantite',4387:'mesurer',4389:'tartes',4391:'ruban'}
 descr={
 'cours_droite':'Demi-droite en quarts de zéro à trois, A repéré à sept quarts avec trois écritures équivalentes.',
 'cours_equivalence':'Trois quarts et six huitièmes colorés en vert couvrent la même longueur sur deux bandes identiques.',
 'cours_comparer':'Cinq sixièmes et cinq huitièmes de la même unité : les sixièmes sont plus grands.',
 'cours_ajouter':'Quatre neuvièmes bleus et deux neuvièmes verts réunis : six neuvièmes.',
 'cours_changer':'Quatre huitièmes bleus représentent une moitié ; trois huitièmes verts sont ajoutés.',
 'cours_quantite':'Trente billes dans cinq groupes de six, premier groupe mis en évidence en vert.',
 'fiche_droite':'Sept quarts repérés sur une demi-droite graduée, soit une unité et trois quarts.',
 'lire_enonce':'Demi-droite en quarts : points A et B sans leurs abscisses à lire.',
 'lire_corrige':'Abscisses vertes ajoutées aux points A et B : trois quarts et neuf quarts.',
 'placer_enonce':'Trois portions vierges : de zéro à trois en tiers, de cinq à six puis de trois à quatre en dixièmes.',
 'placer_corrige':'Points verts C et D en tiers, E à cinquante-sept dixièmes et F à trente-sept dixièmes.',
 'equivalence_enonce':'Deux bandes unité identiques, vierges, partagées en quarts puis en huitièmes.',
 'equivalence_corrige':'Trois quarts et six huitièmes verts couvrent exactement la même longueur.',
 'comparer_enonce':'Deux bandes unité identiques, cinq douzièmes bleus et cinq huitièmes bleus, sans signe de comparaison.',
 'comparer_corrige':'Comparaison verte : cinq douzièmes sont inférieurs à cinq huitièmes.',
 'ajouter_enonce':'Une bande unité en huit parts égales non colorées pour représenter une somme.',
 'ajouter_corrige':'Trois huitièmes bleus suivis de deux huitièmes verts : cinq huitièmes en tout.',
 'retirer_enonce':'Une bande unité vierge partagée en douze cases égales.',
 'retirer_corrige':'Dix douzièmes dont un est barré en vert ; les neuf restants sont colorés en vert.',
 'quantite_enonce':'Douze œufs schématisés par des points, répartis en trois groupes égaux.',
 'quantite_corrige':'Un des trois groupes de quatre œufs est mis en évidence en vert.',
 'mesurer_enonce':'Bande unité en quatre intervalles et segment AB gradué avec les mêmes petits pas, sans longueur réponse.',
 'mesurer_corrige':'Longueur du segment AB annotée en vert : onze quarts, soit deux unités et trois quarts.',
 'tartes_enonce':'Deux bandes identiques représentant deux tartes entières, chacune en six parts vierges.',
 'tartes_corrige':'Trois sixièmes restent sur la seconde tarte après les deux services ; réponse verte une demi-tarte.',
 'ruban_enonce':'Ruban de vingt-quatre mètres représenté par une bande en quatre parts égales, sans attribution.',
 'ruban_corrige':'Répartition verte du ruban : douze mètres pour Nadia, six pour Sam et six pour Chloé.'}
 def item(n):return {'fichier':n+'.png','alt':descr[n]}
 C={'cours':{'319':{str(i):item(n) for i,n in enumerate(list(FIGURES)[:6],1)}},'fiches':{'257':{'1':item('fiche_droite')}},'exercices':{str(id):{'1':item(n+'_enonce'),'2':item(n+'_corrige')} for id,n in pairs.items()}}
 for k,(n,a) in {'7':('cours_meme_den','Trois septièmes et cinq septièmes de la même unité : moins de parts prises, fraction plus petite'),'8':('cours_complement','Bande en neuf parts : deux neuvièmes et sept neuvièmes verts forment l’unité'),'9':('cours_quart10','Corde de dix mètres partagée en quatre longueurs égales de deux mètres cinquante')}.items():C['cours']['319'][k]={'fichier':n+'.png','alt':a}
 for k,a in {4377:'Demi-droite en quarts : G à cinq quarts et H à onze quarts en vert',4378:'Portion de quatre à cinq en dixièmes : K trois pas après quatre',4390:'Bande en tiers et bande en sixièmes : deux tiers et quatre sixièmes couvrent la même longueur',4386:'Trois cinquièmes et trois dixièmes de la même unité : les cinquièmes sont plus grands',4382:'Bande en quarts : une moitié bleue et un quart vert, trois quarts',4383:'Bande en huitièmes : trois barrés, cinq verts restants',4381:'Vingt bonbons en cinq groupes de quatre, un groupe vert',4387:'Bande unité en quarts et segment de sept petits pas en vert',4389:'Tarte en six parts, deux parts vertes restantes : un tiers',4391:'Ruban de vingt mètres : moitié dix mètres, quart cinq mètres, reste cinq mètres'}.items():C['exercices'][str(k)]['3']={'fichier':f'318_q4_{k}.png','alt':a}
 C['fiches']['257']['2']={'fichier':'cours_complement.png','alt':'Compléter une fraction jusqu’à un'}
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
