"""Tableaux de recherche et arbres de choix, CE2."""
from pathlib import Path
import json,math,itertools
B='otNavy';G='otGreenDark'
def n(x,y,t,c=B,size=16):return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):return rf'\draw[{c},line width=.8pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c=B):return rf'\draw[{c},fill={c}!3,line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def symbol(x,y,code,c):
 if code=='C':return [rf'\draw[{c},line width=.8pt] ({x:.6f},{y:.6f}) circle (.17);']
 if code=='T':p=[(x,y+.20),(x-.21,y-.16),(x+.21,y-.16)]
 elif code=='D':p=[(x,y+.23),(x-.20,y),(x,y-.23),(x+.20,y)]
 elif code=='E':p=[(x+(.23 if j%2==0 else .1)*math.cos(math.pi/2+j*math.pi/5),y+(.23 if j%2==0 else .1)*math.sin(math.pi/2+j*math.pi/5)) for j in range(10)]
 else:
  return [rf'\draw[{c},line width=.8pt] ({x+.12:.6f},{y+.22:.6f}) .. controls ({x-.32:.6f},{y+.28:.6f}) and ({x-.32:.6f},{y-.28:.6f}) .. ({x+.12:.6f},{y-.22:.6f}) .. controls ({x-.06:.6f},{y-.10:.6f}) and ({x-.06:.6f},{y+.10:.6f}) .. cycle;']
 return [rf'\draw[{c},line width=.8pt] '+'--'.join(f'({a:.6f},{b:.6f})' for a,b in p)+'--cycle;']
def grid(rows,cols,corr,title,join='-',flags=False,footer=True):
 cw=1.55 if len(cols)<=4 else 1.30;rh=1.65 if flags else 1.15;lead=1.45;W=lead+len(cols)*cw
 L=[n(W/2,1.75,title,B,17)]
 # En-têtes et cases restent séparés, avec une marge autour des textes.
 L += [rect(0,-1,W,1)]
 for j,col in enumerate(cols):
  x=lead+j*cw
  L += [line(x,0,x,-1),n(x+cw/2,-.5,col,B,17)]
 for i,row in enumerate(rows):
  top=-1-i*rh;y=top-rh/2
  L += [rect(0,top-rh,W,rh),line(lead,top,lead,top-rh),n(lead/2,y,row,B,17)]
  for j,col in enumerate(cols):
   x=lead+j*cw
   if j:L += [line(x,top,x,top-rh)]
   if flags and corr:
    cx=x+cw/2;cy=top-.48
    L += [rect(cx-.45,cy-.30,.90,.60,G)]+symbol(cx,cy,col,G)+[n(cx,top-1.22,row+join+col,G,14)]
   else:L += [n(x+cw/2,y,row+join+col if corr else '?',G if corr else B,16)]
 bottom=-1-len(rows)*rh
 if corr and footer:L += [n(W/2,bottom-.95,f'{len(rows)} × {len(cols)} = {len(rows)*len(cols)}',G,19)]
 return L

def tree(A,Bs,C,corr,title,heads):
 # Les feuilles suivent le produit cartésien, une seule fois chacune.
 paths=list(itertools.product(A,Bs,C));step=.9;ys=[-j*step for j in range(len(paths))]
 L=[n(3.7,2.8,title,B,17)]
 for x,h in zip([1.8,3.8,5.8,7.6],heads+('Code',)):L += [n(x,1.5,h,B,13)]
 root=sum(ys)/len(ys);L += [n(0,root,'Départ',B,12)]
 for ia,a in enumerate(A):
  first=ia*len(Bs)*len(C);last=first+len(Bs)*len(C)
  ya=sum(ys[first:last])/(last-first)
  L += [line(.8,root,1.4,ya),n(1.8,ya,a,B,18)]
  for ib,b in enumerate(Bs):
   firstb=first+ib*len(C);lastb=firstb+len(C);yb=sum(ys[firstb:lastb])/len(C)
   L += [line(2.2,ya,3.4,yb),n(3.8,yb,b,B,18)]
   for ic,c in enumerate(C):
    y=ys[firstb+ic];code=a+'-'+b+'-'+c
    L += [line(4.2,yb,5.4,y),n(5.8,y,c if corr else '?',G if corr else B,18)]
    L += [line(6.15,y,6.55,y,G if corr else B,'-{Stealth[length=1.5mm]}'),n(7.6,y,code if corr else '?',G if corr else B,15)]
 if corr:
  y=ys[-1]-1.2
  L += [n(3.8,y,f'{len(Bs)} × {len(C)} = {len(Bs)*len(C)} par premier choix',G,16),n(3.8,y-1,f'{len(A)} × {len(Bs)*len(C)} = {len(paths)} choix complets',G,17)]
 return L

def invention(corr):
 if not corr:
  L=[n(3.6,1.8,'Objectif : 12 couples différents',B,17)]
  for y,label in [(0,'Première catégorie'),(-2.7,'Deuxième catégorie')]:L += [rect(0,y-1.3,7.2,1.6),n(3.6,y-.15,label,B,16),n(3.6,y-.85,'Options à choisir : ?',B,17)]
  L += [n(3.6,-5.2,'Une option de chaque catégorie',B,16)]
  return pic(L)
 L=grid(['R','B','V'],['C','T','L','E'],True,'Couleurs et formes')
 L += [r'\begin{scope}[yshift=-8.5cm]']+grid(['1','2','3','4','5','6'],['A','B'],True,'Foulards et chapeaux',join='-')+[r'\end{scope}']
 return pic(L)

FIGURES={
 'cours_tableau_enonce':pic(grid(['R','L'],['F','O','T'],False,'Pains et garnitures')),
 'cours_tableau_corrige':pic(grid(['R','L'],['F','O','T'],True,'Pains et garnitures')),
 'cours_arbre_enonce':pic(tree(['C','F'],['R','B'],['G','N'],False,'Des costumes complets',('Chapeau','Haut','Pantalon'))),
 'cours_arbre_corrige':pic(tree(['C','F'],['R','B'],['G','N'],True,'Des costumes complets',('Chapeau','Haut','Pantalon'))),
 'fiche_tableau':pic(grid(['R','L'],['F','O','T'],True,'Un pain et une garniture')),
}
BUILD={
 4770:lambda c:pic(grid(['A','B','C'],['1','2'],c,'Une lettre et un nombre',join='')),
 4771:lambda c:pic(grid(['V','F','C','N'],['P','B'],c,'Yaourts et fruits de départ')),
 4772:lambda c:pic(grid(['R','B','V'],['N','G','C','M'],c,'Tee-shirts et shorts')),
 4773:lambda c:pic(grid(['R','B'],['C','T','L','D','E'],c,'Couleurs et symboles',flags=True)),
 4774:lambda c:pic(tree(['S','T'],['P','R','O'],['F','Y'],c,'Menus complets',('Entrée','Plat','Dessert'))),
 4775:lambda c:pic(tree(['R','B'],['C','V'],['G','N'],c,'Costumes du robot',('Chapeau','Haut','Pantalon'))),
 4776:lambda c:pic(grid(['R','L','C'],['F','O','T','J'],c,'Pains et garnitures')),
 4777:lambda c:pic(grid(['A','B','C'],['1','2','3'],c,'Résultats des deux roues',join='')),
 4778:invention,
}
for i,fn in BUILD.items():
 for suffix,corr in [('enonce',False),('corrige',True)]:FIGURES[f'ex{i}_{suffix}']=fn(corr)
M={'cours':{'352':{}},'fiches':{'290':{}},'exercices':{}}
alts=['Tableau à compléter pour les deux pains et les trois garnitures.','Les six couples pain-garniture écrits une fois chacun en vert.','Arbre des chapeaux et hauts à compléter par les pantalons et les codes.','Les huit chemins chapeau-haut-pantalon complétés et codés en vert.']
for j,name in enumerate(list(FIGURES)[:4],1):M['cours']['352'][str(j)]={'fichier':name+'.png','alt':alts[j-1]}
M['fiches']['290']['1']={'fichier':'fiche_tableau.png','alt':'Deux pains et trois garnitures, six couples répartis dans six cases.'}
desc={4770:'Tableau des trois lettres et des deux nombres.',4771:'Tableau des quatre yaourts et des deux fruits de départ.',4772:'Tableau des trois tee-shirts et des quatre shorts pour repérer chaque tenue.',4773:'Grille des deux couleurs et des cinq symboles de drapeaux.',4774:'Arbre des deux entrées, trois plats et deux desserts.',4775:'Arbre des chapeaux, hauts et pantalons du robot.',4776:'Tableau des trois pains et des quatre garnitures.',4777:'Tableau des trois lettres et des trois nombres des deux roues.',4778:'Deux catégories à choisir pour former douze couples différents.'}
for i in BUILD:M['exercices'][str(i)]={str(j):{'fichier':f'ex{i}_{suffix}.png','alt':desc[i]+(' Recherche à compléter, sans total écrit.' if j==1 and i!=4778 else ' Exemples complétés en vert.' if j==2 else ' Douze est l’objectif donné.')} for j,suffix in [(1,'enonce'),(2,'corrige')]}
if __name__ == '__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
FIGURES['cours_trois_pains'] = pic(grid(['R', 'L', 'C'], ['F', 'O', 'T'], True, 'Avec un troisième pain'))
FIGURES['cours_glaces'] = pic(grid(['V', 'C', 'F', 'P'], ['O', 'G'], True, 'Parfums et contenants'))
FIGURES['cours_codes'] = pic(tree(['A', 'B'], ['1', '2'], ['X', 'Y'], True, 'Des codes à trois signes', ('Lettre', 'Chiffre', 'Symbole')))
FIGURES['fiche_arbre'] = pic(tree(['C', 'F'], ['R', 'B'], ['G', 'N'], True, 'Des costumes complets', ('Chapeau', 'Haut', 'Pantalon')))
FIGURES['fiche_trois_pains'] = pic(grid(['R', 'L', 'C'], ['F', 'O', 'T'], True, 'Avec un troisième pain'))
FIGURES['ex4770_q4_corrige'] = pic(grid(['A', 'B', 'C', 'D'], ['1', '2'], True, 'Avec la lettre D', join=''))
FIGURES['ex4771_q4_corrige'] = pic(grid(['V', 'F', 'C', 'N', 'A'], ['P', 'B', 'K'], True, 'Cinq yaourts et trois fruits'))
FIGURES['ex4772_q4_corrige'] = pic(grid(['R', 'B', 'V', 'J'], ['N', 'G', 'C', 'M'], True, 'Avec le tee-shirt jaune'))
FIGURES['ex4773_q4_corrige'] = pic(grid(['R', 'B', 'V'], ['C', 'T', 'L', 'D', 'E'], True, 'Trois couleurs de fond', flags=True))
FIGURES['ex4774_q4_corrige'] = pic(tree(['S'], ['P', 'R', 'O'], ['F', 'Y'], True, 'Menus avec la soupe', ('Entrée', 'Plat', 'Dessert')))
FIGURES['ex4775_q4_corrige'] = pic(tree(['R', 'B', 'J'], ['C'], ['G', 'N'], True, 'Un seul haut', ('Chapeau', 'Haut', 'Pantalon')))
FIGURES['ex4776_q4_corrige'] = pic(grid(['R', 'L', 'C', 'E'], ['F', 'O', 'T', 'J'], True, 'Avec le pain aux céréales'))
FIGURES['ex4777_q4_corrige'] = pic(grid(['A', 'B', 'C'], ['1', '2', '3', '4'], True, 'Avec le nombre 4', join=''))
FIGURES['ex4778_q4_corrige'] = pic(grid(['R', 'B', 'V', 'J'], ['C', 'T', 'E'], True, 'Quatre couleurs et trois formes'))


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
