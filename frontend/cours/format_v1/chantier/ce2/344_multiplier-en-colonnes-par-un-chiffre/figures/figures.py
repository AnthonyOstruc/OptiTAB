from pathlib import Path
import json
B='otNavy';G='otGreenDark'
def n(x,y,t,c=B,size=18):return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):return rf'\draw[{c},line width=.8pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c=B,fill=False):return rf'\draw[{c},line width=.8pt{",fill="+c+"!4" if fill else ""}] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def dot(x,y,c=B):return rf'\draw[{c},fill={c}!12,line width=.8pt] ({x:.6f},{y:.6f}) circle (.075000);'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def calculation(a,b,mode='vide'):
 assert 10<=a<=999 and 1<=b<=9 and mode in ('vide','complet','unites')
 L=[n(2.2,3.25,f'{a} $\\times$ {b}',B,18)]
 for i,h in enumerate(['M','C','D','U']):L += [n(i*1.5,1.85,h,B,16)]
 L += [line(-.6,1.43,5.1,1.43,B+'!40')]
 for j,char in enumerate(str(a)[::-1]):L += [n(4.5-1.5*j,0,char,B,22)]
 L += [n(-1.15,-1.15,r'$\times$',B,22),n(4.5,-1.15,str(b),B,22),line(-.6,-1.85,5.1,-1.85)]
 if mode=='complet':
  for j,char in enumerate(str(a*b)[::-1]):L += [n(4.5-1.5*j,-2.65,char,G,22)]
 elif mode=='unites':
  L += [n(4.5,-2.65,str(a%10*b%10),G,22)]
  for x in [0,1.5,3]:L += [rect(x-.32,-2.97,.64,.64,B)]
 else:
  for x in [0,1.5,3,4.5]:L += [rect(x-.32,-2.97,.64,.64,B)]
 carry=0
 for j,char in enumerate(str(a)[::-1]):
  carry=(int(char)*b+carry)//10
  if j<len(str(a))-1 and carry and (mode=='complet' or mode=='unites' and j==0):
   x=4.5-1.5*(j+1)
   L += [rf'\draw[{G},line width=.7pt] ({x:.6f},.800000) circle (.270000);',n(x,.8,str(carry),G,13)]
 return pic(L)

