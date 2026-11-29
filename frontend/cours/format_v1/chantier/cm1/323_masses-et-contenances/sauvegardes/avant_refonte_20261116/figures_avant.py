from pathlib import Path
import json
B='otNavy';G='otGreenDark';FIGURES={}
def node(x,y,t,c=B):return rf'\node[text={c}] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,xx,yy,c=B,opts=''):return rf'\draw[{c},line width=.85pt{","+opts if opts else ""}] ({x:.6f},{y:.6f})--({xx:.6f},{yy:.6f});'
def box(x,y,w,h,c=B,fill=True):return rf'\draw[{c}{",fill="+c+"!9" if fill else ""},line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def frise(mass=True):
 labels=['kg','hg','dag','g','dg','cg','mg'] if mass else ['hL','daL','L','dL','cL','mL'];L=[node(2.4,2.4,'Les unités de masse' if mass else 'Les unités de contenance')]
 for j,label in enumerate(labels):
  row,col=divmod(j,4 if mass else 3);x=col*1.6;y=1-row*2
  L.append(node(x,y,label))
  if col>0:L += [line(x-1.2,y,x-.4,y,opts='->'),node(x-.8,y+.6,r'$\times10$')]
 L += [line((4.8 if mass else 3.2),.6,(4.8 if mass else 3.2),0),line((4.8 if mass else 3.2),0,0,0),line(0,0,0,-.6,opts='->'),node(2,.35,r'$\times10$')]
 if mass:L += [node(2.4,-2.2,'À part : 1 t = 1 000 kg')]
 return pic(L)
def types(corr=False):
 L=[box(0,2,4.8,.85),node(2.4,2.425,'Balance : masse'),box(0,0,4.8,.85),node(2.4,.425,'Récipient : contenance')]
 if corr:L += [node(2.4,-1,'Cuillère : mL ; verre : cL',G),node(2.4,-1.7,'Arrosoir : L ; citerne : hL',G)]
 return pic(L)
def balance(corr=False,course=False):
 vals=[100,50,20] if course else [500,200,20];L=[node(3.2,3,'Plateaux en équilibre'),line(0,1.8,6.4,1.8),line(3.2,1.8,3.2,-.45),line(2.5,-.45,3.9,-.45)]
 for a,b in [(0,2.4),(4,6.4)]:
  L += [line(a,1.8,a,.7),line(b,1.8,b,.7),line(a,.7,b,.7)]
 L += [box(.6,.75,1.2,.8),node(1.2,1.15,'Sac')]
 for j,v in enumerate(vals):L += [box(4.05+j*.8,.75,.7,.9),node(4.4+j*.8,1.2,rf'\shortstack{{{v}\\g}}')]
 if corr:L += [node(3.2,-1.3,('Sac : '+str(sum(vals))+' g'),G)]
 return pic(L)
def vessel(x,y,w,h,fill,c=B):
 return [box(x+.04,y+.04,w-.08,fill-.04,c),line(x,y+h,x,y),line(x,y,x+w,y),line(x+w,y,x+w,y+h)]
def transfer(corr=False,course=False):
 if course:
  L=[node(2.5,3.7,'Verser tout A dans B, sans perte')]
  L += vessel(0,0,1.3,2.5,2.5)+vessel(3.5,0,1.7,3,1.3*2.5/1.7)
  L += [node(.65,-.5,'A plein'),node(4.35,-.5,'B non plein'),line(1.8,1.5,3,1.5,opts='->'),node(2.5,-1.4,'B a une plus grande contenance',G)]
 else:
  L=[node(2.4,5.3,'Deux essais indépendants, sans échelle')]
  L += vessel(0,2.5,1.3,1.9,1.9)+vessel(3.3,2.5,1.3,1.5,1.5)
  L += [node(.65,4.8,'A plein'),node(3.95,4.5,'B : 200 mL'),line(1.7,3.3,2.8,3.3,opts='->'),node(2.3,1.7,'Après : 50 mL restent dans A'),node(2.3,.65,'Autre essai : A plein vers C')]
  L += vessel(1.5,-2.2,1.6,2.1,1.3)+[node(2.3,-2.7,'C non plein')]
  if corr:L += [node(2.3,-3.5,'A : 250 mL ; C : plus de 250 mL',G),node(2.3,-4.2,'Contenances : B < A < C',G)]
 return pic(L)
