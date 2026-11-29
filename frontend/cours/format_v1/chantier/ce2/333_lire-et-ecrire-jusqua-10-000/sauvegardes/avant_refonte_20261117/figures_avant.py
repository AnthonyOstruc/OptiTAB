from pathlib import Path
import json
B='otNavy';G='otGreenDark'
def n(x,y,t,c=B):return rf'\node[text={c}] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,xx,yy,c=B,opt=''):return rf'\draw[{c},line width=.8pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({xx:.6f},{yy:.6f});'
def rect(x,y,w,h,c=B,fill=None):return rf'\draw[{c},line width=.8pt{",fill="+fill if fill else ""}] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def piece(x,y,rank,c=B):
 if rank==0:
  L=[rect(x-.22,y-.22,.44,.44,c,c+'!10'),line(x-.22,y+.22,x-.08,y+.36,c),line(x+.22,y+.22,x+.36,y+.36,c),line(x-.08,y+.36,x+.36,y+.36,c),line(x+.36,y+.36,x+.36,y-.08,c),line(x+.22,y-.22,x+.36,y-.08,c)]
 elif rank==1:
  L=[rect(x-.22,y-.22,.44,.44,c,c+'!10')]
  for j in range(1,10):L += [line(x-.22+j*.044,y-.22,x-.22+j*.044,y+.22,c,'line width=.3pt'),line(x-.22,y-.22+j*.044,x+.22,y-.22+j*.044,c,'line width=.3pt')]
 elif rank==2:
  L=[rect(x-.055,y-.25,.11,.5,c,c+'!10')]
  for j in range(1,10):L += [line(x-.055,y-.25+j*.05,x+.055,y-.25+j*.05,c,'line width=.3pt')]
 else:L=[rect(x-.075,y-.075,.15,.15,c,c+'!10')]
 return L
def material(counts,corr=False,answer=None,title='Matériel de numération'):
 h=max(counts)*.7;L=[n(2.55,h+1.8,title)]
 for j,count in enumerate(counts):
  x=j*1.7;L += [n(x,h+.9,'MCDU'[j])]
  for i in range(count):L+=piece(x,i*.7,j,G if corr else B)
 L += [n(2.55,-1,'M : milliers ; C : centaines'),n(2.55,-1.65,'D : dizaines ; U : unités')]
 if answer:L += [n(2.55,-2.5,answer,G)]
 return pic(L)
def reference():
 L=[n(2.55,4,'La valeur de chaque pièce')]
 for j,lab in enumerate(['1 000','100','10','1']):L+=piece(j*1.7,2,j)+[n(j*1.7,.9,lab),n(j*1.7,.2,['Millier','Centaine','Dizaine','Unité'][j])]
 return pic(L)
def abacus(counts=None,answer=None,title='Un chiffre à chaque rang',five=False):
 labels=['DM','M','C','D','U'] if five else list('MCDU');L=[n((len(labels)-1)*.75,4.5,title)]
 for j,lab in enumerate(labels):
  x=j*1.5;L += [line(x,0,x,3.3),n(x,-.5,lab)]
  if counts is None:L += [n(x,3.8,'?')]
  else:
   for k in range(counts[j]):L += [rf'\filldraw[draw={G if answer else B},fill={G if answer else B}!20] ({x:.6f},{.25+k*.32:.6f}) circle (.11);']
 if answer:L += [n((len(labels)-1)*.75,-1.4,answer,G)]
 L += [n((len(labels)-1)*.75,-2.25,'M : milliers ; C : centaines'),n((len(labels)-1)*.75,-2.9,'D : dizaines ; U : unités')]
 if five:L += [n(3,-3.55,'DM : dizaines de milliers')]
 return pic(L)
def dual_abacus(a,b,corr=False,labels=None):
 L=[]
 for counts,y,label in [(a,6.5 if b is not None else 0,labels[0] if labels else 'Avant'),(b,0,labels[1] if labels else 'Après')]:
  if counts is None:continue
  L += [n(2.25,y+4.3,label)]
  for j,count in enumerate(counts):
   x=j*1.5;L += [line(x,y,x,y+3.1),n(x,y-.5,'MCDU'[j])]
   for k in range(count):L += [rf'\filldraw[draw={G if corr else B},fill={G if corr else B}!20] ({x:.6f},{y+.25+k*.3:.6f}) circle (.1);']
 L += [n(2.25,-1.4,'M : milliers ; C : centaines'),n(2.25,-2.05,'D : dizaines ; U : unités')]
 return pic(L)
def counters(corr=False,course=False):
 L=[]
 sets=[(['1 998','1 999','2 000','2 001'],'Une unité de plus à chaque pas')] if course else [(['3 998','3 999','4 000','4 001','4 002'],'Une unité de plus'),(['9 998','9 999','10 000'],'Dernier passage à compléter')]
 for row,(vals,title) in enumerate(sets):
  y=-row*3;L += [n(2.6,y+1.2,title)]
  for j,val in enumerate(vals):
   x=j*1.4;known=course or j<2;c=G if corr and not known else B
   L += [rect(x,y-.3,1.15,.6,c),n(x+.575,y,val if known or corr else '?',c)]
 if corr and not course:L += [n(2.6,-4.2,'10 000 : dix milliers',G)]
 return pic(L)
def cards(corr=False):
 L=[n(2.4,3,'Quatre cartes, chacune une seule fois')]
 for row,(vals,lab) in enumerate([('0258','Cartes disponibles')] if not corr else [('2058','Le plus petit nombre'),('8520','Le plus grand nombre')]):
  y=-row*2.5;L += [n(2.4,y+1.5,lab,G if corr else B)]
  for j,k in enumerate(vals):L += [rect(j*1.5,y,.9,.8,G if corr else B),n(j*1.5+.45,y+.4,k,G if corr else B)]
 return pic(L)
FIGURES={'cours_materiel':reference(),'cours_collection':material([3,5,2,7],True,'3 527 = 3 000 + 500 + 20 + 7'),'cours_zeros':dual_abacus([4,0,7,6],[4,7,0,6],True,['4 076','4 706']),'cours_suite':counters(course=True),'cours_dixmille':abacus([1,0,0,0,0],'10 000 : dix-mille',five=True),'fiche_collection':abacus([3,5,2,7],'3 527')}
for corr in [False,True]:
 suf='_corrige' if corr else '_enonce'
 FIGURES['lire'+suf]=material([4,2,0,5],corr,'4 205 = 4 000 + 200 + 5' if corr else None)
 FIGURES['mots'+suf]=abacus([7,0,0,8] if corr else None,'7 008 = 7 000 + 8' if corr else None,title='Rangs pour écrire les nombres')
 FIGURES['lettres'+suf]=abacus([2,4,0,8] if corr else [6,0,0,3],'2 408 : 8 unités' if corr else None,title='Relier les chiffres et les mots')
 FIGURES['valeur'+suf]=dual_abacus([5,7,2,6],[5,2,7,6] if corr else None,corr,['5 726','5 276 après échange'])
 FIGURES['construire'+suf]=material([8,0,4,9],True,'8 049 : huit-mille-quarante-neuf') if corr else abacus(title='Construire la collection demandée')
 FIGURES['suite'+suf]=counters(corr)
 FIGURES['livres'+suf]=material([1,2,1 if corr else 0,8],corr,'1 218 livres après ajout de 10' if corr else None,title='Inventaire de livres')
 FIGURES['cartes'+suf]=cards(corr)
 FIGURES['corriger'+suf]=abacus([6,0,3,4] if corr else [6,3,0,4],'6 034 : le 3 vaut 30' if corr else None,title='Écriture corrigée' if corr else 'Écriture proposée par Lina')
if __name__=='__main__':
 C={'cours':{'334':{}},'fiches':{'272':{}},'exercices':{}}
 course=[('cours_materiel','Matériel de numération : gros cube de mille, plaque de cent, barre de dix et petit cube unité, valeurs indiquées.'),('cours_collection','Trois milliers, cinq centaines, deux dizaines et sept unités : collection de 3 527 avec décomposition verte.'),('cours_zeros','Bouliers de 4 076 et 4 706, montrant les rangs vides et la place différente du chiffre 7.'),('cours_suite','Compteur 1 998, 1 999, 2 000, 2 001, une unité ajoutée à chaque pas.'),('cours_dixmille','Boulier à cinq rangs : une dizaine de milliers et zéro aux autres rangs ; 10 000, dix-mille.')]
 for j,(stem,alt) in enumerate(course,1):C['cours']['334'][str(j)]={'fichier':stem+'.png','alt':alt}
 C['fiches']['272']['1']={'fichier':'fiche_collection.png','alt':'Boulier de 3 527 : trois milliers, cinq centaines, deux dizaines et sept unités ; valeur écrite en vert.'}
 descriptions={4608:('lire','Collection à dénombrer : quatre gros cubes, deux plaques, aucune barre et cinq unités'),4609:('mots','Support à quatre rangs pour écrire les nombres annoncés en mots'),4610:('lettres','Rangs de nombres à écrire en lettres, avec attention aux rangs vides'),4611:('valeur','Boulier du nombre 5 726 ; centaines et dizaines à échanger'),4612:('construire','Support de numération pour construire huit milliers, quatre dizaines et neuf unités'),4613:('suite','Compteurs à compléter, passage de 3 999 à 4 000 et de 9 999 à 10 000'),4614:('livres','Inventaire de livres représenté par groupes de mille, cent, dix et unités'),4615:('cartes','Quatre cartes chiffres 0, 2, 5, 8 à employer une fois chacune'),4616:('corriger','Boulier de l’écriture proposée par Lina à confronter aux mots entendus')}
 for oid,(stem,desc) in descriptions.items():C['exercices'][str(oid)]={str(j):{'fichier':stem+suf+'.png','alt':desc+(' ; réponses complétées en vert.' if j==2 else ' ; aucune réponse supplémentaire écrite.')} for j,suf in [(1,'_enonce'),(2,'_corrige')]}
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
