from pathlib import Path
import json
B='otNavy';G='otGreenDark'
def fmt(v):return f'{v:,}'.replace(',',' ')
def n(x,y,t,c=B,size=14):return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):return rf'\draw[{c},line width=.8pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c=B):return rf'\draw[{c},line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def borrow(a,b):
 assert 0<=b<=a
 w=len(str(a));av=list(map(int,str(a)));remove=list(map(int,str(b).rjust(w,'0')))
 for j in range(w-1,-1,-1):
  if av[j]<remove[j]:
   k=j-1
   while av[k]==0:k-=1
   av[k]-=1
   for p in range(k+1,j):av[p]+=9
   av[j]+=10
 return av
def sub(a,b,corr=False,blank_second=False):
 w=len(str(a));mid=(w-1)/2;orig=list(map(int,str(a)));av=borrow(a,b) if corr else orig
 L=[n(mid,3.05,f'{fmt(a)} - {fmt(b)}',B,14)]
 for j,lab in enumerate(['DM','M','C','D','U'][-w:]):L += [n(j,1.85,lab,B,12)]
 L += [n(mid,.9,'Groupes disponibles après échanges' if corr and av!=orig else 'Sans échange' if corr else 'À préparer puis à calculer',B,10)]
 for j,v in enumerate(av):L += [n(j,0,str(v),G if corr and v!=orig[j] else B,18)]
 L += [n(-.75,-1,'$-$',B,18)]
 for j,v in enumerate(str(b).rjust(w)):
  if blank_second and not corr:L += [n(j,-1,'?',B,18)]
  elif v!=' ':L += [n(j,-1,v,B,18)]
 L += [line(-.4,-1.55,w-.6,-1.55)]
 if corr:
  for j,v in enumerate(str(a-b).rjust(w)):
   if v!=' ':L += [n(j,-2.25,v,G,18)]
 else:
  for j in range(w):L += [n(j,-2.25,'?',B,18)]
 for j in range(w-1):L += [line(j+.5,2.15,j+.5,1.45,B+'!20','line width=.35pt'),line(j+.5,.45,j+.5,-2.65,B+'!20','line width=.35pt')]  # le titre de la ligne .9 ne croise aucun trait
 L += [n(mid,-3.2,'M : milliers ; C : centaines',B,10),n(mid,-3.8,'D : dizaines ; U : unités',B,10)]
 return pic(L)
def addition(nums,corr=False):
 w=max(len(str(sum(nums))),max(len(str(v)) for v in nums));mid=(w-1)/2
 L=[n(mid,2.8,'Contrôler par une addition',B,12)]
 for j,lab in enumerate(['DM','M','C','D','U'][-w:]):L += [n(j,1.8,lab,B,12)]
 for i,v in enumerate(nums):
  if i:L += [n(-.75,-i*.9,'+',B,18)]
  for j,q in enumerate(str(v).rjust(w)):
   if q!=' ':L += [n(j,-i*.9,q,B,18)]
 bottom=-(len(nums)-1)*.9-.5;L += [line(-.4,bottom,w-.6,bottom)]
 if corr:
  carry=0;incoming=[0]*w
  for j in range(w-1,-1,-1):incoming[j]=carry;carry=(sum(int(str(v).rjust(w,'0')[j]) for v in nums)+carry)//10
  for j,v in enumerate(incoming):
   if v:L += [n(j,.85,str(v),G,12)]
  for j,q in enumerate(str(sum(nums)).rjust(w)):L += [n(j,bottom-.65,q,G,18)]
 else:
  for j in range(w):L += [n(j,bottom-.65,'?',B,18)]
 for j in range(w-1):L += [line(j+.5,2.05,j+.5,bottom-1,B+'!20','line width=.35pt')]
 L += [n(mid,bottom-1.55,'M : milliers ; C : centaines',B,10),n(mid,bottom-2.15,'D : dizaines ; U : unités',B,10)]
 return pic(L)
def exchange():
 L=[n(2.2,3.1,'Ouvrir une dizaine',B,12),rect(0,.8,.25,1.5)]
 for k in range(1,10):L += [line(0,.8+k*.15,.25,.8+k*.15,B,'line width=.35pt')]
 L += [n(.12,.1,'1 D',B,14),line(.8,1.55,1.8,1.55,B,'->')]
 for k in range(10):L += [rect(2.3+(k%5)*.38,1.1+(k//5)*.5,.25,.25,G)]
 L += [n(3.2,.1,'10 U',G,14),n(2,-.8,'46 = 4 D + 6 U',B,14),n(2,-1.6,'46 = 3 D + 16 U',G,14)]
 return pic(L)
def cascade(a=5003,corr=True):
 rows={5003:[[5,0,0,3],[4,10,0,3],[4,9,10,3],[4,9,9,13]],6004:[[6,0,0,4],[5,10,0,4],[5,9,10,4],[5,9,9,14]]}[a]
 L=[n(2.1,1.7,f'Toujours {fmt(a)} objets',B,12)]
 for row,vals in enumerate(rows):
  y=-row*2.1;L += [n(2.1,y+.75,['Au départ','Un millier ouvert','Une centaine ouverte','Une dizaine ouverte'][row],B,11)]
  for j,v in enumerate(vals):
   x=j*1.4;c=G if row and corr else B
   L += [rect(x-.43,y-.3,.86,.6,c),n(x,y,str(v) if row==0 or corr else '?',c,16),n(x,y-.7,'MCDU'[j],B,11)]
 L += [n(2.1,-8.0,'M : milliers ; C : centaines',B,10),n(2.1,-8.6,'D : dizaines ; U : unités',B,10)]
 return pic(L)

def reste(a,b,corr=False,titre='Quantité de départ',unite='',milliers=False):
 p=8*b/a;end=8;label=(fmt(a-b)+(' '+unite if unite else '')) if corr else '?'
 L=[n(4,2.5,f'{titre} : {fmt(a)}'+(' '+unite if unite else ''),B,12),rect(0,0,p,.9),rect(p,0,end-p,.9,G if corr else B),n(p/2,.45,fmt(b)+(' '+unite if unite else ''),B,14),n((p+end)/2,.45,label,G if corr else B,14),n(p/2,-.65,'Partie retirée' if not unite else 'Déjà parcouru',B,11),n((p+end)/2,-.65,'Partie restante',B,11)]
 if milliers:
  for j in range(8):L += [rect(j,1.3,1,.6),n(j+.5,1.6,'1 M',B,10)]
  L += [n(4,-1.5,'Chaque case du haut représente 1 000.',B,11)]
 else:L += [n(4,-1.5,'Les deux parties forment le total.',B,11)]
 return pic(L)
def distance():
 p=6*1675/2450
 return pic([n(3,2.1,'Trajet entier : 2 450 m',B,12),rect(0,0,p,.8),rect(p,0,6-p,.8),n(p/2,.4,'1 675 m',B,14),n((p+6)/2,.4,'?',B,16),n(3,-.8,'Parcouru + restant = trajet entier',B,11)])
FIGURES={'cours_sans_echange':sub(2764,1321,True),'cours_echange':exchange(),'cours_cascade':cascade(),'cours_difference':sub(5003,2768,True),'cours_verification':addition([2235,2768],True),'fiche_difference':sub(5003,2768,True)}
DATA={4644:(5867,2345),4645:(4325,1786),4646:(6004,2758),4647:(8000,3486),4648:(7041,876),4649:(7305,2487),4650:(3204,1875),4651:(2450,1675),4652:(4002,1678)}
for oid,(a,b) in DATA.items():
 FIGURES[f'ex{oid}_enonce']=reste(2450,1675,titre='Trajet entier',unite='m') if oid==4651 else reste(3204,1875,titre='Stock avant la vente') if oid==4650 else reste(8000,3486,milliers=True) if oid==4647 else cascade(6004,False) if oid==4646 else addition([3324,1678]) if oid==4652 else sub(a,b,blank_second=oid==4648)
 FIGURES[f'ex{oid}_corrige']=sub(a,b,True)
FIGURES['ex4650_livraison']=addition([1329,171],True)
FIGURES['ex4652_controle']=addition([3324,1678],True)
FIGURES['ex4646_echanges']=cascade(6004,True)
FIGURES['ex4647_barre']=reste(8000,3486,True,milliers=True)
FIGURES['ex4650_stock']=reste(3204,1875,True,titre='Stock avant la vente')
FIGURES['ex4651_trajet']=reste(2450,1675,True,titre='Trajet entier',unite='m')
M={'cours':{'338':{}},'fiches':{'276':{}},'exercices':{}}
alts={'cours_sans_echange':'Soustraction sans échange de 1 321 à 2 764 : différence 1 443 en vert.','cours_echange':'Une dizaine remplacée par dix unités ; 46 unités peuvent être rangées en 3 dizaines et 16 unités.','cours_cascade':'Quatre étapes conservent 5 003 : 5 M 0 C 0 D 3 U ; 4 M 10 C 0 D 3 U ; 4 M 9 C 10 D 3 U ; 4 M 9 C 9 D 13 U.','cours_difference':'5 003 devient 4 milliers, 9 centaines, 9 dizaines, 13 unités ; retrait de 2 768 et différence 2 235.','cours_verification':'Contrôle : 2 235 plus 2 768 donnent 5 003, avec retenues et somme en vert.','fiche_difference':'Après échanges, 5 003 moins 2 768 donne 2 235 ; groupes disponibles et résultat en vert.'}
for j,name in enumerate(['cours_sans_echange','cours_echange','cours_cascade','cours_difference','cours_verification'],1):M['cours']['338'][str(j)]={'fichier':name+'.png','alt':alts[name]}
M['fiches']['276']['1']={'fichier':'fiche_difference.png','alt':alts['fiche_difference']}
for oid,(a,b) in DATA.items():
 M['exercices'][str(oid)]={str(j):{'fichier':f'ex{oid}_{suf}.png','alt':('Support sans réponse, deuxième terme à placer.' if oid==4648 and j==1 else 'Données et résultat à chercher.' if j==1 else 'Groupes disponibles après échanges et différence en vert.')+f' Retirer {b} à {a}.'} for j,suf in [(1,'enonce'),(2,'corrige')]}
M['exercices']['4651']['1']['alt']='Trajet entier 2 450 m ; partie parcourue 1 675 m, partie restante inconnue ; barres proportionnelles.'
M['exercices']['4646']['1']['alt']='Échanger sans changer 6 004 objets : quatre rangs M C D U ; groupes après chaque ouverture à compléter.'
M['exercices']['4646']['3']={'fichier':'ex4646_echanges.png','alt':'Toujours 6 004 : 6 M 0 C 0 D 4 U, puis 5 M 10 C 0 D 4 U, puis 5 M 9 C 10 D 4 U, puis 5 M 9 C 9 D 14 U ; échanges en vert.'}
M['exercices']['4647']['1']['alt']='8 000 en huit milliers, partie retirée 3 486 et partie restante inconnue ; longueurs proportionnelles.'
M['exercices']['4647']['3']={'fichier':'ex4647_barre.png','alt':'8 000 en huit milliers ; partie retirée 3 486, reste 4 514 en vert ; longueurs proportionnelles.'}
M['exercices']['4650']['1']['alt']='Stock initial 3 204 enveloppes partagé en 1 875 vendues et un reste inconnu ; barres proportionnelles.'
M['exercices']['4650']['4']={'fichier':'ex4650_stock.png','alt':'Stock initial 3 204 enveloppes : 1 875 vendues et 1 329 restantes en vert ; barres proportionnelles.'}
M['exercices']['4651']['3']={'fichier':'ex4651_trajet.png','alt':'Trajet de 2 450 m : 1 675 m parcourus et 775 m restants en vert ; longueurs proportionnelles.'}
M['exercices']['4650']['3']={'fichier':'ex4650_livraison.png','alt':'Après la vente, 1 329 enveloppes plus une livraison de 171 enveloppes font 1 500.'}
M['exercices']['4652']={'1':{'fichier':'ex4652_enonce.png','alt':'Addition de contrôle à calculer : 3 324 plus 1 678, résultat non donné.'},'2':{'fichier':'ex4652_controle.png','alt':'Contrôle de la proposition de Lina : 3 324 plus 1 678 font 5 002, ce qui ne retrouve pas 4 002.'},'3':{'fichier':'ex4652_corrige.png','alt':'Correction : 4 002 devient 3 M, 9 C, 9 D et 12 U ; retrait de 1 678, différence 2 324 en vert.'}}
if __name__=='__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2),encoding='utf8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
def sauts(stops, title, total_label):
    a, b = stops[0], stops[-1]
    W = 2.3 * (len(stops) - 1)
    X = [2.3 * i for i in range(len(stops))]
    L = [n(W / 2, 2.3, title, B, 12), line(-.2, 0, W + .3, 0, B, '->')]
    for x, s in zip(X, stops):
        L += [line(x, -.12, x, .12), n(x, -.55, fmt(s), B, 12)]
    for i in range(len(stops) - 1):
        x1, x2 = X[i], X[i + 1]
        L += [rf'\draw[{G},line width=.8pt,-{{Stealth[length=1.8mm]}}] ({x1 + .05:.3f},.18) to[bend left=40] ({x2 - .05:.3f},.18);',
              n((x1 + x2) / 2, 1.05, '+' + fmt(stops[i + 1] - stops[i]), G, 12)]
    L += [n(W / 2, -1.35, total_label, G, 13), n(W / 2, -2.0, 'Les bonds ne sont pas dessinés à l’échelle.', B, 10)]
    return pic(L)


FIGURES['cours_sauts'] = sauts([1675, 1700, 2000, 2450], 'Avancer de 1 675 à 2 450', '25 + 300 + 450 = 775 : 2 450 − 1 675 = 775')
FIGURES['fiche_sauts'] = sauts([3486, 3500, 4000, 8000], 'De 3 486 à 8 000 par bonds', '14 + 500 + 4 000 = 4 514')
FIGURES['ex4644_q4_corrige'] = sub(9876, 4532, True)
FIGURES['ex4645_q4_corrige'] = sub(6152, 2847, True)
FIGURES['ex4646_q4_corrige'] = sub(7005, 3869, True)
FIGURES['ex4647_q4_corrige'] = sub(6000, 2715, True)
FIGURES['ex4648_q4_corrige'] = sub(5032, 947, True)
FIGURES['ex4649_q4_corrige'] = sub(6204, 3579, True)
FIGURES['ex4650_q4_corrige'] = sub(1500, 638, True)
FIGURES['ex4651_q4_corrige'] = sub(3000, 1245, True)
FIGURES['ex4652_q4_corrige'] = sub(7003, 2456, True)


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
