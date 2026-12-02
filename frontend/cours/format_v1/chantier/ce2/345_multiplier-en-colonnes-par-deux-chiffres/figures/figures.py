from pathlib import Path
import json
B='otNavy';G='otGreenDark'
def n(x,y,t,c=B,size=18):return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):return rf'\draw[{c},line width=.8pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c=B):return rf'\draw[{c},fill={c}!4,line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def digits(value,y,c=G):return [n(4.5-1.5*j,y,v,c,22) for j,v in enumerate(str(value)[::-1])]
def headers(a,b):
 L=[n(1.7,3.1,f'{a} $\\times$ {b}',B,18)]
 for j,h in enumerate(['M','C','D','U']):L += [n(j*1.5,1.8,h,B,16)]
 L += [line(-.6,1.4,5.1,1.4,B+'!40')]+digits(a,0,B)+digits(b,-1.1,B)+[n(-1.15,-1.1,r'$\times$',B,22),line(-.6,-1.8,5.1,-1.8)]
 return L
def full(a,b,corr=False):
 assert 10<=a<=999 and 10<=b<=99 and a*b<10000
 L=headers(a,b);u=b%10;t=b//10*10
 for y,label,val in [(-2.6,f'$\\times {u}$' if corr else 'Unités',a*u),(-3.8,f'$\\times {t}$' if corr else 'Dizaines',a*t)]:
  L += [n(-2.8,y,label,B,14)]
  if corr:L += digits(val,y)
  else:
   for x in [0,1.5,3,4.5]:L += [rect(x-.27,y-.27,.54,.54)]
 L += [n(-1.15,-3.8,'+',B,22),line(-.6,-4.5,5.1,-4.5)]
 if corr:L += digits(a*b,-5.25)
 else:
  for x in [0,1.5,3,4.5]:L += [rect(x-.27,-5.52,.54,.54)]
 return pic(L)
def one(a,b,shift=False):
 factor=b*(10 if shift else 1);L=headers(a,factor)+digits(a*factor,-2.6)
 carry=0
 for j,char in enumerate(str(a)[::-1]):
  carry=(int(char)*b+carry)//10
  if carry and j<len(str(a))-1:
   assert not shift,'Les cas décalés illustrés sont sans retenue.'
   x=3-1.5*j;L += [rf'\draw[{G},line width=.7pt] ({x:.6f},.800000) circle (.270000);',n(x,.8,str(carry),G,13)]
 return pic(L)
def strips(count,value,left,corr=False,context=None):
 width=8;h=1.6;split=width*left/count
 L=[n(4,3.3,context or f'{count} groupes de {value}',B,16),n(split/2,2.35,f'{left} groupes',B,15),n((split+8)/2,2.35,f'{count-left} groupes',B,15)]
 L += [rect(0,0,split,h,G if corr else B),rect(split,0,8-split,h,G if corr else B)]
 for j in range(1,count):
  if j!=left:L += [line(width*j/count,0,width*j/count,h,(G if corr else B)+'!35','line width=.4pt')]
 if corr:
  sp=lambda v:f'{v:,}'.replace(',',chr(92)+',');L += [n(split/2,-.8,sp(left*value),G,20),n((split+8)/2,-.8,sp((count-left)*value),G,20),n(4,-1.9,f'{sp(left*value)} + {sp((count-left)*value)} = {sp(count*value)}',G,18)]
 else:L += [n(4,-1,'Total à chercher',B,18)]
 return pic(L)
def cartons():
 L=[n(3.8,3,'18 cartons de 245 feuilles',B,16),n(1.5,2,'10 cartons',B,16),n(6,2,'8 cartons',B,16)]
 for start,count,cols in [(0,10,5),(4.8,8,4)]:
  for j in range(count):L += [rect(start+(j%cols)*.7,-(j//cols)*1.05,.5,.65)]
 L += [n(3.8,-2.1,'Total à chercher',B,18)]
 return pic(L)
FIGURES={'cours_groupes':strips(16,234,10,True),'cours_unites':one(234,6),'cours_dizaines':one(234,1,True),'cours_234_16':full(234,16,True),'cours_125_24':full(125,24,True),'fiche_234_16':full(234,16,True)}
DATA={4716:(23,12),4717:(46,23),4718:(125,14),4719:(308,25),4720:(548,16),4721:(217,30),4722:(32,24),4723:(245,18),4724:(34,12)}
for oid,(a,b) in DATA.items():
 FIGURES[f'ex{oid}_enonce']=full(a,b)
 FIGURES[f'ex{oid}_corrige']=full(a,b,True)
FIGURES['ex4722_enonce']=strips(24,32,20,context='24 rangées de 32 sièges')
FIGURES['ex4723_enonce']=cartons()
FIGURES['ex4717_unites']=one(46,3)
FIGURES['ex4718_dizaines']=one(125,1,True)
FIGURES['ex4720_unites']=one(548,6)
M={'cours':{'346':{}},'fiches':{'284':{}},'exercices':{}}
for j,(key,alt) in enumerate([
 ('cours_groupes','Seize groupes de 234 séparés en dix et six groupes, bandes réellement divisées ; quantités 2 340 et 1 404, total 3 744 en vert.'),
 ('cours_unites','Première multiplication 234 fois 6, retenues 2 dizaines et 2 centaines entourées ; résultat 1 404 en vert.'),
 ('cours_dizaines','Nouvelle multiplication 234 fois 10, aucune ancienne retenue reprise ; résultat 2 340 en vert, zéro dans U.'),
 ('cours_234_16','234 fois 16 posé : lignes 1 404 et 2 340, facteurs 6 et 10 indiqués, somme 3 744 ; produits verts.'),
 ('cours_125_24','125 fois 24 posé, lignes 500 et 2 500 pour quatre et vingt fois ; somme 3 000 en vert.')],1):M['cours']['346'][str(j)]={'fichier':key+'.png','alt':alt}
M['fiches']['284']['1']={'fichier':'fiche_234_16.png','alt':'234 fois 16 posé, première ligne 1 404, deuxième 2 340, somme 3 744 ; chiffres des réponses verts.'}
for oid,(a,b) in DATA.items():
 M['exercices'][str(oid)]={'1':{'fichier':f'ex{oid}_enonce.png','alt':f'{a} fois {b} posé, rangs M C D U ; deux lignes intermédiaires et ligne du total laissées vides.'},'2':{'fichier':f'ex{oid}_corrige.png','alt':f'{a} fois {b} posé, lignes {a*(b%10)} et {a*(b//10)*10}, total {a*b}, chiffres et valeurs complétés en vert.'}}
M['exercices']['4722']['1']['alt']='Vingt-quatre rangées de 32 sièges, séparées en vingt et quatre bandes ; quantité par rangée donnée, total et opération à chercher.'
M['exercices']['4723']['1']['alt']='Dix cartons et huit cartons réellement dessinés, 245 feuilles dans chacun ; total et opération à chercher.'
for oid,key,a,b,shift in [(4717,'ex4717_unites',46,3,False),(4718,'ex4718_dizaines',125,1,True),(4720,'ex4720_unites',548,6,False)]:M['exercices'][str(oid)]['3']={'fichier':key+'.png','alt':f'Étape isolée {a} fois {b*10 if shift else b}, résultat {a*b*(10 if shift else 1)} en vert, retenues propres à cette étape uniquement.'}
if __name__=='__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2),encoding='utf-8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
def fm(v):
    return f'{v:,}'.replace(',', '\\,')


def encadre_lin(a, b, lo_a, lo_b, hi_a, hi_b, titre):
    lo = lo_a * lo_b; hi = hi_a * hi_b; x = 7 * (a * b - lo) / (hi - lo)
    L = [n(3.5, 1.5, titre, B, 15),
         line(0, 0, 7, 0), line(0, -.15, 0, .15), line(7, -.15, 7, .15),
         n(0, -.6, f'{lo_a} $\\times$ {lo_b}', B, 12), n(0, -1.15, fm(lo), B, 14),
         n(7, -.6, f'{hi_a} $\\times$ {hi_b}', B, 12), n(7, -1.15, fm(hi), B, 14),
         line(x, -.2, x, .2, G, 'line width=1.6pt'), n(x, .65, f'{a} $\\times$ {b} = {fm(a * b)}', G, 14)]
    return pic(L)


def barre2(a, b, titre, la, lb, bas):
    u = 6.0 / (a + b)
    L = [n(3, 1.25, titre, B, 15),
         rect(0, 0, a * u, .8, B), n(a * u / 2, .4, la, B, 13),
         rect(a * u, 0, b * u, .8, G), n(a * u + b * u / 2, -.4, lb, G, 13),
         n(3, -1.1, bas, G, 15)]
    return pic(L)


FIGURES['cours_encadrement'] = encadre_lin(234, 16, 234, 10, 234, 20, '16 est entre 10 et 20')
FIGURES['cours_45_12'] = strips(12, 45, 10, True, '12 boîtes de 45 crayons')
FIGURES['cours_52_13'] = full(52, 13, True)
FIGURES['fiche_groupes'] = strips(16, 234, 10, True)
FIGURES['fiche_125_24'] = full(125, 24, True)
FIGURES['ex4716_q1_corrige'] = strips(12, 23, 10, True, '12 groupes de 23')
FIGURES['ex4716_q4_corrige'] = full(31, 13, True)
FIGURES['ex4717_q4_corrige'] = full(57, 24, True)
FIGURES['ex4718_q4_corrige'] = full(215, 13, True)
FIGURES['ex4719_q4_corrige'] = full(204, 15, True)
FIGURES['ex4720_q1_corrige'] = encadre_lin(548, 16, 500, 16, 600, 16, '548 est entre 500 et 600')
FIGURES['ex4720_q4_corrige'] = full(467, 18, True)
FIGURES['ex4721_q3_corrige'] = one(217, 3)
FIGURES['ex4721_q4_corrige'] = full(154, 40, True)
FIGURES['ex4722_q3_corrige'] = barre2(768, 32, 'Besoin : 800 sièges', '768 sièges', '32', 'il manque 32 sièges')
FIGURES['ex4722_q4_corrige'] = full(32, 26, True)
FIGURES['ex4723_q3_corrige'] = barre2(4410, 90, 'Feuilles des cartons et de la réserve', '4 410 des cartons', '90', 'en tout : 4 500 feuilles')
FIGURES['ex4723_q4_corrige'] = full(245, 12, True)
FIGURES['ex4724_q3_corrige'] = encadre_lin(34, 12, 34, 10, 34, 20, '12 est entre 10 et 20')
FIGURES['ex4724_q4_corrige'] = full(27, 14, True)


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