def quarter(corr=False):
 L=[node(2.6,1.3,'Un kilogramme en quatre parts égales')]
 for j in range(4):L += [box(j*1.3,0,1.3,.75,G if corr else B),node(j*1.3+.65,.375,'250 g' if corr else '?',G if corr else B)]
 if corr:L += [node(2.6,-.9,'4 fois 250 g = 1 000 g',G)]
 return pic(L)
def tags(corr=False):
 L=[node(2.4,3.7,'Les étiquettes des récipients')]
 for j,(a,b) in enumerate([('A : 65 cL','A : 65 cL'),('B : 0,8 L','B : 80 cL'),('C : 700 mL','C : 70 cL'),('D : 9 dL','D : 90 cL')]):
  y=2.5-j*1.05;L += [box(0,y,4.8,.7,G if corr else B),node(2.4,y+.35,b if corr else a,G if corr else B)]
 if corr:L += [node(2.4,-1.6,'A < C < B < D',G)]
 return pic(L)
def jug(corr=False,course=False):
 level=300 if course else 350;L=[node(1.8,6.2,'Lire les graduations en mL')]
 L += vessel(0,0,2.4,5.5,level/100)
 for value in range(0,501,50):
  y=value/100;L.append(line(1.95,y,2.4,y))
  if value in [0,100,200,400,500]:L.append(node(3.1,y,str(value)))
 if corr:L += [line(0,level/100,2.4,level/100,G),node(3.4,level/100,str(level)+' mL',G)]
 return pic(L)
def charge(corr=False):
 L=[node(2.8,4.6,'Charge maximale : 350 kg')]
 for j in range(4):L += [box(j*1.5,2.5,1.15,.85),node(j*1.5+.575,2.925,'72 kg')]
 L += [node(2.8,1.7,'Quatre caisses'),box(1.1,0,3.4,.85),node(2.8,.425,'Colis : 65 kg')]
 if corr:L += [node(2.8,-1,'Total : 353 kg',G),node(2.8,-1.75,'Retirer 3 kg : total 350 kg',G)]
 return pic(L)
def tare(corr=False):
 L=[node(2.4,3,'Bol vide'),box(0,1.9,4.8,.7),node(2.4,2.25,'180 g'),node(2.4,1.1,'Bol et préparation'),box(0,0,4.8,.7),node(2.4,.35,'1,05 kg')]
 if corr:L += [node(2.4,-1,'Préparation seule : 870 g',G),node(2.4,-1.75,'Après ajout : 1 100 g',G),node(2.4,-2.5,'Bol compris : 1 280 g',G)]
 return pic(L)
def bottles(corr=False,course=False):
 if course:
  n,each,total=6,20,120;L=[node(2.7,3.2,'120 cL à partager en pots de 20 cL')]
 elif corr:
  n,each,total=5,40,230;L=[node(2.7,3.2,'Stock : 230 cL')]
 else:
  return pic([node(2.2,3.3,'Stock : 2,3 L'),box(0,2,4.4,.7),node(2.2,2.35,'Quantité à répartir'),box(1.7,0,1,1.2),node(2.2,-.55,'Une bouteille : 40 cL')])
 for j in range(n):L += [box(j*1.05,.3,.7,1.3,G),node(j*1.05+.35,-.25,str(each)+' cL',G)]
 L += [node(2.7,-1.2,'6 pots pleins : 120 cL' if course else '5 bouteilles : 200 cL',G)]
 if not course:L.append(node(2.7,-1.9,'Reste : 30 cL',G))
 return pic(L)
def cistern(corr=False):
 L=[node(2.7,1.55,'Stock : 120 L' if corr else 'Stock : 1,2 hL',G if corr else B)]
 parts=[(0,2.7,'60 L' if corr else r'$8\times7{,}5$ L'),(2.7,1.125,'25 L'),(3.825,1.575,'35 L' if corr else '?')]
 for x,w,t in parts:
  c=G if corr and x!=2.7 else B;L += [box(x,0,w,.8,c),node(x+w/2,.4,t,c)]
 if corr:L += [node(2.7,-1,'60 L + 25 L + 35 L = 120 L',G)]
 return pic(L)
