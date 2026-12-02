from pathlib import Path
import json
B='otNavy';G='otGreenDark'
def n(x,y,t,c=B,size=16):return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):return rf'\draw[{c},line width=.8pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c=B):return rf'\draw[{c},fill={c}!4,line width=.8pt,rounded corners=2pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def fmt(a):return f'{a:,}'.replace(',',r'\,')

def chain(a,steps,corr=False,infer_factor=False):
 assert a>=0 and steps in (2,3) and a*2**steps<=10000
 L=[n(-.8,1.35,f'Départ : {fmt(a)}' if infer_factor else f'{fmt(a)} $\\times$ {2**steps}',B,18)]
 for j in range(steps+1):
  y=-2.1*j;c=G if corr and j>0 else B
  value=fmt(a*2**j) if j==0 or corr else '?'
  label=('Départ' if j==0 else f'Double {j}') if infer_factor else f'{2**j} fois'
  L += [rect(-1,y-.45,2,.9,c),n(0,y,value,c,20),n(-2.7,y,label,B,14)]
  if j<steps:
   L += [line(0,y-.62,0,y-1.48,B,'-{Stealth[length=2.2mm]}'),n(1.05,y-1.05,r'$\times 2$',B,16)]
 return pic(L)

def groups(a,steps,corr=False,unit='jetons'):
 assert steps in (2,3)
 L=[n(2.4,2.25,f'Chaque groupe : {a} {unit}',B,16)]
 for j in range(steps+1):
  k=2**j;y=-2.2*j;rows=2 if k==8 else 1;cy=y-.47*(rows-1)
  L += [n(-1.45,cy,f'{k} groupe'+('s' if k>1 else ''),B,13)]
  for p in range(k):
   x=(p%4)*1.35;yy=y-(p//4)*.94
   L += [rect(x,yy-.35,1.08,.7),n(x+.54,yy,str(a),B,16)]
  val=str(a*k) if j==0 or corr else '?';c=G if corr and j>0 else B
  L += [n(6.05,cy,val,c,20)]
 L += [n(6.05,1.15,'Total',B,14)]
 return pic(L)

def concrete():
 L=[n(2.5,1.25,'3 jetons par sachet',B,16)]
 for j in range(4):
  k=2**j;y=-2.3*j;rows=2 if k==8 else 1;cy=y-.5*(rows-1)
  L += [n(-1.25,cy,f'{k} sachet'+('s' if k>1 else ''),B,13)]
  for p in range(k):
   x=(p%4)*1.35;yy=y-(p//4)
   L += [rect(x,yy-.34,1.08,.68)]
   for q in range(3):
    c=G if j>0 and p>=k//2 else B
    L += [rf'\draw[{c},fill={c}!12,line width=.8pt] ({x+.24+.3*q:.6f},{yy:.6f}) circle (.070000);']
  L += [n(6.05,cy,str(3*k),G if j>0 else B,20)]
 L += [n(6.05,1.25,'Jetons',B,14)]
 return pic(L)

def regroup():
 L=[n(2.25,1.3,'Réunir les groupes par deux',B,16)]
 for j in range(4):
  y=-1.65*j
  L += [rect(-.16,y-.56,2.92,1.12,G)]
  for x in [0,1.5]:L += [rect(x,y-.38,1.1,.76),n(x+.55,y,'125',B,16)]
  L += [line(2.95,y,3.7,y,G,'-{Stealth[length=2.2mm]}'),n(4.4,y,'250',G,18)]
 L += [n(2.2,-6.25,r'8 $\times$ 125 = 4 $\times$ 250',G,16),n(2.2,-7.15,r'Total : 1\,000',G,18)]
 return pic(L)

FIGURES={'cours_sachets':concrete(),'cours_45_4':chain(45,2,True),'cours_27_8':chain(27,3,True),'fiche_27_8':chain(27,3,True)}
SPECS={4698:('groupes',18,2),4699:('chaine',16,2),4700:('chaine',13,3),4701:('chaine',37,2),4702:('chaine',125,3),4703:('chaine',26,2),4704:('groupes',28,2),4705:('groupes',75,3),4706:('chaine',23,2)}
for oid,(kind,a,steps) in SPECS.items():
 for corr,tag in [(False,'enonce'),(True,'corrige')]:
  FIGURES[f'ex{oid}_{tag}']=groups(a,steps,corr,'g' if oid==4705 else 'élèves' if oid==4704 else 'jetons') if kind=='groupes' else chain(a,steps,corr,infer_factor=oid==4701 and not corr)
EXTRAS={'ex4699_centaines':(75,2),'ex4700_quatre_huit':(25,3),'ex4701_prolongement':(37,3),'ex4706_prolongement':(23,3)}
for key,(a,steps) in EXTRAS.items():FIGURES[key]=chain(a,steps,True)
FIGURES['ex4702_regroupement']=regroup()
M={'cours':{'344':{}},'fiches':{'282':{}},'exercices':{}}
for j,(key,alt) in enumerate([
 ('cours_sachets','Un, deux, quatre puis huit sachets de trois jetons réellement dessinés ; quantités 3, 6, 12 et 24, derniers totaux en vert.'),
 ('cours_45_4','Deux doubles de 45 : 45, 90 puis 180 ; une fois, deux fois et quatre fois 45, résultats en vert.'),
 ('cours_27_8','Trois doubles de 27 : 27, 54, 108 puis 216 ; résultats en vert, chaque flèche signifie multiplier par deux.')],1):
 M['cours']['344'][str(j)]={'fichier':key+'.png','alt':alt}
M['fiches']['282']['1']={'fichier':'fiche_27_8.png','alt':'Trois doubles de 27, 54 puis 108 puis 216 ; les résultats intermédiaires et le résultat final sont verts.'}
for oid,(kind,a,steps) in SPECS.items():
 unit='g' if oid==4705 else 'élèves' if oid==4704 else 'jetons'
 first=f'{steps} flèches multiplier par deux depuis {a}, cases suivantes à compléter, repères une fois puis deux et quatre fois'+(' puis huit fois.' if steps==3 else '.')
 if kind=='groupes':first=f'Un, deux, quatre'+(' puis huit' if steps==3 else '')+f' groupes égaux de {a} {unit} ; contenu de chaque groupe donné, totaux à chercher.'
 if oid==4701:first='Départ 37, deux flèches multiplier par deux, deux résultats à compléter ; facteur total à identifier sans être indiqué.'
 second=f'Doubles successifs de {a} : '+', '.join(str(a*2**j) for j in range(steps+1))+' ; résultats complétés en vert.'
 M['exercices'][str(oid)]={'1':{'fichier':f'ex{oid}_enonce.png','alt':first},'2':{'fichier':f'ex{oid}_corrige.png','alt':second}}
for key,(a,steps) in EXTRAS.items():
 oid=key.split('_')[0][2:];M['exercices'][oid]['3']={'fichier':key+'.png','alt':f'Chaîne de {steps} doubles depuis {a}, étapes '+', '.join(str(a*2**j) for j in range(1,steps+1))+', résultats en vert.'}
M['exercices']['4702']['3']={'fichier':'ex4702_regroupement.png','alt':'Huit groupes de 125 réunis par paires dans quatre cadres verts ; chaque paire vaut 250, même total 1 000 en vert.'}
if __name__=='__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2),encoding='utf-8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
def moitie_bar(total, unite):
    h = total // 2
    L = [n(3, 1.25, f'{total} {unite} en deux groupes égaux', B, 15),
         rect(0, 0, 3, .8, G), rect(3, 0, 3, .8, G), n(1.5, .4, str(h), G, 18), n(4.5, .4, str(h), G, 18),
         n(3, -.7, f'{h} + {h} = {total}', G, 16)]
    return pic(L)


def somme_bar(a, b, la, lb, unite):
    u = 6.0 / (a + b)
    L = [n(3, 1.25, f'{la} et {lb}', B, 15),
         rect(0, 0, a * u, .8, B), n(a * u / 2, .4, f'{a} {unite}', B, 15),
         rect(a * u, 0, b * u, .8, G), n(a * u + b * u / 2, .4, f'{b}', G, 15),
         n(3, -.7, f'en tout : {a + b} {unite}', G, 16)]
    return pic(L)


def groupes_cmp(a, k1, k2):
    L = [n(2.6, 1.2, f'Groupes de {a}', B, 16)]
    for row, (k, lab, c) in enumerate([(k1, 'Lina', B), (k2, 'Il faut', G)]):
        y = -1.3 * row
        L += [n(-1.3, y, lab, c, 14)]
        for p in range(k):
            L += [rect(p * 1.2, y - .35, 1.0, .7, c), n(p * 1.2 + .5, y, str(a), c, 15)]
        L += [n(6.5, y, f'{k} groupes : {a * k}', c, 14)]
    return pic(L)


FIGURES['cours_19_4'] = chain(19, 2, True)
FIGURES['cours_40_8'] = chain(40, 3, True)
FIGURES['cours_probleme_cartes'] = groups(25, 2, True, 'cartes')
FIGURES['cours_15_8'] = chain(15, 3, True)
FIGURES['fiche_45_4'] = chain(45, 2, True)
FIGURES['fiche_sachets'] = concrete()
FIGURES['ex4698_q4_corrige'] = groups(18, 3, True, 'jetons')
FIGURES['ex4699_q4_corrige'] = chain(120, 2, True)
FIGURES['ex4700_q2_corrige'] = chain(45, 3, True)
FIGURES['ex4700_q4_corrige'] = chain(35, 3, True)
FIGURES['ex4701_q4_corrige'] = chain(49, 3, True)
FIGURES['ex4702_q2_corrige'] = chain(1200, 2, True)
FIGURES['ex4702_q4_corrige'] = chain(625, 3, True)
FIGURES['ex4703_q4_corrige'] = chain(12, 3, True)
FIGURES['ex4704_q3_corrige'] = moitie_bar(112, 'élèves')
FIGURES['ex4704_q4_corrige'] = groups(28, 3, True, 'élèves')
FIGURES['ex4705_q3_corrige'] = somme_bar(600, 100, 'graines', 'récipient', 'g')
FIGURES['ex4705_q4_corrige'] = groups(125, 2, True, 'g')
FIGURES['ex4706_q1_corrige'] = groupes_cmp(23, 3, 4)
FIGURES['ex4706_q4_corrige'] = chain(32, 3, True)


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
