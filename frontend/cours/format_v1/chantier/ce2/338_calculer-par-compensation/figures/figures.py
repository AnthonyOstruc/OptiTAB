from pathlib import Path
import json
B='otNavy';G='otGreenDark'
def fmt(v):return f'{v:,}'.replace(',',' ')
def sign(v):return ('+' if v>=0 else '$-$')+str(abs(v))
def n(x,y,t,c=B,size=14):return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):return rf'\draw[{c},line width=.8pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c=B):return rf'\draw[{c},line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def route(a,d,c,corr=False,hide_ops=False,titre=None):
 vals=[a,a+d,a+d+c];L=[n(2,7.6,titre or f'Calculer {fmt(a)} {sign(d+c)}',B,14)]
 for j,y in enumerate([5.8,3.2,.6]):
  col=G if j and corr else B
  L += [n(2,y+.8,['Départ','Après le détour','Résultat cherché'][j],B,12),rect(.5,y-.35,3,.7,col),n(2,y,fmt(vals[j]) if j==0 or corr else '?',col,18)]
  if j<2:
   op=[d,c][j];text='?' if hide_ops and not corr else sign(op)
   L += [line(2,y-.55,2,y-1.25,G if corr else B,'->'),n(3.15,y-.9,text,G if corr else B,16)]
 return pic(L)
def axis(a,d,c):
 vals=[a,a+d,a+d+c];lo=min(vals);hi=max(vals);xs=[9*(v-lo)/(hi-lo) for v in vals];L=[n(4.5,3.0,f'{fmt(a)} {sign(d+c)} = {fmt(vals[2])}',B,15),line(-.3,0,9.3,0,B,'->')]
 for j,(v,x) in enumerate(zip(vals,xs)):
  col=B if j==0 else G
  L += [line(x,-.12,x,.12,col)]
  if j==0:L += [n(x,-.6,fmt(v),col,16)]
  elif j==1:L += [n(x,.55,fmt(v),col,16)]
  else:L += [line(x,-.2,x,-1.05,col),n(x,-1.45,fmt(v),col,16)]
 L += [line(xs[0],1.5,xs[1],1.5,G,'->'),n((xs[0]+xs[1])/2,2.05,sign(d),G,16),line(xs[1],-2.25,xs[2],-2.25,G,'->'),n((xs[1]+xs[2])/2,-2.85,sign(c),G,16)]
 return pic(L)
def tokens(a,wanted,corr=False,retrait=False):
 total=20 if wanted<20 else 40;cols=10;rows=total//cols;L=[n(2.7,rows*.65+2.0,f'{"Stock" if retrait else "Départ"} : {fmt(a)}',B,14),n(2.7,rows*.65+1.15,f'{"Retirer" if retrait else "Ajouter"} exactement {wanted}',B,14)]
 for k in range(total):
  x=(k%cols)*.6;y=(rows-1-k//cols)*.65;surplus=k>=wanted;col=G if corr and surplus else B
  L += [rect(x,y,.42,.42,col)]
  if corr and (surplus if not retrait else not surplus):L += [line(x+.05,y+.05,x+.37,y+.37,col),line(x+.05,y+.37,x+.37,y+.05,col)]
 L += [n(2.7,-.8,f'{rows} rangées de 10 : {total} objets',B,12)]
 if corr:L += [n(2.7,-1.65,f'{total-wanted} '+('objet rendu' if retrait else 'objets en trop à reprendre') if total-wanted!=1 else '1 objet retiré en trop à rendre',G,12)]
 else:L += [n(2.7,-1.65,'Quel surplus faut-il corriger ?',B,12)]
 return pic(L)
def bar(a,b,corr=False):
 # Les longueurs sont proportionnelles ; le grand stock est représenté à part.
 p=6*a/(a+b)
 L=[n(3,2.3,'Stock et livraison',B,14),rect(0,0,p,.8),rect(p,0,6-p,.8),n(p/2,.4,fmt(a),B,16),line((p+6)/2,.9,(p+6)/2,1.4),n(5.8,1.8,str(b),B,16),n(3,-.85,'Total : '+(fmt(a+b) if corr else '?'),G if corr else B,16)]
 return pic(L)
DATA={4653:(37,20,-2),4654:(1475,10,-2),4655:(2368,10,-1),4656:(1504,-10,1),4657:(4100,-40,1),4658:(2871,30,-1),4659:(3487,40,-2),4660:(2604,-20,1),4661:(1450,-30,1)}
FIGURES={'cours_jetons':tokens(24,18,True),'cours_ajout_huit':axis(248,30,-2),'cours_ajout_neuf':route(1326,20,-1,True),'cours_retrait':axis(1506,-30,1),'fiche_retrait':route(1506,-30,1,True)}
for oid,(a,d,c) in DATA.items():
 FIGURES[f'ex{oid}_enonce']=tokens(a,18) if oid==4653 else bar(3487,38) if oid==4659 else tokens(2604,19,retrait=True) if oid==4660 else route(a,d,-1 if oid==4661 else c,hide_ops=oid in [4654,4655,4656,4657],titre='Proposition de Noé : à vérifier' if oid==4661 else 'Atteindre 2 900 : quantité ajoutée ?' if oid==4658 else None)
 FIGURES[f'ex{oid}_corrige']=route(a,d,c,True)
FIGURES['ex4653_jetons']=tokens(37,18,True)
FIGURES['ex4658_retrait']=route(6400,-30,1,True)
FIGURES['ex4659_livres']=bar(3487,38,True)
FIGURES['ex4660_feuille']=tokens(2604,19,True,True)
M={'cours':{'339':{}},'fiches':{'277':{}},'exercices':{}}
for j,key in enumerate(['cours_jetons','cours_ajout_huit','cours_ajout_neuf','cours_retrait'],1):M['cours']['339'][str(j)]={'fichier':key+'.png','alt':{'cours_jetons':'Boîte de 24 jetons ; plateau de 20 dont deux sont repris en vert pour ajouter seulement 18.','cours_ajout_huit':'Positions proportionnelles : de 248 à 278 par ajout de 30, puis retour de 2 à 276 ; correction verte.','cours_ajout_neuf':'De 1 326, ajouter 20 pour atteindre 1 346, puis retirer 1 pour arriver à 1 345 ; étapes vertes.','cours_retrait':'Positions proportionnelles : de 1 506 à 1 476 par retrait de 30, puis rendre 1 pour atteindre 1 477 ; vert.'}[key]}
M['fiches']['277']['1']={'fichier':'fiche_retrait.png','alt':'1 506 moins 29 : retirer 30 donne 1 476, puis rendre 1 donne 1 477 ; étapes vertes.'}
for oid,(a,d,c) in DATA.items():
 M['exercices'][str(oid)]={str(j):{'fichier':f'ex{oid}_{suf}.png','alt':('Support du calcul sans résultat, étapes à compléter.' if j==1 else f'Départ {a}, détour {d:+d} vers {a+d}, correction {c:+d} vers {a+d+c} ; réponses en vert.')} for j,suf in [(1,'enonce'),(2,'corrige')]}
M['exercices']['4653']['1']['alt']='Départ 37 jetons, ajout voulu 18 : plateau de 20 cases, surplus et total à chercher.'
M['exercices']['4659']['1']['alt']='Stock de 3 487 livres et livraison de 38, total inconnu ; barres proportionnelles et petite partie repérée hors de la barre.'
M['exercices']['4660']['1']['alt']='Stock de 2 604 feuilles ; retrait voulu 19, plateau de 20 cases pour comprendre le surplus retiré ; réponses absentes.'
M['exercices']['4661']['1']['alt']='Proposition de Noé : départ 1 450, retrait de 30 puis retrait de 1 ; étapes sans résultat à vérifier et réparer.'
for oid,pos,key,alt in [(4653,3,'ex4653_jetons','Plateau de 20 jetons : deux jetons en trop barrés en vert pour ajouter seulement 18.'),(4658,3,'ex4658_retrait','De 6 400, retirer 30 donne 6 370 ; rendre 1 donne 6 371. On a retiré 29 ; étapes vertes.'),(4659,3,'ex4659_livres','Stock de 3 487 livres plus 38 reçus ; barres proportionnelles et total 3 525 en vert.'),(4660,3,'ex4660_feuille','Vingt feuilles envisagées : dix-neuf barrées, une en vert à rendre pour retirer exactement dix-neuf.')]:M['exercices'][str(oid)][str(pos)]={'fichier':key+'.png','alt':alt}
if __name__=='__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2),encoding='utf8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
FIGURES['cours_choix'] = route(620, 20, -1, True, titre='Calculer 620 + 19')
FIGURES['fiche_ajout'] = route(2798, 20, -2, True, titre='Calculer 2 798 + 18')
FIGURES['ex4653_q4_corrige'] = route(37, 30, -2, True, titre='Ajouter 28 jetons à 37')
FIGURES['ex4654_q4_corrige'] = route(2594, 20, -2, True)
FIGURES['ex4655_q4_corrige'] = route(3995, 30, -1, True)
FIGURES['ex4656_q4_corrige'] = route(5010, -20, 1, True)
FIGURES['ex4657_q4_corrige'] = route(7000, -10, 1, True)
FIGURES['ex4658_q4_corrige'] = route(1562, 40, -2, True, titre='1 562 + 38 : atteindre 1 600')
FIGURES['ex4659_q4_corrige'] = route(3525, -30, 1, True, titre='Prêter 29 livres sur 3 525')
FIGURES['ex4660_q4_corrige'] = route(2585, 10, -1, True, titre='Rapporter 9 feuilles')
FIGURES['ex4661_q4_corrige'] = route(2300, -40, 1, True)


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
