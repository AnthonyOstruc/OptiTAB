from pathlib import Path
import json
FIGURES={};B='otNavy';G='otGreenDark'
def node(x,y,t,c=B):return rf'\node[text={c}] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,xx,yy,c=B,opts=''):return rf'\draw[{c},line width=.85pt{","+opts if opts else ""}] ({x:.6f},{y:.6f})--({xx:.6f},{yy:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def rect(x,y,w,h,c=B,fill=False):return rf'\draw[{c}{",fill="+c+"!12" if fill else ""},line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def mental(corr=False,course=False):
 before=[6,2,3] if course else [5,3,4];add=3 if course else 2;L=[node(1.55,3.65,'Unités, dixièmes et centièmes')]
 for j,(label,n) in enumerate(zip(['U','d','c'],before)):
  x=j*1.55;L += [line(x,0,x,3.15),node(x,-.5,label)]
  for k in range(n+(add if corr and j==0 else 0)):
   c=G if corr and j==0 and k>=n else B
   L.append(rf'\filldraw[draw={c},fill={c}!23] ({x:.6f},{.22+k*.3:.6f}) circle (.105);')
 if corr:L.append(node(1.55,-1.4,r'$6{,}23+3=9{,}23$' if course else r'$5{,}34+2=7{,}34$',G))
 return pic(L)
X={'H':0,'D':.9,'U':1.8,'d':3.1,'c':4.0};COMMA=2.45
def number(value,y,c=B):
 integer,*fract=value.split('.');L=[]
 for j,digit in enumerate(reversed(integer)):L.append(node(X[['U','D','H'][j]],y,'$'+digit+'$',c))
 if fract:
  L.append(node(COMMA,y-.12,'$,$',c))
  for label,digit in zip(['d','c'],fract[0]):L.append(node(X[label],y,'$'+digit+'$',c))
 return L
def posed(kind='add',corr=False,course=False):
 if kind=='add':a,b,result,op=('4.80','3.65','8.45','+') if course else ('4.70' if corr else '4.7','2.85','7.55','+')
 elif kind=='sub':a,b,result,op=('12.00','4.76','7.24','-') if course else ('10.00','3.48','6.52','-')
 elif kind=='product':a,b,result,op=('6.24','4','24.96',r'\times') if course else ('3.45','6','20.70',r'\times')
 else:a,b,result,op=('5.60' if corr else '5.6'),'2.14','7.74','+'
 L=[node(2.,2.6,'Multiplier et retrouver les unités' if kind=='product' else 'Aligner les mêmes rangs')]
 if kind!='product':
  for k,x in X.items():L.append(node(x,1.9,k))
 L+=number(a,.75)
 if kind=='product':L.append(node(X['c'],0,'$'+b+'$'))
 else:L+=number(b,0)
 L += [node(-.65,0,'$'+op+'$'),line(-.15,-.42,4.35,-.42)]
 if corr:
  L+=number(result,-1.,G)
  if kind=='add':L.append(node(X['U'],1.32,'$1$',G))
  if kind=='product':
   for column,digit in ([('d','1')] if course else [('d','3'),('U','2')]):L.append(node(X[column],1.4,'$'+digit+'$',G))
 else:L.append(node(2.,-1.05,'?'))
 return pic(L)
def slide(corr=False,course=False,divide=False):
 if divide:before={'D':'6','U':'3','d':'4'};after={'U':'6','d':'3','c':'4'};direction=1;caption=r'$63{,}4\div10=6{,}34$'
 elif course:before={'U':'4','d':'2','c':'6'};after={'D':'4','U':'2','d':'6'};direction=-1;caption=r'$4{,}26\times10=42{,}6$'
 else:before={'U':'0','d':'8','c':'5'};after={'U':'8','d':'5'};direction=-1;caption=r'$0{,}85\times10=8{,}5$'
 ranks=['D','U','d','c'];L=[node(1.8,2.1,'Diviser par 10' if divide else 'Multiplier par 10')]
 for j,k in enumerate(ranks):L.append(node(j*1.2,1.35,k))
 for row,values in [(0,before),(-2.,after if corr else {k:'?' for k in after})]:
  for k,v in values.items():L.append(node(ranks.index(k)*1.2,row,'$'+v+'$',G if corr and row else B))
  L.append(node(1.8,row-.12,'$,$',G if corr and row else B))
 for k,digit in before.items():
  if digit=='0':continue
  j=ranks.index(k);dest=j+direction
  L.append(line(j*1.2,-.35,dest*1.2,-1.65,G if corr else B,'->'))
 if corr:L.append(node(1.8,-3.0,caption,G))
 return pic(L)
def complement(corr=False):
 w=5.2*.35;L=[node(2.6,1.5,'Une bande entière = une unité')]
 L += [rect(0,0,w,.7,B,True),rect(w,0,5.2-w,.7,G if corr else B,corr),node(w/2,.35,'$0{,}35$'),node((w+5.2)/2,.35,'$0{,}65$' if corr else '?',G if corr else B)]
 if corr:L.append(node(2.6,-.85,r'$0{,}35+0{,}65=1$',G))
 return pic(L)
def money(corr=False,course=False):
 vals=['8,65','8,70','9','10'] if course else ['7,45','7,50','8','10'];adds=['0,05','0,30','1'] if course else ['0,05','0,50','2'];L=[node(3.4,1.7,'Des paliers de calcul, sans échelle')]
 for j,v in enumerate(vals):
  x=j*1.85;L += [rect(x,-.35,1.3,.7),node(x+.65,0,v)]
  if j<3:L += [line(x+1.4,0,x+1.75,0,B,'->'),node(x+1.575,.75,'+'+adds[j] if corr else '+ ?',G if corr else B)]
 if corr:L.append(node(3.4,-1.3,'Monnaie : '+('1,35' if course else '2,55')+' euros',G))
 return pic(L)
def ribbon(corr=False):
 one=5.6*.9/2.75;L=[node(2.8,1.6,'Ruban entier : 2,75 m'),line(0,1.05,5.6,1.05),line(0,.95,0,1.15),line(5.6,.95,5.6,1.15)]
 for x in [0,one]:L += [rect(x,-.35,one,.7),node(x+one/2,0,'0,9 m')]
 L += [rect(2*one,-.35,5.6-2*one,.7,G if corr else B,corr),node((2*one+5.6)/2,0,'0,95 m' if corr else '?',G if corr else B)]
 return pic(L)
def runner(corr=False):
 L=[node(2.7,1.6,'Lundi : 4,5 km'),rect(0,0,5.4,.6),node(2.7,-.65,'Mardi : '+('2,7 km' if corr else '?'),G if corr else B),rect(0,-1.7,3.24,.6,G if corr else B,corr),line(3.24,-2.2,5.4,-2.2),line(3.24,-2.3,3.24,-2.1),line(5.4,-2.3,5.4,-2.1),node(4.32,-2.8,'1,8 km de moins')]
 if corr:L.append(node(2.7,-3.75,r'$4{,}5+2{,}7=7{,}2$ km',G))
 return pic(L)

def bead_fig(before,j0,add,caption):
 L=[node(1.55,3.65,'Unités, dixièmes et centièmes')]
 for j,(label,n) in enumerate(zip(['U','d','c'],before)):
  x=j*1.55;L += [line(x,0,x,3.15),node(x,-.5,label)]
  for k in range(n+(add if j==j0 else 0)):
   c=G if j==j0 and k>=n else B
   L.append(rf'\filldraw[draw={c},fill={c}!23] ({x:.6f},{.22+k*.3:.6f}) circle (.105);')
 L.append(node(1.55,-1.4,caption,G))
 return pic(L)
def posed2(a,b,result,op,carries=(),product=False,title='Aligner les mêmes rangs'):
 L=[node(2.,2.6,title)]
 if not product:
  for k,x in X.items():L.append(node(x,1.9,k))
 L+=number(a,.75)
 if product:L.append(node(X['c'],0,'$'+b+'$'))
 else:L+=number(b,0)
 L += [node(-.65,0,'$'+op+'$'),line(-.15,-.42,4.35,-.42)]
 L+=number(result,-1.,G)
 for col,d in carries:L.append(node(X[col],1.4 if product else 1.32,'$'+d+'$',G))
 return pic(L)
def slide2(before,after,direction,caption,title):
 ranks=['D','U','d','c'];L=[node(1.8,2.1,title)]
 for j,k in enumerate(ranks):L.append(node(j*1.2,1.35,k))
 for row,values,c in [(0,before,B),(-2.,after,G)]:
  for k,v in values.items():L.append(node(ranks.index(k)*1.2,row,'$'+v+'$',c))
  L.append(node(1.8,row-.12,'$,$',c))
 for k,digit in before.items():
  if digit=='0':continue
  j=ranks.index(k);L.append(line(j*1.2,-.35,(j+direction)*1.2,-1.65,G,'->'))
 L.append(node(1.8,-3.0,caption,G))
 return pic(L)
def band2(a,ta,tb,caption):
 w=5.2*a;L=[node(2.6,1.5,'Une bande entière = une unité')]
 L += [rect(0,0,w,.7,B,True),rect(w,0,5.2-w,.7,G,True),node(w/2,.35,ta),node((w+5.2)/2,.35,tb,G),node(2.6,-.85,caption,G)]
 return pic(L)
def money2(vals,adds,total):
 L=[node(1.85*(len(vals)-1)/2+.65,1.7,'Des paliers de calcul, sans échelle')]
 for j,v in enumerate(vals):
  x=j*1.85;L += [rect(x,-.35,1.3,.7),node(x+.65,0,v)]
  if j<len(vals)-1:L += [line(x+1.4,0,x+1.75,0,B,'->'),node(x+1.575,.75,'+'+adds[j],G)]
 L.append(node(1.85*(len(vals)-1)/2+.65,-1.3,'Monnaie : '+total+' euros',G))
 return pic(L)
def ribbon2():
 one=5.6*1.05/3.5;L=[node(2.8,1.6,'Ruban entier : 3,5 m'),line(0,1.05,5.6,1.05),line(0,.95,0,1.15),line(5.6,.95,5.6,1.15)]
 for j in range(3):L += [rect(j*one,-.35,one,.7),node(j*one+one/2,0,'1,05 m')]
 L += [rect(3*one,-.35,5.6-3*one,.7,G,True),node((3*one+5.6)/2,-.85,'0,35 m',G),node(2.8,-1.7,r'$3{,}5-3{,}15=0{,}35$',G)]
 return pic(L)
def runner2():
 a=5.4*2.8/4.05
 L=[node(2.7,1.6,'Jour 3 : 2,8 km'),rect(0,0,a,.6),node(2.7,-.65,'Jour 4 : 4,05 km',G),rect(0,-1.7,a,.6),rect(a,-1.7,5.4-a,.6,G,True),line(a,-2.2,5.4,-2.2,G),line(a,-2.3,a,-2.1,G),line(5.4,-2.3,5.4,-2.1,G),node((a+5.4)/2,-2.8,'1,25 km de plus',G)]
 L.append(node(2.7,-3.75,r'$2{,}8+1{,}25=4{,}05$ km',G))
 return pic(L)
def regroup_fig():
 u=.6;L=[node(2.6,1.5,'Regrouper pour faire un entier')]
 L += [rect(0,0,3.7*u,.7),node(3.7*u/2,.35,'3,7'),rect(3.7*u,0,.3*u,.7,G,True),node(3.85*u,.95,'0,3',G),node(4*u+.75,.35,'= 4',G)]
 L += [rect(0,-1.4,4*u,.7,G,True),node(2*u,-1.05,'4',G),rect(4*u,-1.4,4.65*u,.7),node(4*u+4.65*u/2,-1.05,'4,65')]
 L.append(node(2.6,-2.2,r'$4+4{,}65=8{,}65$',G))
 return pic(L)
def exchange_fig():
 s=.15;L=[node(2.9,2.35,'Les échanges se font par dix')]
 L += [rect(0,0,1.5,1.5,B,True),node(.75,-.45,'1 unité'),node(1.85,.75,'=')]
 for k in range(10):L.append(rect(2.2+k*s,0,s,1.5,G,True))
 L += [node(2.95,-.45,'10 dixièmes',G),node(4.25,.75,';')]
 L += [rect(4.7,0,s,1.5,B,True),node(4.775,-.45,'1 dixième'),node(5.35,.75,'=')]
 for k in range(10):L.append(rect(5.8,k*s,s,s,G,True))
 L.append(node(5.875,-.95,'10 centièmes',G))
 return pic(L)
def pieces_fig():
 L=[node(2.8,1.6,'Quatre morceaux identiques'),line(0,1.05,5.6,1.05),line(0,.95,0,1.15),line(5.6,.95,5.6,1.15)]
 for j in range(4):L += [rect(j*1.4,-.35,1.4,.7),node(j*1.4+.7,0,'6,24 m')]
 L.append(node(2.8,-1.2,r'$6{,}24\times4=24{,}96$ m',G))
 return pic(L)

FIGURES['cours_mental']=mental(True,True)
FIGURES['cours_addition']=posed('add',True,True)
FIGURES['cours_soustraction']=posed('sub',True,True)
FIGURES['cours_fois_dix']=slide(True,True)
FIGURES['cours_diviser_dix']=slide(True,True,True)
FIGURES['cours_produit']=posed('product',True,True)
FIGURES['cours_monnaie']=money(True,True)
FIGURES['fiche_addition']=posed('add',True,True)
for stem,fun in [('mental',mental),('addition',posed),('soustraction',lambda corr=False:posed('sub',corr)),('dix',slide),('produit',lambda corr=False:posed('product',corr)),('complements',complement),('monnaie',money),('ruban',ribbon),('coureur',runner),('aligner',lambda corr=False:posed('align',corr))]:
 FIGURES[stem+'_enonce']=fun(corr=False);FIGURES[stem+'_corrige']=fun(corr=True)

FIGURES['321_cours_regrouper']=regroup_fig()
FIGURES['321_cours_echanges']=exchange_fig()
FIGURES['321_cours_morceaux']=pieces_fig()
FIGURES['321_q4_4424']=bead_fig([3,5,2],2,4,r'$3{,}52+0{,}04=3{,}56$')
FIGURES['321_q4_4422']=posed2('6.58','2.70','9.28','+',[('U','1')])
FIGURES['321_q4_4423']=posed2('7.00','2.64','4.36','-',[('U','6'),('d','9'),('c','10')])
FIGURES['soustraction_corrige']=posed2('10.00','3.48','6.52','-',[('D','0'),('U','9'),('d','9'),('c','10')])
FIGURES['321_q4_4425']=slide2({'U':'5','d':'2'},{'U':'0','d':'5','c':'2'},1,r'$5{,}2\div10=0{,}52$','Diviser par 10')
FIGURES['321_q4_4428']=posed2('2.35','4','9.40',r'\times',[('d','2'),('U','1')],True,'Multiplier et retrouver les unités')
FIGURES['321_q4_4427']=band2(.72,'$0{,}72$','$0{,}28$',r'$0{,}72+0{,}28=1$')
FIGURES['321_q4_4431']=money2(['13,80','14','20'],['0,20','6'],'6,20')
FIGURES['321_q4_4435']=ribbon2()
FIGURES['321_q4_4433']=runner2()
FIGURES['321_q4_4436']=posed2('11.20','2.14','13.34','+')

if __name__=='__main__':
 pairs={4424:'mental',4422:'addition',4423:'soustraction',4425:'dix',4428:'produit',4427:'complements',4431:'monnaie',4435:'ruban',4433:'coureur',4436:'aligner'}
 descriptions={
 'cours_mental':'Boulier de 6,23 avec trois unités vertes ajoutées ; résultat 9,23.',
 'cours_addition':'Addition posée de 4,80 et 3,65 avec une unité de retenue ; résultat vert 8,45.',
 'cours_soustraction':'Soustraction posée 12,00 moins 4,76 ; résultat vert 7,24.',
 'cours_fois_dix':'Les chiffres de 4,26 changent d’un rang lors de la multiplication par dix : 42,6.',
 'cours_diviser_dix':'Les chiffres de 63,4 passent aux rangs dix fois plus petits : 6,34.',
 'cours_produit':'Produit posé 6,24 par quatre, avec une retenue ; résultat vert 24,96.',
 'cours_monnaie':'Paliers de 8,65 à 8,70, puis 9 et 10 ; ajouts verts et monnaie 1,35 euro.',
 'fiche_addition':'Rangs alignés dans l’addition de 4,80 et 3,65 ; résultat vert 8,45.',
 'mental_enonce':'Boulier représentant cinq unités, trois dixièmes et quatre centièmes, sans unités ajoutées.',
 'mental_corrige':'Deux billes unités vertes ajoutées au boulier de 5,34 ; résultat 7,34.',
 'addition_enonce':'Addition de 4,7 et 2,85 préparée avec les rangs alignés et un résultat inconnu.',
 'addition_corrige':'Addition complétée : 4,70 plus 2,85, une unité de retenue et résultat vert 7,55.',
 'soustraction_enonce':'Soustraction posée 10,00 moins 3,48, avec la ligne du résultat inconnue.',
 'soustraction_corrige':'Même soustraction avec les échanges notés en vert au-dessus (0 dizaine, 9 unités, 9 dixièmes, 10 centièmes) et le résultat vert 6,52.',
 'dix_enonce':'Chiffres de 0,85 avant multiplication par dix et rangs d’arrivée à compléter.',
 'dix_corrige':'Huit dixièmes deviennent huit unités et cinq centièmes cinq dixièmes ; résultat vert 8,5.',
 'produit_enonce':'Produit de 3,45 par six préparé sans résultat.',
 'produit_corrige':'Produit posé de 3,45 par six, retenues vertes et résultat 20,70.',
 'complements_enonce':'Une bande unité contient 0,35 en bleu et une partie complémentaire inconnue.',
 'complements_corrige':'La partie complémentaire de 0,35 est verte et vaut 0,65 ; le tout vaut une unité.',
 'monnaie_enonce':'Paliers 7,45, 7,50, 8 et 10 euros ; montants à ajouter remplacés par des inconnues.',
 'monnaie_corrige':'Ajouts verts de 0,05, 0,50 et deux euros ; monnaie totale de 2,55 euros.',
 'ruban_enonce':'Ruban de 2,75 mètres, deux morceaux de 0,9 mètre et un reste inconnu.',
 'ruban_corrige':'Même ruban ; le reste est coloré en vert et annoté 0,95 mètre.',
 'coureur_enonce':'Deux barres comparant lundi 4,5 km et mardi inconnu, avec écart donné 1,8 km.',
 'coureur_corrige':'Distance du mardi complétée en vert à 2,7 km ; total de deux jours 7,2 km.',
 'aligner_enonce':'Addition préparée de 5,6 et 2,14, avec les mêmes rangs alignés, résultat inconnu.',
 'aligner_corrige':'Addition de 5,60 et 2,14 complétée en vert, résultat 7,74.'}
 def item(n):return {'fichier':n+'.png','alt':descriptions[n]}
 C={'cours':{'322':{str(i):item(n) for i,n in enumerate(list(FIGURES)[:7],1)}},'fiches':{'260':{'1':item('fiche_addition')}},'exercices':{str(id):{'1':item(n+'_enonce'),'2':item(n+'_corrige')} for id,n in pairs.items()}}
 for k,(n,a) in {'8':('321_cours_regrouper','Bandes : trois virgule sept et zéro virgule trois forment quatre, puis quatre plus quatre virgule soixante-cinq font huit virgule soixante-cinq'),'9':('321_cours_echanges','Une unité égale dix dixièmes ; un dixième égale dix centièmes'),'10':('321_cours_morceaux','Quatre morceaux de six virgule vingt-quatre mètres bout à bout : vingt-quatre virgule quatre-vingt-seize mètres')}.items():C['cours']['322'][k]={'fichier':n+'.png','alt':a}
 for k,a in {4424:'Boulier de trois virgule cinquante-deux avec quatre centièmes verts ajoutés : trois virgule cinquante-six',4422:'Addition posée de six virgule cinquante-huit et deux virgule soixante-dix avec une retenue : neuf virgule vingt-huit',4423:'Soustraction posée de sept virgule zéro zéro moins deux virgule soixante-quatre avec les échanges : quatre virgule trente-six',4425:'Les chiffres de cinq virgule deux passent au rang dix fois plus petit : zéro virgule cinquante-deux',4428:'Produit posé de deux virgule trente-cinq par quatre avec retenues : neuf virgule quarante',4427:'Bande unité : zéro virgule soixante-douze en bleu et le complément zéro virgule vingt-huit en vert',4431:'Paliers de treize virgule quatre-vingts à quatorze puis vingt euros : monnaie six virgule vingt euros',4435:'Ruban de trois virgule cinq mètres, trois morceaux de un virgule zéro cinq mètre et un reste vert de zéro virgule trente-cinq mètre',4433:'Barres du jour trois, deux virgule huit kilomètres, et du jour quatre, un virgule vingt-cinq kilomètre de plus : quatre virgule zéro cinq kilomètres',4436:'Addition posée de onze virgule vingt et deux virgule quatorze : treize virgule trente-quatre'}.items():C['exercices'][str(k)]['3']={'fichier':f'321_q4_{k}.png','alt':a}
 C['fiches']['260']['2']={'fichier':'cours_fois_dix.png','alt':'Multiplier par dix : chaque chiffre de quatre virgule vingt-six passe au rang dix fois plus grand'}
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
