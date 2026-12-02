from pathlib import Path
import json
B='otNavy';G='otGreenDark'
def n(x,y,t,c=B,size=14):return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):return rf'\draw[{c},line width=.8pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c=B):return rf'\draw[{c},line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def dot(x,y,c=B):return rf'\draw[{c},fill={c}!12,line width=.8pt] ({x:.6f},{y:.6f}) circle (.100000);'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def array(r,c,corr=False,split=None,wrong=False,title=None,footer=None):
 mid=(c-1)*.25;L=[n(mid,1.05,title or f'{r} rangées de {c}',B,14)]
 for row in range(r):
  for col in range(c):L += [dot(col*.5,-row*.5,G if corr and (split is None or col>=split) else B)]
 if wrong:L += [dot(c*.5+.6,0),n(c*.5+.6,-1.0,'+1 jeton',B,12)]
 L += [n(mid,-r*.5-.65,footer or (f'{r} $\\times$ {c} = {r*c}' if corr else 'Total : ?'),G if corr else B,16)]
 return pic(L)
def remove_column(corr=False):
 L=[n(2.25,1.1,'Passer de 10 à 9 colonnes de 6',B,13)]
 for row in range(6):
  for col in range(10):
   x=col*.5;y=-row*.5;c=G if corr and col<9 else B;L += [dot(x,y,c)]
   if corr and col==9:L += [line(x-.12,y-.12,x+.12,y+.12),line(x-.12,y+.12,x+.12,y-.12)]
 L += [n(2.25,-4.05,'60 $-$ 6 = 54' if corr else 'Un groupe en moins : combien ?',G if corr else B,14)]
 return pic(L)
def packets(corr=False):
 L=[n(2.3,1.25,'6 paquets identiques',B,14)]
 for i in range(6):
  x=(i%2)*2.6;y=-(i//2)*1.5
  L += [rect(x,y-.45,2,.9,G if corr else B),n(x+1,y,'7' if corr else '?',G if corr else B,18)]
 L += [n(2.3,-4.45,'Total donné : 42 jetons',B,14)]
 return pic(L)
def groups(corr=False):
 L=[n(2.1,1.1,'18 jetons, paquets de 6',B,14)]
 for i in range(3):
  x=i*1.8;L += [rect(x-.3,-.85,1.2,1.2,G if corr else B)]
  for j in range(6):L += [dot(x+(j%3)*.3,-(j//3)*.5)]
 L += [n(2.1,-1.8,'6 $\\times$ 3 = 18' if corr else 'Des paquets complets ?',G if corr else B,14)]
 return pic(L)
def multiples():
 L=[n(3,2.0,'Compter des paquets de 4',B,14),line(-.2,0,6.4,0,B,'->')]
 for j in range(7):
  L += [line(j,-.12,j,.12),n(j,-.55,str(j*4),G,14)]
  if j<6:L += [line(j,.65,j+1,.65,G,'->'),n(j+.5,1.15,'+4',G,12)]
 L += [n(3,-1.4,'Chaque saut ajoute un paquet de 4.',B,12)]
 return pic(L)
def special(corr=False):
 L=[n(3,1.25,'Compter des groupes égaux',B,14)]
 for j,label in enumerate(['Paquets','Objets par paquet','Total']):L += [n(j*2.25,.45,label,B,11)]
 for i,(a,b) in enumerate([(1,47),(0,83),(10,9),(5,10)]):
  y=-.65-i*.85;L += [n(0,y,str(a),B,16),n(2.25,y,str(b),B,16),n(4.5,y,str(a*b) if corr else '?',G if corr else B,16)]
 L += [line(-.7,0,5.2,0),line(1.0,0,1.,-3.6,B+'!20'),line(3.5,0,3.5,-3.6,B+'!20')]
 return pic(L)
def vocab(corr=False):
 L=[n(2.2,1.3,'Nommer les rôles',B,14)]
 for x,v in [(0,'9'),(1.1,'$\\times$'),(2.2,'4'),(3.3,'='),(4.4,'36')]:L += [n(x,0,v,B,18)]
 for j,label in enumerate(['facteur','facteur','produit']):
  x=j*2.2;L += [line(x,-.4,x,-.9,G if corr else B),n(x,-1.5,label if corr else '?',G if corr else B,13)]
 return pic(L)
def bags(corr=False):
 L=[n(3.2,1.35,'7 sacs de 9 pommes',B,14)]
 for i in range(7):
  x=(i%4)*1.9;y=-(i//4)*2.0;c=G if corr and i>=5 else B
  L += [rect(x-.25,y-.95,1.2,1.3,c)]
  for j in range(9):L += [dot(x+(j%3)*.32,y-(j//3)*.32,c)]
 L += [n(3.2,-4.05,'45 + 18 = 63 pommes' if corr else 'Total de pommes : ?',G if corr else B,14)]
 return pic(L)
def pairs(value,extra=False):
 count=value//2;cols=3 if count>15 else 4;rows=(count+cols-1)//cols
 L=[n((cols-1)*.8,1.0,f'{value} objets'+(' puis un de plus' if extra else ' regroupés par deux'),B,13)]
 for i in range(count):
  x=(i%cols)*1.6;y=-(i//cols)*.55
  L += [rect(x-.2,y-.2,.78,.4,G),dot(x,y),dot(x+.38,y)]
 if extra:L += [dot((cols-1)*1.6+1.05,0,G),n((cols-1)*1.6+1.05,-.7,'seul',G,11)]
 L += [n((cols-1)*.8,-rows*.55-.65,f'{count} paires'+(' et 1 objet seul' if extra else ', aucun objet seul'),G,13)]
 return pic(L)
FIGURES={'cours_rectangle':array(3,8,True),'cours_appui':array(5,7,True,split=5,title='Sept groupes de cinq',footer='25 + 10 = 35'),'cours_multiples':multiples(),'cours_paires':pairs(26,True),'fiche_rectangle':array(3,8,True)}
for oid in range(4662,4671):
 if oid==4662:a,b=array(4,7),array(4,7,True)
 elif oid==4663:a,b=remove_column(),remove_column(True)
 elif oid==4664:a,b=packets(),packets(True)
 elif oid==4665:a,b=groups(),groups(True)
 elif oid==4666:a,b=special(),special(True)
 elif oid==4667:a,b=vocab(),vocab(True)
 elif oid==4668:a,b=bags(),bags(True)
 elif oid==4669:a,b=array(6,9,title='54 boutons à regrouper par deux',footer='Des paires complètes ?'),pairs(54)
 else:a,b=array(7,7,wrong=True,title='Proposition de Lina',footer='49 + 1 : combien ?'),array(7,8,True,split=7,title='Huit colonnes de sept',footer='49 + 7 = 56')
 FIGURES[f'ex{oid}_enonce']=a;FIGURES[f'ex{oid}_corrige']=b
FIGURES['ex4669_impair']=pairs(54,True)
M={'cours':{'340':{}},'fiches':{'278':{}},'exercices':{}}
alts={'cours_rectangle':'Trois rangées de huit jetons ; 24 jetons, produit en vert, même collection lue par lignes ou colonnes.','cours_appui':'Sept colonnes de cinq : cinq colonnes bleues font 25, deux colonnes vertes font 10 ; 25 plus 10 donnent 35.','cours_multiples':'Droite des multiples de quatre : 0, 4, 8, 12, 16, 20, 24 ; six sauts égaux de quatre, valeurs en vert.','cours_paires':'Vingt-six objets forment treize paires ; un objet vert ajouté reste seul : vingt-sept est impair.'}
for j,key in enumerate(['cours_rectangle','cours_appui','cours_multiples','cours_paires'],1):M['cours']['340'][str(j)]={'fichier':key+'.png','alt':alts[key]}
M['fiches']['278']['1']={'fichier':'fiche_rectangle.png','alt':alts['cours_rectangle']}
details={4662:('Quatre rangées de sept jetons, total à chercher.','Quatre rangées de sept jetons ; produit 28 en vert.'),4663:('Dix colonnes de six jetons ; passage à neuf colonnes à expliquer, quantité à chercher.','Dix colonnes de six ; une colonne de six barrée, cinquante-quatre jetons conservés en vert : 60 moins 6 égale 54.'),4664:('Six paquets identiques, contenus inconnus ; total donné de 42 jetons.','Six paquets identiques contiennent chacun sept jetons, réponses en vert ; total 42.'),4665:('Dix-huit jetons répartis dans trois cadres contenant six jetons ; chercher si les paquets sont complets.','Trois paquets complets de six jetons ; 6 fois 3 égale 18, produit en vert.'),4666:('Tableau : un paquet de 47, zéro paquet de 83, dix paquets de 9, cinq paquets de 10 ; quatre totaux à chercher.','Tableau complété en vert : totaux 47, 0, 90 et 50 pour les quatre situations.'),4667:('Égalité donnée 9 fois 4 égale 36 ; les étiquettes des trois nombres sont à compléter.','Les nombres 9 et 4 portent chacun l’étiquette facteur, le nombre 36 porte produit ; étiquettes en vert.'),4668:('Sept cadres contenant chacun neuf jetons représentent sept sacs de neuf pommes ; total à chercher.','Sept sacs de neuf pommes ; cinq sacs bleus donnent 45, deux sacs verts donnent 18 : total 63 en vert.'),4669:('Cinquante-quatre boutons en six rangées de neuf, à regrouper par deux ; parité à chercher.','Cinquante-quatre boutons rangés en vingt-sept paires encadrées en vert ; aucun bouton seul.'),4670:('Proposition de Lina : quarante-neuf jetons en carré sept par sept et un seul jeton en plus ; résultat à chercher.','Rectangle sept par huit : quarante-neuf jetons bleus et une colonne verte de sept ; total 56 en vert.')}
for oid in range(4662,4671):M['exercices'][str(oid)]={str(j):{'fichier':f'ex{oid}_{suffix}.png','alt':details[oid][j-1]} for j,suffix in [(1,'enonce'),(2,'corrige')]}
M['exercices']['4669']['3']={'fichier':'ex4669_impair.png','alt':'Vingt-sept paires de boutons et un bouton vert isolé : cinquante-cinq boutons, nombre impair.'}
if __name__=='__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2),encoding='utf8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
def table_rows(rows, title):
    L = [n(3, 1.25, title, B, 14)]
    for j, label in enumerate(['Paquets', 'Objets par paquet', 'Total']):
        L += [n(j * 2.25, .45, label, B, 11)]
    for i, (a, b) in enumerate(rows):
        y = -.65 - i * .85
        L += [n(0, y, str(a), B, 16), n(2.25, y, str(b), B, 16), n(4.5, y, str(a * b), G, 16)]
    h = len(rows) * .85 + .2
    L += [line(-.7, 0, 5.2, 0), line(1.0, 0, 1.0, -h, B + '!20'), line(3.5, 0, 3.5, -h, B + '!20')]
    return pic(L)


def vocab2(a, b):
    L = [n(2.2, 1.3, 'Nommer les rôles', B, 14)]
    for x, v in [(0, str(a)), (1.1, '$\\times$'), (2.2, str(b)), (3.3, '='), (4.4, str(a * b))]:
        L += [n(x, 0, v, B, 18)]
    for j, label in enumerate(['facteur', 'facteur', 'produit']):
        x = j * 2.2
        L += [line(x, -.4, x, -.9, G), n(x, -1.5, label, G, 13)]
    L += [n(2.2, -2.4, '%d est un multiple de %d et de %d' % (a * b, a, b), G, 13)]
    return pic(L)


FIGURES['cours_zero_un_dix'] = table_rows([(1, 25), (0, 25), (10, 25)], 'Un, zéro ou dix paquets de 25')
FIGURES['fiche_paires'] = pairs(26, True)
FIGURES['ex4662_q4_corrige'] = array(3, 9, True)
FIGURES['ex4663_q4_corrige'] = array(8, 9, True, title='Neuf colonnes de huit : une de moins que dix')
FIGURES['ex4664_q4_corrige'] = array(9, 6, True, title='Neuf rangées de six')
FIGURES['ex4665_q4_corrige'] = array(6, 4, True, title='24 : six paquets de 4', footer='6 $\\times$ 4 = 24')
FIGURES['ex4666_q4_corrige'] = table_rows([(1, 0), (10, 10), (0, 10)], 'Zéro, un et dix')
FIGURES['ex4667_q4_corrige'] = vocab2(6, 8)
FIGURES['ex4668_q4_corrige'] = array(7, 8, True, title='Sept sacs de huit pommes')
FIGURES['ex4669_q4_corrige'] = pairs(36)
FIGURES['ex4670_q4_corrige'] = array(6, 8, True, split=7, title='Huit colonnes de six', footer='42 + 6 = 48')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
