from pathlib import Path
import json
FIGURES={};B='otNavy';G='otGreenDark'
def node(x,y,t,c=B):return rf'\node[text={c}] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,xx,yy,c=B,opts=''):return rf'\draw[{c},line width=.85pt{","+opts if opts else ""}] ({x:.6f},{y:.6f})--({xx:.6f},{yy:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def cells(n,k=0,x=0,y=0,w=5.2,h=.6,c=B):
 L=[]
 for i in range(n):
  a=x+w*i/n;b=x+w*(i+1)/n
  if i<k:L.append(rf'\fill[{c}!23] ({a:.6f},{y:.6f}) rectangle ({b:.6f},{y+h:.6f});')
  L.append(rf'\draw[{B},line width=.65pt] ({a:.6f},{y:.6f}) rectangle ({b:.6f},{y+h:.6f});')
 return L
def grid(k=0,x=0,y=0,s=.32,c=B):
 L=[]
 for i in range(100):
  a=x+(i//10)*s;b=y+(9-i%10)*s
  if i<k:L.append(rf'\fill[{c}!23] ({a:.6f},{b:.6f}) rectangle ({a+s:.6f},{b+s:.6f});')
  L.append(rf'\draw[{B},line width=.55pt] ({a:.6f},{b:.6f}) rectangle ({a+s:.6f},{b+s:.6f});')
 return L
def unit(corr=False,course=False):
 L=[node(1.6,4.05,'Une grille entière = une unité')]+grid(10 if course else (30 if corr else 0),c=G)
 if course:L += [node(1.6,-.7,r'Une colonne : $\frac{1}{10}$',G),node(1.6,-1.45,r'Une petite case : $\frac{1}{100}$',G)]
 elif corr:L.append(node(1.6,-.8,r'$\frac{3}{10}=\frac{30}{100}$',G))
 return pic(L)
def hundred_pair(k=143,corr=False,labels=False):
 L=[node(3.55,4.1,'Chaque grille entière = une unité')]
 L+=grid(min(k,100),c=G if corr else B);L+=grid(max(0,k-100),x=3.9,c=G if corr else B)
 if labels:L.append(node(3.55,-.85,rf'$\frac{{{k}}}{{100}}={str(k/100).replace(".","{,}")}$',G))
 return pic(L)
def bands(corr=False):
 L=[node(2.6,1.45,'Chaque bande entière = une unité')]
 for j in range(3):L+=cells(10,max(0,min(10,17-10*j)) if corr else 0,y=-j*1.3,c=G)
 if corr:L.append(node(2.6,-3.45,r'$\frac{17}{10}=1+\frac{7}{10}$',G))
 return pic(L)
def abacus(counts=(4,1,7),corr=False,ranks=False):
 labels=['D','U','d','c'] if ranks else ['U','d','c'];step=1.55;mid=(len(counts)-1)*step/2
 L=[node(mid,3.75,'Dizaines, unités, dixièmes, centièmes' if ranks else 'Unités, dixièmes, centièmes')]
 for j,n in enumerate(counts):
  x=j*step;L += [line(x,0,x,3.0),node(x,-.55,labels[j])]
  for i in range(n):L.append(rf'\filldraw[draw={G if corr else B},fill={G if corr else B}!23] ({x:.6f},{.25+i*.31:.6f}) circle (.105);')
 if corr:L.append(node(mid,-1.4,r'$58{,}36$ : le 3 vaut $\frac{3}{10}$' if ranks else r'$4+\frac{1}{10}+\frac{7}{100}=4{,}17$',G))
 return pic(L)
def zero(corr=False,course=False):
 L=[node(3.55,4.05,'Deux grilles de même taille unité')]+grid(50,c=G if corr else B)+grid(5,x=3.9,c=G if corr else B)
 L += [node(1.6,-.65,'A'),node(5.5,-.65,'B')]
 if corr:L += [node(1.6,-1.45,r'$\frac{50}{100}=0{,}5$',G),node(5.5,-1.45,r'$\frac{5}{100}=0{,}05$',G)]
 return pic(L)
def reference(corr=False):
 L=[node(1.6,4.,'Grille unité : centièmes')]+grid(8 if corr else 0,c=G)
 L.append(node(1.6,-.75,'Bande unité : dixièmes'));L+=cells(10,x=0,y=-1.75,w=3.2,h=.5)
 if corr:L.append(node(1.6,-2.5,r'Huit centièmes : $\frac{8}{100}=0{,}08$',G))
 return pic(L)
def money(corr=False):
 L=[node(2.5,4.05,'Une grille entière = un euro')]
 L+=grid(45,x=2.3,s=.26,c=G if corr else B)
 for y in [.4,1.6,2.8]:
  L.append(rf'\draw[{B},fill={B}!5,line width=.8pt] (.6,{y}) circle (.44);')
  L.append(node(.6,y,'1 €'))
 L.append(node(2.5,-.7,'Une petite case = un centime'))
 if corr:L.append(node(2.5,-1.65,r'$3+\frac{45}{100}=3{,}45$ euros',G))
 return pic(L)
def counter(corr=False):
 L=[]
 for row,(start,vals,label) in enumerate([('45,8',['45,9','46,0','46,1'],'Compteur A : un dixième par pas'),('2,98',['2,99','3,00','3,01'],'Compteur B : un centième par pas')]):
  y=-row*2.6;L.append(node(3.4,y+1.3,label))
  for j,value in enumerate([start]+vals):
   x=j*1.85;c=G if corr and j else B
   L.append(rf'\draw[{c},line width=.8pt] ({x:.6f},{y-.35:.6f}) rectangle ({x+1.3:.6f},{y+.35:.6f});')
   L.append(node(x+.65,y,value if corr or j==0 else '?',c))
   if j<3:L.append(line(x+1.4,y,x+1.75,y,B,'->'))
 return pic(L)
def axis(start100,end100,points,y=0,corr=False):
 L=[line(0,y,5.85,y,B,'->')];span=end100-start100
 for i in range(11):
  x=i*.56;L.append(line(x,y-.1,x,y+.1))
  if i in [0,10]:
   value=(start100+i*span//10)/100;t=str(int(value)) if value==int(value) else str(value).replace('.','{,}')
   L.append(node(x,y-.45,'$'+t+'$'))
 active=[]
 for letter,value,given in points:
  if given or corr:
   x=(value-start100)/span*5.6;c=G if corr else B
   L += [rf'\fill[{c}] ({x:.6f},{y:.6f}) circle (2.2pt);',node(x,y+.5,'$'+letter+'$',c)]
   active.append((letter,value))
 if corr:
  for j,(letter,value) in enumerate(active):
   x=(j+.5)*5.6/len(active);v=str(value/100).replace('.','{,}');L.append(node(x,y-1.25,'$'+letter+' : '+v+'$',G))
 return L
def graduation(corr=False,course=False):
 L=[node(2.8,1.5,'De 2 à 3 : dix intervalles égaux')]
 L+=axis(200,300,[('A',240,True)] if course else [('A',240,True),('C',270,False),('B',280,True)],corr=corr)
 if course:
  L.append(node(2.8,-2.1,r'$\frac{24}{10}=2{,}4$',G));return pic(L)
 L.append(node(2.8,-2.6,'Zoom de 3,1 à 3,2'))
 L+=axis(310,320,[('D',316,True),('E',318,False)],y=-4.05,corr=corr)
 return pic(L)

FIGURES['cours_unite']=unit(course=True)
FIGURES['cours_centquarantetrois']=hundred_pair(143,True,True)
FIGURES['cours_boulier']=abacus(corr=True)
FIGURES['cours_zeros']=zero(True,True)
FIGURES['cours_droite']=graduation(True,True)
FIGURES['fiche_unite']=unit(course=True)
for stem,fun in [('dixiemes',bands),('echanger',unit),('virgule',abacus),('rangs',lambda corr=False:abacus((5,8,3,6),corr,True)),('convertir',reference),('zeros',zero),('monnaie',money),('grilles',lambda corr=False:hundred_pair(150 if corr else 143,corr,corr)),('compteurs',counter),('graduer',graduation)]:
 FIGURES[stem+'_enonce']=fun(corr=False);FIGURES[stem+'_corrige']=fun(corr=True)


# Audit final : variantes réservées au cours, sans modifier les exercices.
FIGURES['cours_centquarantetrois']=hundred_pair(146,True,True)
FIGURES['cours_boulier']=abacus((5,2,8),True).replace(r'$4+\frac{1}{10}+\frac{7}{100}=4{,}17$',r'$5+\frac{2}{10}+\frac{8}{100}=5{,}28$')
FIGURES['cours_zeros']=pic([node(3.55,4.05,'Deux grilles de même taille unité')]+grid(60,c=G)+grid(6,x=3.9,c=G)+[node(1.6,-.65,'A'),node(5.5,-.65,'B'),node(1.6,-1.45,r'$\frac{60}{100}=0{,}6$',G),node(5.5,-1.45,r'$\frac{6}{100}=0{,}06$',G)])
FIGURES['cours_droite']=pic([node(2.8,1.5,'De 2 à 3 : dix intervalles égaux')]+axis(200,300,[('A',260,True)],corr=True)+[node(2.8,-2.1,r'$\frac{26}{10}=2{,}6$',G)])

def zoom_fig():
 L=[node(2.6,1.5,'Un dixième contient dix centièmes')]+cells(10,1,y=0,c=G)
 L += [line(0,-.05,0,-.9,G,'dashed'),line(.52,-.05,5.2,-.9,G,'dashed')]
 L += cells(10,0,y=-1.5,h=.6)
 L += [node(.26,.95,r'\small $\frac{1}{10}$',G),node(2.6,-2.3,r'$\frac{1}{10}=\frac{10}{100}=0{,}1$ ; une petite case : $\frac{1}{100}=0{,}01$',G)]
 return pic(L)
def pieces_fig():
 L=[node(2.4,2.1,'Dix pièces de 10 centimes')]
 for k in range(10):
  x=(k%5)*1.05+.3;y=1.0-(k//5)*1.0
  L.append(rf'\draw[{B},fill=otOrange!15,line width=.8pt] ({x:.2f},{y:.2f}) circle (.4);');L.append(node(x,y,r'\small 10 c'))
 L.append(node(2.4,-.85,r'$10\times10$ centimes $=100$ centimes $=1$ euro',G))
 L.append(node(2.4,-1.45,r'10 centimes $=\frac{1}{10}$ d’euro $=0{,}10$ euro',G))
 return pic(L)
def bands_k(n,cap):
 rows=(n+9)//10;L=[node(2.6,1.45,'Chaque bande entière = une unité')]
 for j in range(rows):L+=cells(10,max(0,min(10,n-10*j)),y=-j*1.3,c=G)
 L.append(node(2.6,-(rows-1)*1.3-.65,cap,G))
 return pic(L)
def grid_fig(k,title,cap):
 return pic([node(1.6,4.05,title)]+grid(k,c=G)+[node(1.6,-.75,cap,G)])
def bar_grid(k10,k100,cap):
 L=[node(3.5,4.05,'Même unité : une bande et une grille')]+cells(10,k10,x=0,y=1.4,w=3.2,h=.5,c=G)+grid(k100,x=3.9,c=G)
 L += [node(1.6,2.25,r'\small dixièmes',B),node(5.5,-.4,r'\small centièmes',B),node(3.5,-1.1,cap,G)]
 return pic(L)
def money2(coins,cents,cap):
 L=[node(2.5,4.05,'Une grille entière = un euro')]+grid(cents,x=2.3,s=.26,c=G)
 for j in range(coins):
  y=.6+j*1.3;L.append(rf'\draw[{B},fill={B}!5,line width=.8pt] (.6,{y}) circle (.44);');L.append(node(.6,y,'1 €'))
 L += [node(2.5,-.7,'Une petite case = un centime'),node(2.5,-1.45,cap,G)]
 return pic(L)
def flow_dec(title,vals,step):
 L=[node(3.4,1.3,title)]
 for j,v in enumerate(vals):
  x=j*1.85;c=G if j else B
  L.append(rf'\draw[{c},line width=.8pt] ({x:.6f},-.35) rectangle ({x+1.3:.6f},.35);');L.append(node(x+.65,0,v,c))
  if j<len(vals)-1:L.append(line(x+1.4,0,x+1.75,0,B,'->'));L.append(node(x+1.57,.55,step,B))
 return pic(L)

FIGURES['319_cours_zoom']=zoom_fig()
FIGURES['319_cours_pieces']=pieces_fig()
FIGURES['319_q4_4392']=bands_k(23,r'$\frac{23}{10}=2+\frac{3}{10}=2{,}3$')
FIGURES['319_q4_4394']=grid_fig(60,'Une grille entière = une unité',r'Six colonnes : $\frac{6}{10}=\frac{60}{100}$')
FIGURES['319_q4_4395']=abacus((2,5,3),True).replace(r'$4+\frac{1}{10}+\frac{7}{100}=4{,}17$',r'$2+\frac{5}{10}+\frac{3}{100}=2{,}53$')
FIGURES['319_q4_4398']=abacus((4,7,0,5),True,True).replace(r'$58{,}36$ : le 3 vaut $\frac{3}{10}$',r'$47{,}05$ : le 5 vaut $\frac{5}{100}$')
FIGURES['319_q4_4397']=grid_fig(25,'Grille unité : centièmes',r'$\frac{25}{100}=0{,}25$')
FIGURES['319_q4_4401']=bar_grid(7,70,r'$\frac{7}{10}=\frac{70}{100}$ : $0{,}7=0{,}70$')
FIGURES['319_q4_4400']=money2(2,8,r'$2+\frac{8}{100}=2{,}08$ euros')
FIGURES['319_q4_4402']=hundred_pair(125,True,True)
FIGURES['319_q4_4403']=flow_dec('Un dixième par pas',['9,8','9,9','10,0','10,1'],r'\scriptsize $+0{,}1$')
FIGURES['319_q4_4393']=pic([node(2.8,1.5,'De 2 à 3 : dix intervalles égaux')]+axis(200,300,[('F',210,False),('G',290,False)],corr=True))

if __name__=='__main__':
 pairs={4392:'dixiemes',4394:'echanger',4395:'virgule',4398:'rangs',4397:'convertir',4401:'zeros',4400:'monnaie',4402:'grilles',4403:'compteurs',4393:'graduer'}
 descr={
 'cours_unite':'Grille unité de cent cases, une colonne verte de dix cases ; un dixième vaut dix centièmes.',
 'cours_centquarantetrois':'Deux grilles identiques : une entière et quarante-six cases vertes de la seconde, soit 1,46 unité.',
 'cours_boulier':'Boulier avec cinq unités, deux dixièmes et huit centièmes ; écriture verte 5,28.',
 'cours_zeros':'Deux grilles, soixante cases vertes sur A et six sur B : 0,6 et 0,06.',
 'cours_droite':'Point A six dixièmes après deux, repéré en vert à 2,6 et vingt-six dixièmes.',
 'fiche_unite':'Une grille unité de cent cases ; une colonne de dix centièmes représente un dixième.',
 'dixiemes_enonce':'Trois bandes unité divisées en dix cases égales non colorées.',
 'dixiemes_corrige':'Une bande entière verte et sept dixièmes de la suivante : dix-sept dixièmes.',
 'echanger_enonce':'Une grille unité vierge de dix colonnes de dix cases égales.',
 'echanger_corrige':'Trois colonnes vertes comptent trente centièmes, soit trois dixièmes.',
 'virgule_enonce':'Boulier à trois tiges U, d, c avec quatre billes, une bille et sept billes ; sans écriture décimale réponse.',
 'virgule_corrige':'Le même boulier, billes et réponse en vert : 4,17.',
 'rangs_enonce':'Boulier à dizaines, unités, dixièmes et centièmes représentant 58,36, sans valeur du chiffre 3 inscrite.',
 'rangs_corrige':'Boulier de 58,36 complété en vert : la valeur du chiffre 3 est trois dixièmes.',
 'convertir_enonce':'Une grille unité vierge en centièmes et une bande unité vierge en dixièmes.',
 'convertir_corrige':'Huit petites cases vertes sur cent et réponse verte : huit centièmes, 0,08.',
 'zeros_enonce':'Grilles unité A et B : cinq colonnes bleues sur A et cinq petites cases bleues sur B, sans nombres réponses.',
 'zeros_corrige':'Fractions et décimaux ajoutés en vert : cinquante centièmes, 0,5 ; cinq centièmes, 0,05.',
 'monnaie_enonce':'Trois pièces de un euro et quarante-cinq cases bleues sur une grille de cent cases valant un euro.',
 'monnaie_corrige':'Trois pièces de un euro et quarante-cinq centimes représentés en vert ; écriture réponse 3,45 euros.',
 'grilles_enonce':'Deux grilles unité en centièmes, cent quarante-trois cases bleues à dénombrer, sans valeur numérique réponse.',
 'grilles_corrige':'Cent cinquante cases vertes sur deux grilles unité après ajout de sept cases : 1,5 unité.',
 'compteurs_enonce':'Deux affichages initiaux, 45,8 et 2,98, suivis de trois cases inconnues chacun.',
 'compteurs_corrige':'Affichages suivants verts : 45,9, 46,0, 46,1 et 2,99, 3,00, 3,01.',
 'graduer_enonce':'Deux portions graduées, de deux à trois et de 3,1 à 3,2 ; points A, B et D sans abscisses réponses.',
 'graduer_corrige':'Points ajoutés en vert : C à 2,7 et E à 3,18 ; abscisses de tous les points complétées.'}
 def item(n):return {'fichier':n+'.png','alt':descr[n]}
 C={'cours':{'320':{str(i):item(n) for i,n in enumerate(list(FIGURES)[:5],1)}},'fiches':{'258':{'1':item('fiche_unite')}},'exercices':{str(id):{'1':item(n+'_enonce'),'2':item(n+'_corrige')} for id,n in pairs.items()}}
 for k,(n,a) in {'6':('319_cours_zoom','Bande unité en dixièmes ; un dixième agrandi en dix centièmes'),'7':('319_cours_pieces','Dix pièces de dix centimes : cent centimes, un euro')}.items():C['cours']['320'][k]={'fichier':n+'.png','alt':a}
 for k,a in {4392:'Trois bandes en dixièmes : deux entières et trois dixièmes verts, deux virgule trois',4394:'Grille de cent cases, six colonnes vertes : six dixièmes égalent soixante centièmes',4395:'Boulier : deux unités, cinq dixièmes et trois centièmes, deux virgule cinquante-trois',4398:'Boulier : quatre dizaines, sept unités, zéro dixième, cinq centièmes',4397:'Grille de cent cases, vingt-cinq vertes : zéro virgule vingt-cinq',4401:'Bande de sept dixièmes et grille de soixante-dix centièmes : même quantité',4400:'Deux pièces d’un euro et huit petites cases : deux euros huit centimes',4402:'Une grille pleine et vingt-cinq cases : un virgule vingt-cinq',4403:'Compteur de neuf virgule huit à dix virgule un, un dixième par pas',4393:'Portion de deux à trois en dixièmes : F à deux virgule un, G à deux virgule neuf'}.items():C['exercices'][str(k)]['3']={'fichier':f'319_q4_{k}.png','alt':a}
 C['fiches']['258']['2']={'fichier':'319_cours_zoom.png','alt':'Un dixième agrandi contient dix centièmes'}
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