def exchange(total):
 assert total in (18,32)
 tens,units=divmod(total,10);cols=6 if total==18 else 8
 L=[n(1.1,2.65,f'{total} unités',B,18),n(5.8,2.65,f'{tens} dizaine'+('s' if tens>1 else '')+f' et {units} unités',G,16)]
 for i in range(total):L += [dot((i%cols)*.34,1.5-(i//cols)*.34)]
 L += [line(3.1,.9,3.9,.9,G,'-{Stealth[length=2.2mm]}')]
 for j in range(tens):
  x=4.4+j*.45;L += [rect(x,-.25,.25,2.3,G,True)]
  for i in range(1,10):L += [line(x,-.25+.23*i,x+.25,-.25+.23*i,G+'!55')]
 ux=4.4+tens*.45+.5
 for i in range(units):L += [dot(ux+(i%4)*.34,1.5-(i//4)*.34,G)]
 L += [n(4.9+tens*.2,-1.15,f'{total} = {tens*10} + {units}',G,18)]
 return pic(L)

def boxes():
 L=[n(3.1,1.5,'Trois boîtes identiques',B,18)]
 for j in range(3):L += [rect(j*2.25,0,1.75,.85,B,True),n(j*2.25+.875,.425,'246',B,20)]
 L += [n(3.1,-.9,r'246 + 246 + 246',B,18),n(3.1,-1.85,'Total à calculer',B,16)]
 return pic(L)

def problem(count,value,kind,content):
 L=[n(2.7,2.3,f'{count} {kind}',B,18),n(2.7,1.45,f'{value} {content}',B,16)]
 for j in range(count):
  x=(j%4)*1.65;y=-(j//4)*1.35
  L += [rect(x,y-.38,1.2,.76,B,True),n(x+.6,y,str(value),B,18)]
 L += [n(2.7,-2.6,'Total à chercher',B,16)]
 return pic(L)

FIGURES={'cours_boites':boxes(),'cours_echange':exchange(18),'cours_246_3':calculation(246,3,'complet'),'cours_325_4':calculation(325,4,'complet'),'fiche_246_3':calculation(246,3,'complet')}
DATA={4707:(123,3),4708:(247,4),4709:(386,4),4710:(507,6),4711:(875,8),4712:(409,5),4713:(248,6),4714:(125,7),4715:(38,4)}
for oid,(a,b) in DATA.items():
 FIGURES[f'ex{oid}_enonce']=calculation(a,b)
 FIGURES[f'ex{oid}_corrige']=calculation(a,b,'complet')
FIGURES['ex4713_enonce']=problem(6,248,'paquets','étiquettes par paquet')
FIGURES['ex4714_enonce']=problem(7,125,'classes','feuilles par classe')
FIGURES['ex4708_unites']=calculation(247,4,'unites')
FIGURES['ex4715_echange']=exchange(32)
M={'cours':{'345':{}},'fiches':{'283':{}},'exercices':{}}
for j,(key,alt) in enumerate([
 ('cours_boites','Trois boîtes de 246 jetons, addition de trois quantités égales, total à calculer.'),
 ('cours_echange','Dix-huit unités réellement dessinées échangées en une dizaine de dix et huit unités vertes ; 18 = 10 + 8.'),
 ('cours_246_3','246 fois 3 posé dans M C D U ; retenues 1 dizaine et 1 centaine, produit 738 complété en vert.'),
 ('cours_325_4','325 fois 4 posé ; retenues 2 dizaines et 1 centaine, résultat 1 300 en vert, zéros conservés.')],1):M['cours']['345'][str(j)]={'fichier':key+'.png','alt':alt}
M['fiches']['283']['1']={'fichier':'fiche_246_3.png','alt':'Multiplication 246 fois 3, colonnes M C D U, deux retenues 1 entourées, produit 738 en vert.'}
for oid,(a,b) in DATA.items():
 M['exercices'][str(oid)]={'1':{'fichier':f'ex{oid}_enonce.png','alt':f'{a} fois {b}, facteurs alignés dans M C D U ; quatre cases vides pour le produit, retenues non révélées.'},'2':{'fichier':f'ex{oid}_corrige.png','alt':f'{a} fois {b} posé, produit {a*b} dans les bons rangs en vert, retenues utilisées entourées en vert.'}}
M['exercices']['4713']['1']['alt']='Six paquets distincts, chacun contient 248 étiquettes ; nombre par paquet donné, total à chercher, opération non indiquée.'
M['exercices']['4714']['1']['alt']='Sept classes représentées par sept rectangles portant chacun 125 feuilles ; total et opération à chercher.'
M['exercices']['4708']['3']={'fichier':'ex4708_unites.png','alt':'Étape des unités de 247 fois 4 : 8 écrit dans U, retenue 2 entourée dans D ; autres rangs encore à compléter.'}
M['exercices']['4715']['3']={'fichier':'ex4715_echange.png','alt':'Trente-deux unités réellement dessinées deviennent trois dizaines de dix et deux unités, complétées en vert.'}
if __name__=='__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2),encoding='utf-8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
def fmtn(v):
    return f'{v:,}'.replace(',', '\\,')


def decomp_rangs(a, b):
    """Vérification par les rangs : centaines, dizaines et unités multipliées séparément."""
    s = str(a).rjust(3, '0')
    parts = [(int(s[0]) * 100, 'centaines'), (int(s[1]) * 10, 'dizaines'), (int(s[2]), 'unités')]
    L = [n(3, 1.3, f'{a} $\\times$ {b} par les rangs', B, 17)]
    for j, (p, nom) in enumerate(parts):
        y = -.9 * j
        L += [n(0, y, nom, B, 14), n(3.6, y, f'{fmtn(p)} $\\times$ {b} = {fmtn(p * b)}', G, 16)]
    L += [line(-.9, -2.35, 6.2, -2.35, B + '!40'),
          n(3, -2.9, ' + '.join(fmtn(p * b) for p, _ in parts) + f' = {fmtn(a * b)}', G, 16)]
    return pic(L)


def encadre_m(a, b):
    c = a // 100 * 100; lo = c * b; hi = (c + 100) * b; x = 7 * (a * b - lo) / (hi - lo)
    L = [n(3.5, 1.5, f'{a} est entre {c} et {c + 100}', B, 15),
         line(0, 0, 7, 0), line(0, -.15, 0, .15), line(7, -.15, 7, .15),
         n(0, -.6, f'{c} $\\times$ {b}', B, 12), n(0, -1.15, fmtn(lo), B, 14),
         n(7, -.6, f'{c + 100} $\\times$ {b}', B, 12), n(7, -1.15, fmtn(hi), B, 14),
         line(x, -.2, x, .2, G, 'line width=1.6pt'), n(x, .65, f'{a} $\\times$ {b} = {fmtn(a * b)}', G, 14)]
    return pic(L)


def reserve_bar(total, besoin, quoi):
    u = 6.0 / total
    L = [n(3, 1.25, f'Réserve : {total} {quoi}', B, 15),
         rect(0, 0, besoin * u, .8, B, True), n(besoin * u / 2, .4, f'{besoin} distribuées', B, 13),
         rect(besoin * u, 0, (total - besoin) * u, .8, G, True), n(besoin * u + (total - besoin) * u / 2, -.4, str(total - besoin), G, 14),
         n(3, -1.1, f'il reste {total - besoin} {quoi}', G, 16)]
    return pic(L)


FIGURES['cours_verif_rangs'] = decomp_rangs(246, 3)
FIGURES['cours_encadrement'] = encadre_m(246, 3)
FIGURES['cours_125_4'] = calculation(125, 4, 'complet')
FIGURES['cours_209_4'] = calculation(209, 4, 'complet')
FIGURES['fiche_325_4'] = calculation(325, 4, 'complet')
FIGURES['fiche_verif_rangs'] = decomp_rangs(246, 3)
FIGURES['ex4707_q3_corrige'] = decomp_rangs(123, 3)
FIGURES['ex4707_q4_corrige'] = calculation(213, 2, 'complet')
FIGURES['ex4708_q4_corrige'] = calculation(136, 5, 'complet')
FIGURES['ex4709_q1_corrige'] = encadre_m(386, 4)
FIGURES['ex4709_q4_corrige'] = calculation(457, 3, 'complet')
FIGURES['ex4710_q4_corrige'] = calculation(308, 7, 'complet')
FIGURES['ex4711_q4_corrige'] = calculation(625, 8, 'complet')
FIGURES['ex4712_q1_corrige'] = decomp_rangs(409, 5)
FIGURES['ex4712_q4_corrige'] = calculation(607, 4, 'complet')
FIGURES['ex4713_q4_corrige'] = calculation(375, 4, 'complet')
FIGURES['ex4714_q3_corrige'] = reserve_bar(900, 875, 'feuilles')
FIGURES['ex4714_q4_corrige'] = calculation(125, 8, 'complet')
FIGURES['ex4715_q4_corrige'] = calculation(46, 3, 'complet')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
