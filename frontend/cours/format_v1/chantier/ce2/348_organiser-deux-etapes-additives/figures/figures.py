from pathlib import Path
import json
B='otNavy';G='otGreenDark'
def n(x,y,t,c=B,size=16):return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):return rf'\draw[{c},line width=.8pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c=B):return rf'\draw[{c},fill={c}!4,line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def fmt(a,money=False):return f'{a//100},{a%100:02d} €' if money else f'{a:,}'.replace(',',r'\,')
def bracket(x,xx,y,c=B):return [line(x,y,xx,y,c),line(x,y-.1,x,y+.1,c),line(xx,y-.1,xx,y+.1,c)]
def compare_total(a,b,corr=False,title='',names=('A','B'),money=False):
 total=a+b;wa=8*a/total;wb=8*b/total;lo=min(wa,wb);hi=max(wa,wb)
 L=[n(3.3,3.05,title,B,16),rect(0,0,wa,.75),rect(0,-2,wb,.75,G if corr else B),n(-1.1,.35,names[0],B,13),n(-1.1,-1.65,names[1],B,13),n(wa/2,1.4,fmt(a,money),B,18),n(wb/2,-.6,fmt(b,money) if corr else '?',G if corr else B,18)]
 L += [line(lo,.75,lo,-2.2,B+'!40','dashed')]+bracket(lo,hi,-2.55)+[n((lo+hi)/2,-3.25,'Écart : '+fmt(abs(a-b),money),B,15)]
 L += [rect(0,-4.8,wa,.75),rect(wa,-4.8,wb,.75,G if corr else B),n(wa/2,-4.425,names[0],B,13),n(wa+wb/2,-4.425,names[1],B,13)]
 L += bracket(0,8,-5.2,G if corr else B)+[n(4,-5.9,fmt(total,money) if corr else '?',G if corr else B,20),n(4,-6.6,'Ensemble',B,14)]
 if corr:L += [n(4,-7.55,f'{fmt(a,money)} + {fmt(b,money)} = {fmt(total,money)}',G,16)]
 return pic(L)
def flow(a,b,c,sign1,sign2,corr=False,title='',labels=('Départ','Après action 1','Après action 2'),events=('Première action','Deuxième action'),unit=''):
 mid=a+sign1*b;end=mid+sign2*c;assert mid>=0 and end>=0
 L=[n(1,2.2,title,B,16)]
 for j,(value,label) in enumerate(zip([a,mid,end],labels)):
  y=-2.8*j;col=G if corr and j else B
  current_unit=unit[j] if isinstance(unit,(list,tuple)) else unit
  L += [rect(-3,y-.85,6,1.7,col),n(0,y+.35,label,B,14),n(0,y-.3,(fmt(value)+(' '+current_unit if current_unit else '')) if j==0 or corr else '?',col,20)]
  if j<2:
   value=[b,c][j];sgn=[sign1,sign2][j];text=('+' if sgn>0 else '−')+' '+fmt(value) if corr else fmt(value)+' '+events[j]
   L += [line(0,y-1.05,0,y-1.75,B,'-{Stealth[length=2.2mm]}'),n(3.95,y-1.4,text,G if corr else B,14)]
 return pic(L)
def ribbon(corr=False):
 total=850;a=175;b=248;removed=a+b;r=total-removed;x=8*a/total;y=8*removed/total;col=G if corr else B
 L=[n(4,4.9,'Ruban : longueurs en cm',B,16)]+bracket(0,8,3.05)+[n(4,3.75,'850',B,18)]
 L += [rect(0,0,x,.75),rect(x,0,y-x,.75),rect(y,0,8-y,.75,col)]
 L += bracket(0,y,1.4,col)+bracket(y,8,1.4,col)
 L += [n(y/2,2.15,'Retirés : '+('423' if corr else '?'),col,16),n((y+8)/2,2.15,'Reste : '+('427' if corr else '?'),col,16)]
 for left,right,label,value,cc in [(0,x,'1er',str(a),B),(x,y,'2e',str(b),B),(y,8,'Restant','427' if corr else '?',col)]:
  L += bracket(left,right,-.35,cc)+[n((left+right)/2,-.95,value,cc,18),n((left+right)/2,-1.7,label,B,13)]
 if corr:L += [n(4,-2.8,'175 + 248 = 423',G,16),n(4,-3.7,'850 − 423 = 427',G,16)]
 return pic(L)
def masses(corr=False):
 w=7.2;a=w*40/90;b=w*55/90;col=G if corr else B
 L=[n(3,3.3,'Masses des trois sachets',B,16),rect(0,1,a,.75),rect(0,-1,b,.75,col),rect(0,-3.5,b,.75),rect(b,-3.5,w-b,.75,col)]
 for x,y,label in [(-1,1.35,'A'),(-1,-.65,'B'),(-1,-3.15,'C')]:L += [n(x,y,label,B,14)]
 L += [n(a/2,2.2,'40 g',B,18),n(b/2,.25,'55 g' if corr else '?',col,18),n(1.6,-2.15,'90 g',B,18)]
 L += bracket(a,b,.8)+[n((a+b)/2,.25,'15 g',B,16)]
 L += bracket(b,w,-4.2,col)+[n((b+w)/2,-4.85,'35 g' if corr else '?',col,18),n((b+w)/2,-5.6,'Écart C et B',B,13)]
 return pic(L)
def method():
 L=[]
 for j,(head,desc) in enumerate([('Étape 1','Résultat intermédiaire'),('Étape 2','Réponse finale')]):
  y=-2.8*j;c=G if j else B
  L += [rect(-3,y-.8,6,1.6,c),n(0,y+.3,head,c,18),n(0,y-.3,desc,B,14)]
 L += [line(0,-1,0,-1.8,B,'-{Stealth[length=2.2mm]}'),n(0,-4.5,'Nommer ce que compte chaque résultat',B,14)]
 return pic(L)
FIGURES={'cours_etapes':method(),'cours_compar_inconnu':compare_total(138,165,title='Cartes des deux enfants',names=('Lina','Noé')),'cours_compar_corrige':compare_total(138,165,True,'Cartes des deux enfants',('Lina','Noé')),'cours_stock':flow(680,145,218,1,-1,True,'Deux actions sur le stock',('Départ','Après la livraison','Après l’utilisation'),('reçues','utilisées'),'feuilles'),'cours_inverse':compare_total(95,83,True,'Billes des deux enfants',('Mila','Noé')),'fiche_cartes':compare_total(138,165,True,'Cartes des deux enfants',('Lina','Noé'))}
COMPS={4743:(146,174,'Images des deux enfants',('Lina','Noé'),False),4744:(215,168,'Cartes des deux enfants',('Mila','Sami'),False),4750:(1250,925,'Argent des deux enfants',('Lina','Sami'),True),4751:(128,163,'Cartes des deux enfants',('Noé','Sami'),False)}
FLOWS={4745:(2450,875,1268,1,-1,'Stock de feuilles',('Départ','Après la livraison','Après l’utilisation'),('reçues','utilisées'),'feuilles'),4746:(438,125,87,-1,1,'Passagers du train',('Départ','Après les descentes','Après les montées'),('descendus','montés'),'passagers'),4748:(178,35,75,-1,-1,'Livres de la bibliothèque',('Tous les livres','Romans reçus','Romans à ranger'),('documentaires','romans rangés'),('livres','romans','romans'))}
for oid,(a,b,title,names,money) in COMPS.items():
 for corr,tag in [(False,'enonce'),(True,'corrige')]:FIGURES[f'ex{oid}_{tag}']=compare_total(a,b,corr,title,names,money)
for oid,(a,b,c,s1,s2,title,labels,events,unit) in FLOWS.items():
 for corr,tag in [(False,'enonce'),(True,'corrige')]:FIGURES[f'ex{oid}_{tag}']=flow(a,b,c,s1,s2,corr,title,labels,events,unit)
FIGURES['ex4747_enonce']=ribbon();FIGURES['ex4747_corrige']=ribbon(True)
FIGURES['ex4749_enonce']=masses();FIGURES['ex4749_corrige']=masses(True)
M={'cours':{'349':{}},'fiches':{'287':{}},'exercices':{}}
for j,(key,alt) in enumerate([
 ('cours_etapes','Deux cadres successifs : étape un, résultat intermédiaire, puis étape deux, réponse finale ; flèche entre les cadres.'),
 ('cours_compar_inconnu','Lina 138 cartes et écart de 27 avec Noé ; cartes de Noé et total des deux collections à chercher.'),
 ('cours_compar_corrige','Lina 138 cartes, Noé 165 et total 303 complétés en vert ; deux quantités différentes nommées.'),
 ('cours_stock','Stock 680 feuilles, livraison 145, utilisation 218 ; stock intermédiaire 825 et final 607 en vert.'),
 ('cours_inverse','Mila 95 billes, écart de 12 ; Noé 83 et total 178 complétés en vert.')],1):M['cours']['349'][str(j)]={'fichier':key+'.png','alt':alt}
M['fiches']['287']['1']={'fichier':'fiche_cartes.png','alt':'Lina 138 cartes et écart 27 ; collection intermédiaire de Noé 165 et total 303, réponses en vert.'}
for oid,(a,b,title,names,money) in COMPS.items():
 def val(v):return f'{v//100},{v%100:02d} euros' if money else str(v)
 M['exercices'][str(oid)]={'1':{'fichier':f'ex{oid}_enonce.png','alt':f'{title} : {names[0]} {val(a)}, écart {val(abs(a-b))} ; quantité de {names[1]} et total inconnus.'},'2':{'fichier':f'ex{oid}_corrige.png','alt':f'{title} : quantité intermédiaire de {names[1]} {val(b)}, total {val(a+b)}, complétés en vert.'}}
for oid,(a,b,c,s1,s2,title,labels,events,unit) in FLOWS.items():
 mid=a+s1*b;end=mid+s2*c
 M['exercices'][str(oid)]={'1':{'fichier':f'ex{oid}_enonce.png','alt':f'{title} : départ {a}, données {b} {events[0]} et {c} {events[1]} ; deux états suivants à chercher.'},'2':{'fichier':f'ex{oid}_corrige.png','alt':f'{title} : départ {a}, résultat intermédiaire {mid} puis final {end}, complétés en vert avec les opérations.'}}
M['exercices']['4747']={'1':{'fichier':'ex4747_enonce.png','alt':'Ruban 850 cm, morceaux coupés 175 et 248 cm ; total retiré et longueur restante inconnus.'},'2':{'fichier':'ex4747_corrige.png','alt':'Morceaux de 175 et 248 cm réunis en 423 cm ; sur 850 cm, partie restante 427 cm, réponses vertes.'}}
M['exercices']['4749']={'1':{'fichier':'ex4749_enonce.png','alt':'Trois sachets : A pèse 40 g, B 15 g de plus, C 90 g ; masse de B et écart entre C et B inconnus.'},'2':{'fichier':'ex4749_corrige.png','alt':'A pèse 40 g, B 55 g et C 90 g ; masse intermédiaire de B et écart final 35 g complétés en vert.'}}
if __name__=='__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2),encoding='utf-8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
FIGURES['cours_ruban'] = flow(600, 150, 220, -1, -1, True, 'Ruban de 600 cm', ('Départ', 'Après la 1re coupe', 'Après la 2e coupe'), ('coupés', 'coupés'), 'cm')
FIGURES['cours_argent'] = compare_total(450, 325, True, 'Argent de deux enfants', ('Léa', 'Max'), True)
FIGURES['cours_bus'] = flow(35, 12, 9, -1, 1, True, 'Passagers du bus', ('Départ', 'Après les descentes', 'Après les montées'), ('descendus', 'montés'), 'passagers')
FIGURES['fiche_stock'] = flow(680, 145, 218, 1, -1, True, 'Deux actions sur le stock', ('Départ', 'Après la livraison', 'Après l’utilisation'), ('reçues', 'utilisées'), 'feuilles')
FIGURES['fiche_billes'] = compare_total(95, 83, True, 'Billes des deux enfants', ('Mila', 'Noé'))
FIGURES['ex4743_q4_corrige'] = compare_total(174, 122, True, 'Images de Noé et Zoé', ('Noé', 'Zoé'))
FIGURES['ex4744_q4_corrige'] = compare_total(168, 204, True, 'Cartes de Sami et Tom', ('Sami', 'Tom'))
FIGURES['ex4745_q4_corrige'] = flow(2057, 640, 1125, 1, -1, True, 'Stock du lendemain', ('Départ', 'Après la livraison', 'Après l’utilisation'), ('reçues', 'utilisées'), 'feuilles')
FIGURES['ex4746_q4_corrige'] = flow(400, 156, 38, -1, 1, True, 'Deuxième arrêt', ('Départ', 'Après les descentes', 'Après les montées'), ('descendus', 'montés'), 'passagers')
FIGURES['ex4747_q4_corrige'] = flow(900, 260, 315, -1, -1, True, 'Ruban de 900 cm', ('Départ', 'Après la 1re coupe', 'Après la 2e coupe'), ('coupés', 'coupés'), 'cm')
FIGURES['ex4748_q4_corrige'] = flow(96, 41, 30, -1, -1, True, 'Nouvelle livraison', ('Tous les livres', 'Romans reçus', 'Romans à ranger'), ('documentaires', 'romans rangés'), ('livres', 'romans', 'romans'))
FIGURES['ex4749_q4_corrige'] = flow(90, 25, 55, -1, -1, True, 'Sachets C, D et B', ('Sachet C', 'Sachet D', 'D plus lourd que B de'), ('g de moins', 'g, masse de B'), 'g')
FIGURES['ex4750_q4_corrige'] = compare_total(925, 1100, True, 'Argent de Sami et Zoé', ('Sami', 'Zoé'), True)
FIGURES['ex4751_q4_corrige'] = compare_total(128, 74, True, 'Cartes de Noé et Lou', ('Noé', 'Lou'))


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