FIGURES={'cours_masses':frise(),'cours_balance':balance(True,True),'cours_contenances':frise(False),'cours_transvaser':transfer(True,True),'cours_verre':jug(True,True),'cours_partage':bottles(True,True),'fiche_balance':balance(True,True)}
for stem,fun in [('unites',types),('balance',balance),('transvaser',transfer),('masses',quarter),('contenances',tags),('verre',jug),('charge',charge),('preparation',tare),('bouteilles',bottles),('citerne',cistern)]:
 for corr in [False,True]:FIGURES[stem+('_corrige' if corr else '_enonce')]=fun(corr)
if __name__=='__main__':
 C={'cours':{'324':{}},'fiches':{'262':{}},'exercices':{}}
 course={'cours_masses':'Unités de masse du kilogramme au milligramme, échanges par dix ; relation séparée entre tonne et kilogramme.','cours_balance':'Balance en équilibre : sac à gauche, masses marquées 100 g, 50 g et 20 g à droite ; masse du sac 170 g en vert.','cours_contenances':'Unités de contenance de l’hectolitre au millilitre avec les échanges par dix entre unités voisines.','cours_transvaser':'On verse tout A plein dans B qui garde de la place : B a une plus grande contenance, conclusion en vert.','cours_verre':'Récipient gradué par intervalles de 50 mL, niveau 300 mL complété en vert.','cours_partage':'Six pots de 20 cL représentés en vert pour partager 120 cL sans reste.'}
 for j,k in enumerate(course,1):C['cours']['324'][str(j)]={'fichier':k+'.png','alt':course[k]}
 C['fiches']['262']['1']={'fichier':'fiche_balance.png','alt':course['cours_balance']}
 ds={'unites':'Deux grandeurs distinguées : une balance pour la masse et un récipient pour la contenance.','balance':'Balance en équilibre entre un sac et des masses de 500 g, 200 g et 20 g, sans masse du sac indiquée.','transvaser':'Deux essais de transvasement, sans échelle : B contient 200 mL, il reste 50 mL dans A ; C reçoit tout A sans être plein.','masses':'Un kilogramme partagé en quatre parts égales, avec la masse de chaque part à trouver.','contenances':'Étiquettes des contenances : A 65 cL, B 0,8 L, C 700 mL et D 9 dL.','verre':'Récipient gradué au millilitre : graduations régulièrement espacées et niveau à lire entre 200 et 400 mL.','charge':'Quatre caisses de 72 kg et un colis de 65 kg, avec une charge maximale de 350 kg.','preparation':'Deux pesées distinctes : bol vide 180 g ; bol avec préparation 1,05 kg.','bouteilles':'Stock de 2,3 litres à répartir et une bouteille de contenance 40 centilitres, sans réponse.','citerne':'Stock de 1,2 hL partagé entre huit arrosoirs de 7,5 L, un prélèvement de 25 L et le reste inconnu.'}
 rs={'unites':'Exemples de contenances en vert : cuillère en mL, verre en cL, arrosoir en L et citerne en hL.','balance':'Balance complétée en vert : le sac a une masse de 720 g, égale à 500 + 200 + 20 g.','transvaser':'Résultats ajoutés en vert : A 250 mL, C plus de 250 mL, ordre croissant des contenances B, A, C.','masses':'Quatre quarts de kilogramme de 250 g chacun, complétés en vert ; total 1 000 g.','contenances':'Étiquettes converties en vert : A 65 cL, B 80 cL, C 70 cL, D 90 cL ; ordre A, C, B, D.','verre':'Niveau repéré en vert sur le récipient : 350 mL.','charge':'Total de 353 kg ajouté en vert, puis charge autorisée de 350 kg après retrait de 3 kg.','preparation':'Résultats verts : préparation initiale 870 g, après ajout 1 100 g, avec le bol 1 280 g.','bouteilles':'Cinq bouteilles de 40 cL en vert, 200 cL utilisés et 30 cL restants sur le stock de 230 cL.','citerne':'Bande proportionnelle complétée en vert : stock 120 L, premier prélèvement 60 L, second 25 L, reste 35 L.'}
 for id,stem in {4452:'unites',4454:'balance',4453:'transvaser',4457:'masses',4458:'contenances',4460:'verre',4466:'charge',4464:'preparation',4465:'bouteilles',4463:'citerne'}.items():C['exercices'][str(id)]={str(j):{'fichier':stem+suf+'.png','alt':ds[stem] if j==1 else rs[stem]} for j,suf in [(1,'_enonce'),(2,'_corrige')]}
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
