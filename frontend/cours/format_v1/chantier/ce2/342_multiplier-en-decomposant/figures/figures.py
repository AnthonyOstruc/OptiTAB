from pathlib import Path
import json
B='otNavy';G='otGreenDark'
def n(x,y,t,c=B,size=14):return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):return rf'\draw[{c},line width=.8pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c=B,fill=False):return rf'\draw[{c},line width=.8pt{",fill="+c+"!5" if fill else ""}] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def dot(x,y,c=B):return rf'\draw[{c},fill={c}!12,line width=.8pt] ({x:.6f},{y:.6f}) circle (.090000);'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def concrete():
 L=[n(1.925,1.65,'12 colonnes de 3 jetons',B,14),n(1.575,.65,'10',B,14),n(3.675,.65,'2',G,14)]
 for col in range(12):
  for row in range(3):L += [dot(col*.35,-row*.35,G if col>=10 else B)]
 L += [line(3.325,.2,3.325,-.9),n(1.925,-1.7,'30 + 6 = 36',G,16)]
 return pic(L)
def split(a,b,corr=False,known_parts=False,hidden_unit=False,title=None):
 assert 11<=a<=99 and 1<=b<=9
 tens=a//10*10;unit=a-tens;w=8.;left=w*tens/a;right=w-left;h=2.4;c=G if corr else B
 L=[n(4,4.1,title or f'{a} $\\times$ {b}',B,16),rect(0,0,left,h,c,True),rect(left,0,right,h,c,True)]
 for j in range(1,b):L += [line(0,h*j/b,w,h*j/b,c+'!25','line width=.35pt')]
 L += [n(-.65,h/2,str(b),B,18)]
 for x,ww,label,hidden in [(0,left,str(tens),False),(left,right,str(unit),hidden_unit)]:
  mid=x+ww/2;L += [line(x,h+.25,x+ww,h+.25),line(x,h+.15,x,h+.35),line(x+ww,h+.15,x+ww,h+.35),n(mid,h+.85,'?' if hidden and not corr else label,G if hidden and corr else B,16)]
 for x,value in [(left/2,tens*b),(left+right/2,unit*b)]:
  L += [line(x,-.1,x,-.45,c),n(x,-.95,str(value) if corr or known_parts else '?',G if corr else B,20)]
 L += [n(4,-2.15,f'{tens*b} + {unit*b} = {a*b}' if corr else 'Total : ?',G if corr else B,18)]
 return pic(L)
FIGURES={'cours_jetons':concrete(),'cours_24_6':split(24,6,True),'cours_unites':split(21,4,True),'cours_choix':split(28,5,True),'fiche_24_6':split(24,6,True)}
DATA={4689:(34,7),4690:(23,5),4691:(36,7),4692:(53,6),4693:(89,4),4694:(27,5),4695:(38,7),4696:(47,8),4697:(32,4)}
for oid,(a,b) in DATA.items():
 title='7 boîtes de 38 crayons' if oid==4695 else '8 rangées de 47 places' if oid==4696 else None
 FIGURES[f'ex{oid}_enonce']=split(a,b,known_parts=oid==4691,hidden_unit=oid==4692,title=title)
 FIGURES[f'ex{oid}_corrige']=split(a,b,True,hidden_unit=oid==4692,title=title)
FIGURES['ex4691_soixante_quinze']=split(75,8,True)
M={'cours':{'343':{}},'fiches':{'281':{}},'exercices':{}}
alts={'cours_jetons':'Douze colonnes de trois jetons : dix colonnes bleues font trente, deux colonnes vertes font six, total 36 en vert.','cours_24_6':'24 colonnes de 6, séparées en 20 et 4 ; produits 120 et 24, somme 144, complétés en vert.','cours_unites':'21 colonnes de 4, séparées en 20 et 1 ; produits 80 et 4, somme 84 en vert.','cours_choix':'28 colonnes de 5, séparées en 20 et 8 ; produits 100 et 40, somme 140 en vert.'}
for j,key in enumerate(['cours_jetons','cours_24_6','cours_unites','cours_choix'],1):M['cours']['343'][str(j)]={'fichier':key+'.png','alt':alts[key]}
M['fiches']['281']['1']={'fichier':'fiche_24_6.png','alt':alts['cours_24_6']}
for oid,(a,b) in DATA.items():
 t=a//10*10;u=a-t
 first=f'{a} colonnes de {b}, coupure en {t} et {u} colonnes ; produits et total à chercher.'
 if oid==4691:first='36 colonnes de 7, coupure en 30 et 6 ; produits intermédiaires 210 et 42 donnés, total à chercher.'
 if oid==4692:first='53 colonnes de 6, coupure en 50 et une quantité inconnue ; produits et total à chercher.'
 second=f'{a} colonnes de {b}, coupure en {t} et {u} ; produits {t*b} et {u*b}, somme {a*b}, réponses en vert.'
 M['exercices'][str(oid)]={'1':{'fichier':f'ex{oid}_enonce.png','alt':first},'2':{'fichier':f'ex{oid}_corrige.png','alt':second}}
