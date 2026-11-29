from pathlib import Path
import json
FIGURES={}; B='otNavy'; G='otGreenDark'
def node(x,y,t,c=B):return rf'\node[text={c}] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,xx,yy,c=B,opts=''):return rf'\draw[{c},line width=.9pt{","+opts if opts else ""}] ({x:.6f},{y:.6f})--({xx:.6f},{yy:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def cells(n,k=0,x=0,y=0,w=5.2,h=.65,c=B,chosen=None):
 L=[]; chosen=set(range(k)) if chosen is None else set(chosen)
 for i in range(n):
  a=x+w*i/n;b=x+w*(i+1)/n
  if i in chosen:L.append(rf'\fill[{c}!23] ({a:.6f},{y:.6f}) rectangle ({b:.6f},{y+h:.6f});')
  L.append(rf'\draw[{B},line width=.75pt] ({a:.6f},{y:.6f}) rectangle ({b:.6f},{y+h:.6f});')
 return L
def band(n,k,corr=False,label=None,rows=1):
 L=[node(2.6,1.45,'Une bande entière = une unité')]
 for j in range(rows):
  y=-j*1.25;L+=cells(n,max(0,min(n,k-j*n)),y=y,c=G if corr else B)
 if label:L.append(node(2.6,-(rows-1)*1.25-.65,label,G if corr else B))
 return pic(L)
def disk(corr=False):
 L=[node(0,2.,'Un disque entier = une unité')]
 for i in range(8):
  a=90+i*45;b=a+45
  if i<3:L.append(rf'\fill[{G if corr else B}!23] (0,0)--({a}:1.25) arc ({a}:{b}:1.25)--cycle;')
  L.append(rf'\draw[{B},line width=.8pt] (0,0)--({a}:1.25);')
 L.append(rf'\draw[{B},line width=1pt] (0,0) circle (1.25);')
 if corr:L.append(node(0,-1.95,r'$\frac{3}{8}$ bleus ; $\frac{5}{8}$ blancs',G))
 return pic(L)
def unequal(corr=False):
 L=[node(2.6,1.5,'Le rectangle entier est l’unité')]
 L.append(rf'\fill[{G if corr else B}!23] (0,0) rectangle (2.6,.8);')
 for a,b in [(0,2.6),(2.6,3.9),(3.9,5.2)]:L.append(rf'\draw[{B},line width=.8pt] ({a},0) rectangle ({b},.8);')
 if corr:L += [line(1.3,0,1.3,.8,G,'dashed'),node(2.6,-.65,r'Deux quarts : $\frac{2}{4}=\frac{1}{2}$',G)]
 return pic(L)
def shapes():
 L=[node(2.6,1.75,'Trois parts de même aire')]
 L.append(r'\fill[otNavy!23] (0,0) rectangle (1.8,1.2);')
 L.append(r'\draw[otNavy,line width=.9pt] (0,0) rectangle (5.4,1.2);')
 L += [line(1.8,0,1.8,1.2),line(1.8,0,5.4,1.2),node(2.7,-.7,r'Chaque part vaut $\frac{1}{3}$')]
 return pic(L)
def color(corr=False):
 L=[node(2.6,1.5,'Même unité, deux choix possibles')]
 L+=cells(5,2 if corr else 0,c=G if corr else B)
 L+=cells(5,y=-1.5,c=G,chosen={1,4} if corr else set())
 if corr:L.append(node(2.6,-2.1,r'Deux fois la même fraction : $\frac{2}{5}$',G))
 return pic(L)
def measure(n=7,d=4,units=2,corr=True):
 # model followed by continuous length, never changes scale within the drawing
 u=5.6/max(units,n/d) if corr else 5.2;L=[node(2.8,1.6,'Bande unité et ses quarts')]
 L+=cells(d,0,w=u,h=.55)
 L+=[line(0,.95,u,.95),line(0,.85,0,1.05),line(u,.85,u,1.05),node(u/2,1.2,'1 unité')]
 if corr:
  L += [node(2.8,-.7,'Reports bout à bout')]
  for j in range(n):L+=cells(1,1,x=j*u/d,y=-1.65,w=u/d,h=.55,c=G)
  for j in range(int(n/d)+1):L += [line(j*u,-1.72,j*u,-1.05,B)]
  L.append(node(2.8,-2.35,rf'${n}\times\frac{{1}}{{{d}}}=\frac{{{n}}}{{{d}}}$',G))
 return pic(L)
def encad(course=False,corr=False):
 n,d=(14,5) if course else (11,4)
 # three unit bands, only shade the requested count in the correction
 return band(d,n if corr else 0,corr,rf'$2<\frac{{{n}}}{{{d}}}<3$' if corr else None,3)
def sharing(corr=False):
 L=[node(2.7,1.6,'Sept galettes pour quatre enfants')]
 if not corr:
  for j in range(7):
   x=(j%4)*1.45;y=-(j//4)*1.4
   L.append(rf'\draw[{B},fill={B}!6,line width=.9pt] ({x:.6f},{y:.6f}) circle (.45);')
 else:
  L.append(node(2.6,.65,'Part de chacun des quatre enfants'))
  L+=cells(4,4,y=-.6,w=2.1,c=G);L+=cells(4,3,x=2.7,y=-.6,w=2.1,c=G)
  L.append(node(2.6,-1.4,r'$1+\frac{3}{4}=\frac{7}{4}$ de galette',G))
 return pic(L)
def frieze(corr=False):
 L=[node(2.6,1.5,'La frise entière est l’unité')]
 L+=cells(20,5 if corr else 0,h=.26,c=G)
 if corr:
  for j in range(4):
   x=j*1.3;L += [line(x,-.45,x+1.3,-.45,G),line(x,-.53,x,-.37,G),line(x+1.3,-.53,x+1.3,-.37,G)]
  L += [node(2.6,-1.1,r'5 carreaux peints : $\frac{1}{4}=\frac{5}{20}$',G),node(2.6,-1.85,r'15 blancs : $\frac{3}{4}=\frac{15}{20}$',G)]
 return pic(L)
def units(corr=False):
 L=[node(2.7,3.25,'Des carreaux de même taille')]
 L+=cells(2,1 if corr else 0,x=0,y=.6,w=1.3,h=.65,c=G)
 L.append(node(.65,.05,'Plaque A'))
 # B is 4 columns x 3 rows, cells physically identical to A
 for j in range(3):L+=cells(4,x=2.65,y=.6+j*.65,w=2.6,h=.65,c=G,chosen={0} if corr else set())
 L.append(node(3.95,.05,'Plaque B'))
 if corr:L += [node(2.7,-.85,'Moitié de A : 1 carreau',G),node(2.7,-1.55,'Quart de B : 3 carreaux',G)]
 return pic(L)

FIGURES['cours_sixiemes']=band(6,5,label=r'$\frac{5}{6}=5\times\frac{1}{6}$')
FIGURES['cours_inegales']=unequal(True)
FIGURES['cours_formes']=shapes()
FIGURES['cours_treize']=band(5,13,True,r'$\frac{13}{5}=2+\frac{3}{5}$',3)
FIGURES['cours_decomposer']=band(6,17,True,r'$\frac{17}{6}=2+\frac{5}{6}$',3)
FIGURES['cours_encadrer']=encad(True,True)
FIGURES['cours_construire']=measure()
FIGURES['fiche_cinquiemes']=band(5,3,True,r'$\frac{3}{5}$ : trois cinquièmes')
FIGURES['lire_enonce']=disk();FIGURES['lire_corrige']=disk(True)
FIGURES['colorier_enonce']=color();FIGURES['colorier_corrige']=color(True)
FIGURES['inegales_enonce']=unequal();FIGURES['inegales_corrige']=unequal(True)
FIGURES['depasser_enonce']=band(4,9,rows=3);FIGURES['depasser_corrige']=band(4,9,True,r'$\frac{9}{4}=2+\frac{1}{4}$',3)
FIGURES['recomposer_enonce']=band(5,0,rows=4);FIGURES['recomposer_corrige']=band(5,17,True,r'$3+\frac{2}{5}=\frac{17}{5}$',4)
FIGURES['encadrer_enonce']=encad();FIGURES['encadrer_corrige']=encad(corr=True)
FIGURES['partager_enonce']=sharing();FIGURES['partager_corrige']=sharing(True)
FIGURES['frise_enonce']=frieze();FIGURES['frise_corrige']=frieze(True)
FIGURES['unites_enonce']=units();FIGURES['unites_corrige']=units(True)
FIGURES['construire_enonce']=measure(23,4,6,False);FIGURES['construire_corrige']=measure(23,4,6,True)

if __name__=='__main__':
 pairs={4362:'lire',4363:'colorier',4365:'inegales',4366:'depasser',4368:'recomposer',4369:'encadrer',4370:'partager',4373:'frise',4376:'unites',4374:'construire'}
 mapping={'cours':{'318':{str(i):{'fichier':n+'.png','alt':'Schéma de cours : '+n.replace('_',' ')+' avec une unité clairement définie.'} for i,n in enumerate(list(FIGURES)[:7],1)}},'fiches':{'256':{'1':{'fichier':'fiche_cinquiemes.png','alt':'Une bande unité partagée en cinq cases égales, trois cases colorées.'}}},'exercices':{str(k):{str(i):{'fichier':n+'_'+s+'.png','alt':('Énoncé sans valeur de réponse : ' if i==1 else 'Corrigé complété en vert : ')+n+', unité et partage en parts égales.'} for i,s in enumerate(['enonce','corrige'],1)} for k,n in pairs.items()}}
 descriptions={
 'cours_sixiemes':'Bande unité en six parts égales, cinq colorées : cinq sixièmes.',
 'cours_inegales':'Un grand morceau et deux petits ; un trait vert partage la moitié en deux quarts.',
 'cours_formes':'Un rectangle et deux triangles de formes différentes mais de même aire : trois tiers.',
 'cours_treize':'Trois bandes unité en cinquièmes ; deux entières et trois cinquièmes colorés en vert.',
 'cours_decomposer':'Dix-sept sixièmes regroupés en deux unités entières et cinq sixièmes.',
 'cours_encadrer':'Quatorze cinquièmes remplissent deux unités et une partie de la troisième.',
 'cours_construire':'Une bande unité en quarts puis sept reports de quart, bout à bout, en vert.',
 'lire_enonce':'Disque unité en huit secteurs égaux dont trois bleus, sans fraction inscrite.',
 'lire_corrige':'Même disque ; fractions trois huitièmes et cinq huitièmes ajoutées en vert.',
 'colorier_enonce':'Deux bandes identiques divisées chacune en cinq cases égales non colorées.',
 'colorier_corrige':'Deux cases vertes sur chaque bande en cinquièmes, placées différemment.',
 'inegales_enonce':'Rectangle en trois morceaux inégaux : une grande zone bleue et deux petites zones blanches.',
 'inegales_corrige':'Trait vert ajouté au milieu de la grande zone ; deux quarts font une moitié.',
 'depasser_enonce':'Trois bandes unité en quarts ; neuf quarts bleus à compter, sans valeur inscrite.',
 'depasser_corrige':'Neuf quarts verts regroupés en deux unités entières et un quart.',
 'recomposer_enonce':'Quatre bandes unité identiques divisées en cinq parts égales, toutes vierges.',
 'recomposer_corrige':'Trois bandes entières et deux cinquièmes colorés en vert : dix-sept cinquièmes.',
 'encadrer_enonce':'Trois bandes unité divisées en quarts, vierges, pour représenter la fraction.',
 'encadrer_corrige':'Onze quarts verts : deux unités pleines et trois quarts, entre deux et trois.',
 'partager_enonce':'Sept galettes identiques non découpées, à partager entre quatre enfants.',
 'partager_corrige':'Part de chaque enfant en vert : une galette entière et trois quarts.',
 'frise_enonce':'Vingt carreaux carrés identiques non colorés forment une frise unité.',
 'frise_corrige':'Cinq carreaux verts et quinze blancs ; quatre groupes égaux de cinq carreaux.',
 'unites_enonce':'Plaque A de deux carreaux et plaque B de douze carreaux ; tous les carreaux sont identiques.',
 'unites_corrige':'Un carreau vert sur A et trois sur B : moitié de la petite plaque et quart de la grande.',
 'construire_enonce':'Une seule bande unité divisée en quatre parts égales ; aucun ruban réponse dessiné.',
 'construire_corrige':'Vingt-trois quarts verts juxtaposés, avec séparations des cinq unités complètes.'}
 for docs in mapping.values():
  for slots in docs.values():
   for item in slots.values():
    stem=item['fichier'][:-4]
    if stem in descriptions:item['alt']=descriptions[stem]
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(mapping,ensure_ascii=False,indent=2),encoding='utf8')
