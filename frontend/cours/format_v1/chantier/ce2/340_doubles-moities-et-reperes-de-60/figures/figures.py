from pathlib import Path
import json,math
B='otNavy';G='otGreenDark'
def fmt(v):return f'{v:,}'.replace(',',' ')
def n(x,y,t,c=B,size=14):return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):return rf'\draw[{c},line width=.8pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c=B):return rf'\draw[{c},line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def dot(x,y,c=B):return rf'\draw[{c},fill={c}!12,line width=.8pt] ({x:.6f},{y:.6f}) circle (.090000);'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def collections(value,corr=False,half=False):
 cols=6 if value==18 else 4;rows=math.ceil(value/cols);w=(cols-1)*.35+.5;step=w+.65;mid=(step+w)/2-.25
 L=[n(mid,1.1,f'{2*value} objets à partager' if half else f'Deux collections de {value}',B,14)]
 for i in range(2):
  x=i*step;c=G if corr and i==1 else B;L += [rect(x-.25,-rows*.35+.05,w,rows*.35+.2,c)]
  for j in range(value):L += [dot(x+(j%cols)*.35,-(j//cols)*.35,c)]
 L += [n(mid,-rows*.35-.8,('Chaque part : '+str(value) if half else f'{value} + {value} = {2*value}') if corr else ('Deux parts égales à chercher' if half else 'Total : ?'),G if corr else B,14)]
 return pic(L)
def tree(total,a,b,corr=True,known_left=False):
 L=[n(3,5.7,'Partager en deux parts égales',B,14),n(3,4.8,fmt(total),B,18),line(2.8,4.35,1,3.55),line(3.2,4.35,5,3.55),n(1,3.,fmt(a),B,18),n(5,3.,fmt(b),B,18)]
 for x,v,known in [(1,a,known_left),(5,b,False)]:
  L += [line(x,2.5,x,1.8,G if corr else B,'->'),n(x+.85,2.15,'$\\div$ 2',G if corr else B,14),n(x,1.,fmt(v//2) if corr or known else '?',G if corr else B,18)]
 L += [line(1,.55,2.75,-.35,G if corr else B),line(5,.55,3.25,-.35,G if corr else B),n(3,-.9,fmt(total//2) if corr else '?',G if corr else B,18),n(3,-1.9,f'{fmt(a//2)} + {fmt(b//2)} = {fmt(total//2)}' if corr else 'Réunir les deux moitiés',G if corr else B,14)]
 return pic(L)
def quarters(corr=False):
 L=[n(4,2.,'Quatre parts de 25',B,14)]
 for j in range(4):
  L += [rect(j*2,0,2,.8),n(j*2+1,.4,'25',B,16),line((j+1)*2,-.1,(j+1)*2,-.4),n((j+1)*2,-.95,str((j+1)*25) if corr or j!=2 else '?',G if corr else B,16)]
 L += [n(4,-1.9,'Un groupe de plus : +25',B,12)]
 return pic(L)
def sixty_collection():
 L=[n(2.1,1.,'5 rangées de 12 objets',B,14)]
 for row in range(5):
  for col in range(12):L += [dot(col*.38,-row*.38)]
 L += [n(2.1,-2.5,'5 $\\times$ 12 = 60',G,16)]
 return pic(L)
def double_parts(value,part,corr=False):
 p=5*part/value;L=[n(2.5,1.3,f'Deux quantités de {fmt(value)}',B,14)]
 for row in range(2):
  y=-row*1.5;L += [rect(0,y-.4,p,.8),rect(p,y-.4,5-p,.8),n(p/2,y,fmt(part),B,16),n((p+5)/2,y,fmt(value-part),B,16)]
 L += [n(2.5,-3.0,'Total : '+(fmt(2*value) if corr else '?'),G if corr else B,16)]
 return pic(L)
def four_groups(corr=False):
 L=[n(2.025,1.2,'60 objets en quatre groupes égaux',B,13)]
 for i in range(4):
  x=(i%2)*2.7;y=-(i//2)*1.8;c=G if corr else B;L += [rect(x-.25,y-.95,1.85,1.2,c)]
  if corr:
   for j in range(15):L += [dot(x+(j%5)*.32,y-(j//5)*.32,G)]
  else:L += [n(x+.65,y-.35,'?',B,18)]
 L += [n(2.025,-4.0,'15 + 15 + 15 + 15 = 60' if corr else 'Taille de chaque groupe : ?',G if corr else B,14)]
 return pic(L)
def sixty_bars(corr=False):
 L=[n(3,1.3,'Un total de 60 à chaque ligne',B,14)]
 for count in range(1,7):
  y=-(count-1)*1.35;w=6/count;L += [n(-.9,y+.4,str(count)+' $\\times$',B,12)]
  for j in range(count):L += [rect(j*w,y,w,.8,G if corr else B),n((j+.5)*w,y+.4,str(60//count) if corr else '?',G if corr else B,14)]
 return pic(L)
def share(total,corr=False):
 L=[n(3,1.65,f'Total : {fmt(total)} feuilles',B,14)]
 for j,lab in enumerate(['Classe A','Classe B']):L += [rect(j*3,0,3,.9,G if corr else B),n(j*3+1.5,.45,fmt(total//2) if corr else '?',G if corr else B,18),n(j*3+1.5,-.75,lab,B,13)]
 L += [n(3,-1.65,'Les deux parts sont égales.',B,12)]
 return pic(L)
FIGURES={'cours_double':collections(12,True),'cours_moitie':tree(70,40,30),'cours_centaines':tree(600,400,200),'cours_vingt_cinq':quarters(True),'cours_soixante':sixty_collection(),'fiche_moitie':tree(70,40,30)}
for oid in range(4671,4680):
 if oid==4671:a,b=collections(18),collections(18,True)
 elif oid==4672:a,b=collections(18,half=True),collections(18,True,True)
 elif oid==4673:a,b=double_parts(250,200),double_parts(250,200,True)
 elif oid==4674:a,b=quarters(),quarters(True)
 elif oid==4675:a,b=four_groups(),four_groups(True)
 elif oid==4676:a,b=sixty_bars(),sixty_bars(True)
 elif oid==4677:a,b=double_parts(75,50),double_parts(75,50,True)
 elif oid==4678:a,b=share(800),share(800,True)
 else:a,b=tree(500,400,100,False,True),tree(500,400,100,True)
 FIGURES[f'ex{oid}_enonce']=a;FIGURES[f'ex{oid}_corrige']=b
FIGURES['ex4672_cent_cinquante']=tree(150,100,50)
FIGURES['ex4678_nouveau_partage']=share(1200,True)
M={'cours':{'341':{}},'fiches':{'279':{}},'exercices':{}}
alts={'cours_double':'Deux collections de douze cartes, la seconde verte ; 12 plus 12 donne 24.','cours_moitie':'70 partagé en 40 et 30 ; moitiés 20 et 15, réunies en 35. Réponses et actions en vert.','cours_centaines':'600 partagé en 400 et 200 ; moitiés 200 et 100, réunies en 300. Réponses et actions en vert.','cours_vingt_cinq':'Quatre parts de 25 ; cumuls 25, 50, 75, 100 en vert, parts de même longueur.','cours_soixante':'Cinq rangées de douze objets, soixante objets comptables ; 5 fois 12 égale 60 en vert.'}
for j,key in enumerate(['cours_double','cours_moitie','cours_centaines','cours_vingt_cinq','cours_soixante'],1):M['cours']['341'][str(j)]={'fichier':key+'.png','alt':alts[key]}
M['fiches']['279']['1']={'fichier':'fiche_moitie.png','alt':alts['cours_moitie']}
details={4671:('Deux collections de dix-huit cartes, total inconnu.','Deux collections de dix-huit cartes, seconde en vert ; 18 plus 18 donne 36.'),4672:('Trente-six jetons en deux collections égales ; taille des deux parts à chercher.','Trente-six jetons en deux collections égales de dix-huit ; seconde collection et réponse vertes.'),4673:('Deux barres de 250, chacune partagée en 200 et 50 avec longueurs proportionnelles ; total inconnu.','Deux quantités de 250, chacune en 200 et 50, total 500 en vert.'),4674:('Quatre parts égales de 25 ; cumuls 25, 50, inconnu et 100 ; le nombre 75 est à retrouver.','Quatre parts de 25 ; cumuls 25, 50, 75, 100 en vert.'),4675:('Soixante objets à répartir en quatre groupes égaux ; quatre cadres aux contenus inconnus.','Quatre cadres contenant chacun quinze objets, soixante objets au total ; objets et résultat verts.'),4676:('Six bandes de même longueur, total constant de 60, partagées en un à six groupes égaux ; tailles inconnues.','Six bandes représentant 60 : parts égales de 60, 30, 20, 15, 12 ou 10 selon un à six groupes ; réponses vertes.'),4677:('Deux collectes de 75, chacune en 50 et 25 avec longueurs proportionnelles ; total à chercher.','Deux collectes de 75, chacune en 50 et 25 ; total 150 en vert.'),4678:('Total 800 feuilles, deux parts égales pour les classes A et B ; nombres de feuilles inconnus.','Total 800 feuilles partagé en deux parts égales de 400 pour les classes A et B ; réponses vertes.'),4679:('500 décomposé en 400 et 100 ; moitié de 400 donnée 200, moitié de 100 et moitié totale à chercher.','500 décomposé en 400 et 100 ; moitiés 200 et 50, réunies en 250 ; étapes et réponses vertes.')}
for oid in range(4671,4680):M['exercices'][str(oid)]={str(j):{'fichier':f'ex{oid}_{suffix}.png','alt':details[oid][j-1]} for j,suffix in [(1,'enonce'),(2,'corrige')]}
M['exercices']['4672']['3']={'fichier':'ex4672_cent_cinquante.png','alt':'150 décomposé en 100 et 50 ; moitiés 50 et 25, réunies en 75 ; étapes et réponses vertes.'}
M['exercices']['4678']['3']={'fichier':'ex4678_nouveau_partage.png','alt':'Nouveau total de 1 200 feuilles partagé en deux parts égales de 600 ; réponses vertes.'}
if __name__=='__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2),encoding='utf8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
def parts25(k):
    w = 8 / k
    L = [n(4, 2., '%d parts de 25' % k, B, 14)]
    for j in range(k):
        L += [rect(j * w, 0, w, .8), n(j * w + w / 2, .4, '25', B, 14)]
        if (j + 1) % 4 == 0:
            L += [line((j + 1) * w, -.1, (j + 1) * w, -.4, G), n((j + 1) * w, -.95, str((j + 1) * 25), G, 16)]
    L += [n(4, -1.9, 'Quatre parts font 100 ; huit parts font 200', G, 12)]
    return pic(L)


def bars60(rows, title):
    L = [n(3, 1.3, title, B, 14)]
    for r, count in enumerate(rows):
        y = -r * 1.35
        w = 6 / count
        L += [n(-.9, y + .4, str(count) + ' $\\times$', G, 12)]
        for j in range(count):
            L += [rect(j * w, y, w, .8, G), n((j + .5) * w, y + .4, str(60 // count), G, 14)]
    return pic(L)


def bar3(parts, title, footer):
    tot = sum(parts)
    L = [n(3, 1.4, title, B, 14)]
    x = 0
    for j, p in enumerate(parts):
        w = 6 * p / tot
        c = G if j == len(parts) - 1 else B
        L += [rect(x, 0, w, .8, c), n(x + w / 2, .4, str(p), c, 15)]
        x += w
    L += [n(3, -.75, footer, G, 14)]
    return pic(L)


FIGURES['cours_double_decompose'] = double_parts(75, 50, True)
FIGURES['fiche_soixante'] = sixty_bars(True)
FIGURES['ex4671_q4_corrige'] = double_parts(45, 40, True)
FIGURES['ex4672_q4_corrige'] = tree(300, 200, 100)
FIGURES['ex4673_q4_corrige'] = double_parts(350, 300, True)
FIGURES['ex4674_q4_corrige'] = parts25(8)
FIGURES['ex4675_q4_corrige'] = bars60([3, 5], 'Des groupes de 20, puis de 12')
FIGURES['ex4676_q4_corrige'] = bars60([4, 2], 'Des groupes de 15, puis de 30')
FIGURES['ex4677_q4_corrige'] = bar3([75, 75, 50], 'Trois classes', '75 + 75 + 50 = 200 piles')
FIGURES['ex4678_q4_corrige'] = share(1000, True)
FIGURES['ex4679_q4_corrige'] = tree(900, 800, 100)


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