M['exercices']['4691']['3']={'fichier':'ex4691_soixante_quinze.png','alt':'75 colonnes de 8, séparées en 70 et 5 ; produits 560 et 40, somme 600 en vert, six centaines.'}
if __name__=='__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2),encoding='utf8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
def split_parts(p1, p2, b, title=None):
    """Rectangle de (p1 + p2) colonnes de b, coupé en p1 et p2 (décomposition quelconque), corrigé vert."""
    a = p1 + p2; w = 8.; left = w * p1 / a; right = w - left; h = 2.4; c = G
    L = [n(4, 4.1, title or f'{a} $\\times$ {b}', B, 16), rect(0, 0, left, h, c, True), rect(left, 0, right, h, c, True)]
    for j in range(1, b):
        L += [line(0, h * j / b, w, h * j / b, c + '!25', 'line width=.35pt')]
    L += [n(-.65, h / 2, str(b), B, 18)]
    for x, ww, label in [(0, left, str(p1)), (left, right, str(p2))]:
        L += [line(x, h + .25, x + ww, h + .25), line(x, h + .15, x, h + .35), line(x + ww, h + .15, x + ww, h + .35), n(x + ww / 2, h + .85, label, B, 16)]
    for x, value in [(left / 2, p1 * b), (left + right / 2, p2 * b)]:
        L += [line(x, -.1, x, -.45, c), n(x, -.95, str(value), G, 20)]
    L += [n(4, -2.15, f'{p1 * b} + {p2 * b} = {a * b}', G, 18)]
    return pic(L)


def oubli(a, b):
    """Calcul incomplet : la partie des unités doit être prise b fois, pas une seule fois."""
    tens = a // 10 * 10; unit = a - tens; w = 8.; left = w * tens / a; right = w - left; h = 2.4
    L = [n(4, 4.1, f'{a} $\\times$ {b} : les deux parties sont multipliées', B, 15),
         rect(0, 0, left, h, G, True), rect(left, 0, right, h, G, True)]
    for j in range(1, b):
        L += [line(0, h * j / b, w, h * j / b, G + '!25', 'line width=.35pt')]
    L += [n(-.65, h / 2, str(b), B, 18)]
    for x, ww, label in [(0, left, str(tens)), (left, right, str(unit))]:
        L += [line(x, h + .25, x + ww, h + .25), line(x, h + .15, x, h + .35), line(x + ww, h + .15, x + ww, h + .35), n(x + ww / 2, h + .85, label, B, 16)]
    L += [line(left / 2, -.1, left / 2, -.45, G), n(left / 2, -.95, f'{tens} $\\times$ {b} = {tens * b}', G, 15),
          line(left + right / 2, -.1, left + right / 2, -.45, G), n(left + right / 2 - .6, -1.75, f'{unit} $\\times$ {b} = {unit * b}', G, 15),
          n(4, -2.65, f'les {b} rangées de la petite partie comptent {unit * b}, pas {unit}', B, 12)]
    return pic(L)


def encadre(a, b):
    """Le produit a × b placé entre les produits des deux dizaines entières qui entourent a."""
    tens = a // 10 * 10; lo = tens * b; hi = (tens + 10) * b; x = 7 * (a * b - lo) / (hi - lo)
    L = [n(3.5, 1.5, f'{a} est entre {tens} et {tens + 10}', B, 14),
         line(0, 0, 7, 0), line(0, -.15, 0, .15), line(7, -.15, 7, .15),
         n(0, -.6, f'{tens} $\\times$ {b}', B, 12), n(0, -1.15, str(lo), B, 14),
         n(7, -.6, f'{tens + 10} $\\times$ {b}', B, 12), n(7, -1.15, str(hi), B, 14),
         line(x, -.2, x, .2, G, 'line width=1.6pt'), n(x, .65, f'{a} $\\times$ {b} = {a * b}', G, 14)]
    return pic(L)


def manque(total, have, quoi):
    u = 6.0 / total
    L = [n(3, 1.25, f'Besoin : {total} {quoi}', B, 14),
         rect(0, 0, have * u, .7, B), n(have * u / 2, .35, f'{have} disponibles', B, 12),
         rect(have * u, 0, (total - have) * u, .7, G), n(have * u + (total - have) * u / 2, -.35, str(total - have), G, 13),
         n(3, -1.05, f'il manque {total - have} {quoi}', G, 14)]
    return pic(L)


FIGURES['cours_6_24'] = split(24, 6, True, title='6 $\\times$ 24 : six fois 20, plus six fois 4')
FIGURES['cours_encadrement'] = encadre(24, 6)
FIGURES['cours_probleme_billes'] = split(26, 5, True, title='5 sachets de 26 billes')
FIGURES['fiche_21_4'] = oubli(21, 4)
FIGURES['fiche_encadrement'] = encadre(24, 6)
FIGURES['ex4689_q4_corrige'] = split(34, 8, True)
FIGURES['ex4690_q4_corrige'] = split(56, 7, True)
FIGURES['ex4691_q4_corrige'] = split(64, 9, True)
FIGURES['ex4692_q3_corrige'] = split(53, 6, True, title='6 $\\times$ 53')
FIGURES['ex4692_q4_corrige'] = split(78, 4, True)
FIGURES['ex4693_q2_corrige'] = split(97, 3, True)
FIGURES['ex4693_q3_corrige'] = split_parts(40, 49, 4)
FIGURES['ex4693_q4_corrige'] = split(79, 6, True)
FIGURES['ex4694_q4_corrige'] = split(46, 7, True)
FIGURES['ex4695_q3_corrige'] = split(38, 8, True, title='8 boîtes de 38 crayons')
FIGURES['ex4695_q4_corrige'] = split(38, 9, True, title='9 boîtes de 38 crayons')
FIGURES['ex4696_q3_corrige'] = manque(400, 376, 'places')
FIGURES['ex4696_q4_corrige'] = split(47, 9, True, title='9 rangées de 47 places')
FIGURES['ex4697_q1_corrige'] = oubli(32, 4)
FIGURES['ex4697_q3_corrige'] = split_parts(20, 12, 4)
FIGURES['ex4697_q4_corrige'] = split(43, 3, True)


# ------------------------------------------------------------------ reprise des schémas (17/11)
FIGURES['cours_18_7'] = split(18, 7, True)


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
