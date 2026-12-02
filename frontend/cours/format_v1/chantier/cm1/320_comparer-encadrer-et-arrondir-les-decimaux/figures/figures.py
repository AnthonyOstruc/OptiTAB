from pathlib import Path
import json
FIGURES={};B='otNavy';G='otGreenDark'
def node(x,y,t,c=B):return rf'\node[text={c}] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,xx,yy,c=B,opts=''):return rf'\draw[{c},line width=.85pt{","+opts if opts else ""}] ({x:.6f},{y:.6f})--({xx:.6f},{yy:.6f});'
def pic(L):return ('\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}').replace(r'\frac',r'\dfrac')
def dec(n):return (str(n//100) if n%100==0 else f'{n/100:.2f}'.rstrip('0')).replace('.','{,}')
def grid(k,x=0,y=0,s=.32,c=B):
 L=[]
 for i in range(100):
  a=x+(i//10)*s;b=y+(9-i%10)*s
  if i<k:L.append(rf'\fill[{c}!23] ({a:.6f},{b:.6f}) rectangle ({a+s:.6f},{b+s:.6f});')
  L.append(rf'\draw[{B},line width=.55pt] ({a:.6f},{b:.6f}) rectangle ({a+s:.6f},{b+s:.6f});')
 return L
def pair(kind='decimal',corr=False):
 n,m,title,labels,result=(50,45,'Après les trois unités entières',[r'$3{,}5$',r'$3{,}45$'],r'$3{,}5>3{,}45$') if kind=='decimal' else ((70,7,'Après les six unités entières',[r'$\frac{67}{10}$',r'$\frac{607}{100}$'],r'$\frac{67}{10}>\frac{607}{100}$') if kind=='fraction' else (5,50,'Après les quatre euros entiers',['Paquet A','Paquet B'],r'$4{,}05<4{,}5$'))
 L=[node(3.55,4.1,title)]+grid(n,c=G if corr else B)+grid(m,x=3.9,c=G if corr else B)
 L += [node(1.6,-.65,labels[0]),node(5.5,-.65,labels[1])]
 if corr:L.append(node(3.55,-1.6,result,G))
 return pic(L)
def sort(corr=False,course=False):
 L=[node(3.65,3.05,'Petites parts après deux unités')]
 for j,(n,label) in enumerate([(12,r'$2{,}12$'),(9,r'$\frac{209}{100}$'),(60,r'$2{,}6$')]):
  x=j*2.6;L+=grid(n,x=x,s=.21,c=G if corr else B);L.append(node(x+1.05,-.65,label))
 if corr:L.append(node(3.65,-1.65,r'$2{,}09<2{,}12<2{,}6$',G))
 return pic(L)
def axis(a,b,n=10,points=(),corr=False,y=0,mid=False):
 L=[line(0,y,5.85,y,B,'->')]
 for k in range(n+1):
  x=k*5.6/n;L.append(line(x,y-.1,x,y+.1))
  if k in [0,n] or mid and k==n//2:L.append(node(x,y-.45,'$'+dec(a+(b-a)*k//n)+'$'))
 active=[]
 for letter,value,given in points:
  if given or corr:
   x=(value-a)/(b-a)*5.6;c=G if corr else B
   L += [rf'\fill[{c}] ({x:.6f},{y:.6f}) circle (2.2pt);',node(x,y+.5,'$'+letter+'$',c)];active.append((letter,value))
 if corr:
  for j,(letter,value) in enumerate(active):L.append(node((j+.5)*5.6/len(active),y-1.25,'$'+letter+' : '+dec(value)+'$',G))
 return L
def bounds(corr=False,course=False):
 a,b=(1700,1800) if course else (400,500)
 L=[node(2.8,1.5,'Deux entiers consécutifs')]
 L+=axis(a,b,points=[('M',1748,True)] if course else [('R',400,False)],corr=corr)
 if corr:L.append(node(2.8,-2.2,r'$17<17{,}48<18$' if course else r'$4\leq4{,}00<5$',G))
 return pic(L)
def placing(corr=False):
 L=[node(2.8,1.5,'De 5 à 6, des pas d’un dixième')]
 L+=axis(500,600,points=[('A',530,True),('C',545,False),('B',580,True)],corr=corr)
 return pic(L)
def intercale(corr=False):
 L=[node(2.8,1.5,'Un dixième partagé en dix pas')]
 L+=axis(240,250,points=[('P',245,False),('Q',249,False)],corr=corr)
 return pic(L)
def rounded(corr=False):
 L=[node(2.8,1.6,'Quel entier est le plus proche ?')]
 L+=axis(700,800,points=[('A',730,True),('B',783,True)],corr=False,mid=True)
 # Data are given values, while the rounded integers are added only in correction.
 L+=[node(1.68,1.05,r'$7{,}3$'),node(4.648,1.05,r'$7{,}83$')]
 if corr:
  L += [line(1.68,-.2,1.68,-1.1,G,'dashed'),line(1.68,-1.35,0,-1.35,G,'->'),node(.84,-1.95,'Arrondi : 7',G),line(4.648,-.2,4.648,-2.15,G,'dashed'),line(4.648,-2.4,5.6,-2.4,G,'->'),node(4.9,-3.05,'Arrondi : 8',G)]
 return pic(L)
def jumps(corr=False):
 L=[]
 for j,(name,value) in enumerate([('Lina',345),('Maya',350),('Inès',309)]):
  y=-j*2.6;L.append(node(2.8,y+1.25,name+' : $'+dec(value)+'$ m'))
  L+=axis(300,360,n=6,points=[(name[0],value,True)],corr=False,y=y)
 if corr:L.append(node(2.8,-6.55,'Maya, puis Lina, puis Inès',G))
 return pic(L)
def synthesis(corr=False):
 L=[node(2.8,1.5,'Entre douze et treize')]
 L+=axis(1200,1300,points=[('A',1234,False),('C',1240,False),('B',1250,False)],corr=corr,mid=True)
 if corr:L.append(node(2.8,-2.25,r'$12{,}34<12{,}4<12{,}5$',G))
 return pic(L)


def digits_fig():
 L=[node(1.9,2.35,'Aligner les rangs')]
 heads=['U',',','d','c'];xs=[0,.65,1.3,2.3]
 for x,h in zip(xs,heads):
  if h!=',':L.append(node(x,1.65,h))
 L.append(rf'\fill[{G}!18] (0.85,-.95) rectangle (1.75,1.25);')
 for r,(digs,lab) in enumerate([(['3',',','5','0'],'3,50'),(['3',',','4','5'],'3,45')]):
  y=.75-r*1.15
  for x,dg in zip(xs,digs):L.append(node(x,y,dg,G if (x==1.3) else B))
 L.append(node(1.9,-1.45,'Mêmes unités ; aux dixièmes, 5 dépasse 4 : 3,5 > 3,45',G))
 return pic(L)
def round_fig(a,b,val,title,res):
 L=[node(2.8,1.6,title)]+axis(a,b,points=[('X',val,True)],corr=False,mid=True)
 x=(val-a)/(b-a)*5.6
 L.append(node(x,1.05,'$'+dec(val)+'$'))
 near=5.6 if val-a>=(b-a)/2 else 0
 L += [line(x,-.2,x,-1.1,G,'dashed'),line(x,-1.35,near,-1.35,G,'->'),node(2.8,-2.0,res,G)]
 return pic(L)
def grid_pair(n,m,title,l1,l2,res):
 L=[node(3.55,4.1,title)]+grid(n,c=G)+grid(m,x=3.9,c=G)
 L += [node(1.6,-.65,l1),node(5.5,-.65,l2),node(3.55,-1.6,res,G)]
 return pic(L)
def sort3(vals,title,res):
 L=[node(3.65,3.05,title)]
 for j,(n,label) in enumerate(vals):
  x=j*2.6;L+=grid(n,x=x,s=.21,c=G);L.append(node(x+1.05,-.65,label))
 L.append(node(3.65,-1.65,res,G))
 return pic(L)
def axis_fig(title,a,b,pts,res,mid=False,n=10):
 L=[node(2.8,1.5,title)]+axis(a,b,n=n,points=pts,corr=True,mid=mid)
 if res:L.append(node(2.8,-2.2,res,G))
 return pic(L)

FIGURES['cours_comparer']=pair(corr=True)
FIGURES['cours_fractions']=pair('fraction',True)
FIGURES['cours_ranger']=sort(True,True)
FIGURES['cours_encadrer']=bounds(True,True)
FIGURES['cours_intercaler']=intercale(True)
FIGURES['cours_arrondir']=rounded(True)
FIGURES['fiche_arrondir']=rounded(True)
for stem,fun in [('comparer',pair),('fractions',lambda corr=False:pair('fraction',corr)),('ranger',sort),('encadrer',bounds),('placer',placing),('arrondir',rounded),('intercaler',intercale),('prix',lambda corr=False:pair('prix',corr)),('sauts',jumps),('synthetiser',synthesis)]:
 FIGURES[stem+'_enonce']=fun(corr=False);FIGURES[stem+'_corrige']=fun(corr=True)


# Audit final : exemples de cours indépendants des exercices.
FIGURES['cours_comparer']=pic([node(3.55,4.1,'Après les quatre unités entières')]+grid(60,c=G)+grid(56,x=3.9,c=G)+[node(1.6,-.65,r'$4{,}6$'),node(5.5,-.65,r'$4{,}56$'),node(3.55,-1.6,r'$4{,}6>4{,}56$',G)])
FIGURES['cours_fractions']=pic([node(3.55,4.1,'Après les huit unités entières')]+grid(30,c=G)+grid(3,x=3.9,c=G)+[node(1.6,-.65,r'$\frac{83}{10}$'),node(5.5,-.65,r'$\frac{803}{100}$'),node(3.55,-1.6,r'$\frac{83}{10}>\frac{803}{100}$',G)])
L=[node(3.65,3.05,'Petites parts après cinq unités')]
for j,(value,label) in enumerate([(23,r'$5{,}23$'),(19,r'$\frac{519}{100}$'),(70,r'$5{,}7$')]):
 x=j*2.6;L+=grid(value,x=x,s=.21,c=G)+[node(x+1.05,-.65,label)]
FIGURES['cours_ranger']=pic(L+[node(3.65,-1.65,r'$5{,}19<5{,}23<5{,}7$',G)])
FIGURES['cours_intercaler']=pic([node(2.8,1.5,'Un dixième partagé en dix pas')]+axis(620,630,points=[('P',625,False),('Q',629,False)],corr=True))
L=[node(2.8,1.6,'Quel entier est le plus proche ?')]+axis(800,900,points=[('A',820,True),('B',876,True)],mid=True)
L += [node(1.12,1.05,r'$8{,}2$'),node(4.256,1.05,r'$8{,}76$'),line(1.12,-.2,1.12,-1.1,G,'dashed'),line(1.12,-1.35,0,-1.35,G,'->'),node(.56,-1.95,'Arrondi : 8',G),line(4.256,-.2,4.256,-2.15,G,'dashed'),line(4.256,-2.4,5.6,-2.4,G,'->'),node(4.9,-3.05,'Arrondi : 9',G)]
FIGURES['cours_arrondir']=pic(L)

FIGURES['320_cours_rangs']=digits_fig()
FIGURES['320_cours_dizaine']=round_fig(900,1000,980,'Arrondir 9,8 à l’entier','Arrondi : 10 (on change de dizaine)')
FIGURES['320_q4_4407']=grid_pair(70,65,'Après les deux unités entières',r'$2{,}7$',r'$2{,}65$',r'$2{,}7>2{,}65$')
FIGURES['320_q4_4408']=grid_pair(40,45,'Après les trois unités entières',r'$\frac{34}{10}$',r'$\frac{345}{100}$',r'$\frac{34}{10}<\frac{345}{100}$')
FIGURES['320_q4_4409']=sort3([(50,r'$1{,}5$'),(5,r'$1{,}05$'),(45,r'$1{,}45$')],'Petites parts après une unité',r'$1{,}05<1{,}45<1{,}5$')
FIGURES['320_q4_4410']=axis_fig('Deux entiers consécutifs',800,900,[('S',870,False)],r'$8<8{,}7<9$')
FIGURES['320_q4_4412']=axis_fig('De 5 à 6, des pas d’un dixième',500,600,[('D',565,False)],r'D entre $5{,}6$ et $5{,}7$')
FIGURES['320_q4_4414']=round_fig(900,1000,960,'Arrondir 9,6 à l’entier','Arrondi : 10')
FIGURES['320_q4_4413']=axis_fig('Un dixième partagé en dix pas',370,380,[('T',375,False)],r'$3{,}7<3{,}75<3{,}8$')
FIGURES['320_q4_4420']=grid_pair(40,4,'Après les quatre euros entiers','Paquet C','Paquet D',r'$4{,}4>4{,}04$')
FIGURES['320_q4_4417']=axis_fig('Quatre sauts entre 3 m et 3,6 m',300,360,[('I',309,False),('Z',325,False),('L',345,False),('M',350,False)],'',n=6)
FIGURES['320_q4_4421']=axis_fig('Entre douze et treize',1200,1300,[('E',1245,False),('F',1270,False)],'Arrondis : E vers 12 ; F vers 13',mid=True)

if __name__=='__main__':
 pairs={4407:'comparer',4408:'fractions',4409:'ranger',4410:'encadrer',4412:'placer',4414:'arrondir',4413:'intercaler',4420:'prix',4417:'sauts',4421:'synthetiser'}
 descr={
 'cours_comparer':'Soixante et cinquante-six centièmes après quatre unités : 4,6 dépasse 4,56.',
 'cours_fractions':'Après huit unités, trente centièmes dépassent trois centièmes ; comparaison de 83 dixièmes et 803 centièmes.',
 'cours_ranger':'Trois grilles des petites parts après cinq unités : vingt-trois, dix-neuf et soixante-dix centièmes, rangés en vert.',
 'cours_encadrer':'Un point à 17,48 entre les entiers 17 et 18, avec encadrement vert.',
 'cours_intercaler':'Points verts 6,25 et 6,29 dans un intervalle de 6,2 à 6,3 partagé en centièmes.',
 'cours_arrondir':'Positions 8,2 et 8,76 avec flèches vertes vers les entiers les plus proches, 8 et 9.',
 'fiche_arrondir':'Arrondis représentés en vert sur la graduation : 7,3 vers 7 et 7,83 vers 8.',
 'comparer_enonce':'Deux grilles des petites parts après trois unités, cinquante et quarante-cinq cases bleues ; aucun signe de comparaison.',
 'comparer_corrige':'La comparaison 3,5 supérieur à 3,45 est ajoutée en vert sous les deux grilles.',
 'fractions_enonce':'Après six unités, soixante-dix et sept cases bleues de grilles en centièmes, sans comparaison réponse.',
 'fractions_corrige':'Même représentation complétée en vert : soixante-sept dixièmes dépassent six cent sept centièmes.',
 'ranger_enonce':'Petites parts des trois nombres donnés sur trois grilles, sans rangement inscrit.',
 'ranger_corrige':'Rangement vert des nombres : 2,09, puis 2,12, puis 2,6.',
 'encadrer_enonce':'Portion de demi-droite entre 4 et 5 ; aucun point R déjà placé.',
 'encadrer_corrige':'Point R vert exactement sur la borne 4 ; encadrement avec égalité 4 inférieur ou égal à 4,00, inférieur à 5.',
 'placer_enonce':'Points A et B sur la demi-droite de cinq à six en dixièmes ; C absent, abscisses réponses non inscrites.',
 'placer_corrige':'Point C vert à 5,45 entre les graduations 5,4 et 5,5 ; abscisses A, C et B complétées.',
 'arrondir_enonce':'Données 7,3 et 7,83 placées entre 7 et 8 ; milieu 7,5 indiqué, sans arrondis donnés.',
 'arrondir_corrige':'Flèches de correction vertes : 7,3 vers 7 et 7,83 vers 8.',
 'intercaler_enonce':'Portion vierge de 2,4 à 2,5 partagée en dix petits pas, sans nombre intermédiaire placé.',
 'intercaler_corrige':'Deux exemples verts, 2,45 et 2,49, placés strictement entre les bornes.',
 'prix_enonce':'Petites parts des prix après quatre euros : cinq centimes pour A, cinquante pour B, sans comparaison inscrite.',
 'prix_corrige':'Comparaison verte des prix : 4,05 euros est inférieur à 4,5 euros.',
 'sauts_enonce':'Trois zooms à la même échelle entre 3 et 3,6 mètres, avec les extrémités des sauts de Lina, Maya et Inès.',
 'sauts_corrige':'Les trois positions sont conservées ; classement Maya, Lina, Inès ajouté en vert.',
 'synthetiser_enonce':'Intervalle de douze à treize et milieu 12,5 repéré, aucun nombre intermédiaire réponse.',
 'synthetiser_corrige':'Points verts A à 12,34, C à 12,4 et B à 12,5 ; double comparaison complétée.'}
 def item(n):return {'fichier':n+'.png','alt':descr[n]}
 C={'cours':{'321':{str(i):item(n) for i,n in enumerate(list(FIGURES)[:6],1)}},'fiches':{'259':{'1':item('fiche_arrondir')}},'exercices':{str(id):{'1':item(n+'_enonce'),'2':item(n+'_corrige')} for id,n in pairs.items()}}
 for k,(n,a) in {'7':('320_cours_rangs','Trois virgule cinquante et trois virgule quarante-cinq alignés rang par rang ; la colonne des dixièmes surlignée'),'8':('320_cours_dizaine','Demi-droite de neuf à dix : neuf virgule huit plus proche de dix, arrondi dix')}.items():C['cours']['321'][k]={'fichier':n+'.png','alt':a}
 for k,a in {4407:'Grilles de deux virgule sept et deux virgule soixante-cinq après deux unités : deux virgule sept est plus grand',4408:'Grilles de trente-quatre dixièmes et trois cent quarante-cinq centièmes : la seconde quantité est plus grande',4409:'Trois grilles : un virgule cinq, un virgule zéro cinq, un virgule quarante-cinq, rangées',4410:'Demi-droite de huit à neuf, S à huit virgule sept',4412:'Demi-droite de cinq à six, D au milieu entre cinq virgule six et cinq virgule sept',4414:'Demi-droite de neuf à dix, neuf virgule six arrondi à dix',4413:'Demi-droite de trois virgule sept à trois virgule huit, T à trois virgule soixante-quinze',4420:'Grilles de quarante et quatre centimes après quatre euros : quatre virgule quatre plus cher',4417:'Quatre points sur une demi-droite de trois à trois virgule six : trois virgule zéro neuf, trois virgule vingt-cinq, trois virgule quarante-cinq, trois virgule cinq',4421:'Demi-droite de douze à treize, E à douze virgule quarante-cinq arrondi à douze et F à douze virgule sept arrondi à treize'}.items():C['exercices'][str(k)]['3']={'fichier':f'320_q4_{k}.png','alt':a}
 C['fiches']['259']['2']={'fichier':'320_cours_rangs.png','alt':'Comparer deux nombres en alignant les rangs'}
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
