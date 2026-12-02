from pathlib import Path
import json,math
B='otNavy';G='otGreenDark'
def n(x,y,t,c=B,size=16):return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def rect(x,y,w,h,c=B):
 fill='white' if '!' in c else c+'!3'
 return rf'\draw[{c},fill={fill},line width=.8pt,rounded corners=2pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def dot(x,y,c=B,empty=False):return rf'\draw[{c},fill={"white" if empty else c+"!15"},line width=.8pt] ({x:.6f},{y:.6f}) circle (.080000);'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def dots(total,x=0,y=0,cols=10,c=B):return [dot(x+(i%cols)*.35,y-(i//cols)*.35,c) for i in range(total)]
def collection(total,caption,parts=None):
 cols=min(10,total);w=(cols-1)*.35;bottom=-((total-1)//cols)*.35
 L=[n(w/2,1.3,caption,B,16)]+dots(total,cols=cols)
 if parts:
  yy=bottom-1.45
  for i in range(parts):
   x=(i%2)*2.15-.4;y=yy-(i//2)*1.5
   L += [rect(x,y-.5,1.6,.8),n(x+.8,y+.65,f'Part {i+1}',B,13),n(x+.8,y-.1,'?',B,18)]
 return pic(L)
def share(total,parts,caption):
 q,r=divmod(total,parts);cols=min(5,max(q,1));rows=max(1,math.ceil(q/cols));h=max(1.3,.35*(rows-1)+.8);w=max(2.1,.35*(cols-1)+.8);step=w+.65
 L=[n(step/2+w/2,1.75,caption,B,16)]
 for i in range(parts):
  x=(i%2)*step;y=-(i//2)*(h+1.8)
  L += [rect(x,y-h,w,h,G),n(x+w/2,y+.42,f'Part {i+1}',B,13)]
  L += dots(q,x+.4,y-.4,cols,G)
  L += [n(x+w/2,y-h-.45,str(q),G,18)]
 low=-((parts-1)//2)*(h+1.8)-h-1.5
 if r:L += [n(1.2,low+.35,'Reste',B,14)]+dots(r,2.2,low+.35,min(10,r),G)
 L += [n(step/2+w/2,low-1,f'{parts} parts de {q}'+(f' ; reste {r}' if r else ' ; aucun reste'),G,16)]
 return pic(L)
def groups(total,size,caption,corr=True,proposal=None,bracelet=False):
 q,r=divmod(total,size) if proposal is None else proposal
 assert q*size+r==total
 cols_groups=3 if not bracelet else 4;ww=1.7 if not bracelet else 1.25;hh=1.25;dx=ww+.5;dy=2.05
 L=[n((cols_groups*dx-.5)/2,1.6,caption,B,16)]
 for j in range(q):
  x=(j%cols_groups)*dx;y=-(j//cols_groups)*dy;c=G if corr else B
  if bracelet:
   cx=x+ww/2;cy=y-.62
   L += [rf'\draw[{c},line width=.7pt] ({cx:.6f},{cy:.6f}) circle (.430000);']
   for i in range(size):
    angle=2*math.pi*i/size;L += [dot(cx+.43*math.cos(angle),cy+.43*math.sin(angle),c)]
  else:
   L += [rect(x,y-hh,ww,hh,c)]+dots(size,x+.3,y-.3,min(4,size),c)
 low=-((q-1)//cols_groups)*dy-hh-1.3 if q else -1.5
 if r:L += [n(.5,low,'À côté',B,14)]+dots(r,1.55,low,min(8,r),G if corr else B)
 text=f'{q} groupes ; reste {r}' if proposal is not None else f'{q} groupes complets'+(f' ; reste {r}' if r else ' ; aucun reste')
 L += [n((cols_groups*dx-.5)/2,low-1.2,text,G if corr else B,16)]
 return pic(L)
def pages():
 L=[n(2.8,1.5,'35 photos, 8 places par page',B,16)]
 for j in range(5):
  x=(j%2)*3.25;y=-(j//2)*2.6
  L += [rect(x,y-1.55,2.55,1.55,G)]
  used=8 if j<4 else 3
  for i in range(8):
   xx=x+.35+(i%4)*.6;yy=y-.4-(i//4)*.65
   L += [rect(xx-.18,yy-.18,.36,.36,G if i<used else B+'!35')]
   if i<used:L += [n(xx,yy,'•',G,12)]
  L += [n(x+1.275,y-2,str(used)+' photos',G,14)]
 L += [n(2.8,-8.1,'4 pages pleines + 1 page = 5 pages',G,16)]
 return pic(L)
def coin(x,y,value,c=B):
 return [rf'\draw[{c},fill={c}!5,line width=.8pt] ({x:.6f},{y:.6f}) circle (.460000);',n(x,y,value,c,12 if value=='20 c' else 14)]
def money(corr=False):
 L=[n(2.4,1.5,'9,60 euros pour 3 enfants',B,16)]
 if corr:
  for j in range(3):
   y=-j*2
   L += [rect(0,y-.65,4.5,1.3,G)]
   for i in range(3):L += coin(.65+i*1.05,y,'1 €')
   L += coin(3.8,y,'20 c')+[n(6,y,'3,20 €',G,18)]
  L += [n(3,-6,'3 parts de 320 centimes',G,16)]
 else:
  for j in range(9):L += coin((j%3)*1.15,-(j//3)*1.15,'1 €')
  for j in range(3):L += coin(j*1.15,-3.7,'20 c')
  L += [n(1.15,-5.05,'Part de chacun : ?',B,16)]
 return pic(L)

FIGURES={'cours_partage':share(24,4,'24 jetons pour 4 enfants'),'cours_groupes':groups(24,6,'24 jetons, 6 dans chaque groupe'),'cours_zero':share(0,6,'0 jeton pour 6 enfants'),'cours_reste':groups(38,6,'38 jetons, groupes de 6'),'fiche_partage':share(24,4,'24 jetons en 4 parts égales')}
FIGURES['ex4725_enonce']=collection(48,'48 cartes ; produit connu : 8 fois 6')
FIGURES['ex4725_corrige']=share(48,6,'48 cartes pour 6 enfants')
FIGURES['ex4725_groupes']=groups(48,6,'48 cartes, 6 par paquet')
FIGURES['ex4726_enonce']=collection(35,'35 objets à grouper par 5')
FIGURES['ex4726_corrige']=groups(35,5,'35 objets, groupes de 5')
FIGURES['ex4727_enonce']=collection(60,'60 images pour 4 enfants',4)
FIGURES['ex4727_corrige']=share(60,4,'60 images pour 4 enfants')
FIGURES['ex4728_enonce']=collection(42,'42 crayons ; 6 par boîte')
FIGURES['ex4728_corrige']=groups(42,6,'42 crayons, 6 par boîte')
FIGURES['ex4729_enonce']=collection(29,'29 jetons pour 4 enfants',4)
FIGURES['ex4729_corrige']=share(29,4,'29 jetons pour 4 enfants')
FIGURES['ex4729_completer']=share(32,4,'32 jetons après l’ajout de 3')
FIGURES['ex4730_enonce']=collection(35,'35 photos ; 8 places par page')
FIGURES['ex4730_corrige']=pages()
FIGURES['ex4731_enonce']=collection(53,'53 perles ; 6 par bracelet')
FIGURES['ex4731_corrige']=groups(53,6,'53 perles, bracelets de 6',bracelet=True)
FIGURES['ex4732_enonce']=money()
FIGURES['ex4732_corrige']=money(True)
FIGURES['ex4733_enonce']=groups(37,5,'Proposition de Lina : 37 objets',False,(6,7))
FIGURES['ex4733_corrige']=groups(37,5,'Groupement terminé : 37 objets')
M={'cours':{'347':{}},'fiches':{'285':{}},'exercices':{}}
for j,(key,alt) in enumerate([
 ('cours_partage','Vingt-quatre jetons réellement distribués en quatre parts de six, quantités et cadres complétés en vert.'),
 ('cours_groupes','Vingt-quatre jetons réellement répartis en quatre groupes de six ; quatre groupes complets en vert.'),
 ('cours_zero','Six cadres de partage pour zéro jeton, aucune quantité dessinée ; chaque part vaut zéro, aucun reste.'),
 ('cours_reste','Trente-huit jetons : six groupes de six et deux jetons restants, complétés en vert.')],1):M['cours']['347'][str(j)]={'fichier':key+'.png','alt':alt}
M['fiches']['285']['1']={'fichier':'fiche_partage.png','alt':'Vingt-quatre jetons en quatre parts égales de six, résultat du partage en vert.'}
initial={4725:'Quarante-huit cartes représentées par quarante-huit points, produit huit fois six donné ; distribution à chercher.',4726:'Trente-cinq points non entourés, groupes de cinq à former ; nombre de groupes à chercher.',4727:'Soixante points pour soixante images, quatre cadres vides de parts égales ; quantités à chercher.',4728:'Quarante-deux points pour les crayons, six crayons par boîte ; boîtes à former.',4729:'Vingt-neuf jetons non répartis et quatre cadres de parts vides ; quantité par enfant et reste à chercher.',4730:'Trente-cinq points pour les photos, huit emplacements par page ; nombre de pages à chercher.',4731:'Cinquante-trois perles non regroupées, six par bracelet ; nombre de bracelets et reste à chercher.',4732:'Neuf pièces de un euro et trois de vingt centimes, soit la somme donnée de 9,60 euros ; trois parts à chercher.',4733:'Proposition de Lina : six cadres de cinq objets et sept objets à côté, tout en bleu ; groupement à vérifier.'}
final={4725:'Six parts de huit cartes, les quarante-huit cartes réellement dessinées et les quantités complétées en vert.',4726:'Sept groupes réels de cinq objets, trente-cinq objets regroupés en vert, aucun reste.',4727:'Quatre parts de quinze images, soixante images réellement réparties, quantités en vert.',4728:'Sept boîtes de six crayons, quarante-deux crayons réellement dessinés, aucun reste.',4729:'Quatre parts de sept jetons et un jeton restant, vingt-neuf jetons réellement dessinés en vert.',4730:'Quatre pages de huit photos et une de trois ; trente-cinq photos représentées, cinq places vides sur la dernière page.',4731:'Huit bracelets complets de six perles et cinq perles restantes ; cinquante-trois perles réellement dessinées.',4732:'Trois parts composées chacune de trois pièces de un euro et une de vingt centimes ; 3,20 euros par part en vert.',4733:'Sept groupes de cinq objets et deux objets restants, trente-sept objets réellement dessinés, groupement terminé en vert.'}
for oid in range(4725,4734):M['exercices'][str(oid)]={'1':{'fichier':f'ex{oid}_enonce.png','alt':initial[oid]},'2':{'fichier':f'ex{oid}_corrige.png','alt':final[oid]}}
M['exercices']['4725']['3']={'fichier':'ex4725_groupes.png','alt':'Huit paquets de six cartes, quarante-huit cartes réellement groupées ; le résultat compte des paquets, en vert.'}
M['exercices']['4729']['3']={'fichier':'ex4729_completer.png','alt':'Après trois jetons ajoutés, trente-deux jetons répartis en quatre parts de huit ; aucun jeton restant, en vert.'}
if __name__=='__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2),encoding='utf-8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
def parts_bar(total, k, titre, unite):
    """Barre d'un total partagé en k parts égales (corrigé vert)."""
    q = total // k; w = 7.0 / k
    L = [n(3.5, 1.3, titre, B, 15)]
    for i in range(k):
        L += [rect(i * w, 0, w - .06, .8, G), n(i * w + (w - .06) / 2, .4, f'{q} {unite}', G, 13)]
    L += [n(3.5, -.7, f'{k} parts égales de {q} {unite}', G, 15)]
    return pic(L)


def parts_inegales(parts, juste):
    total = sum(parts); u = 7.0 / total
    L = [n(3.5, 1.35, f'Deux partages de {total} images', B, 15), n(-1.2, .4, 'Proposé', B, 13), n(-1.2, -.9, 'Équitable', G, 13)]
    x = 0
    for p in parts:
        L += [rect(x, 0, p * u - .06, .8, B), n(x + (p * u - .06) / 2, .4, str(p), B, 14)]
        x += p * u
    for i in range(len(parts)):
        L += [rect(i * juste * u, -1.3, juste * u - .06, .8, G), n(i * juste * u + (juste * u - .06) / 2, -.9, str(juste), G, 14)]
    L += [n(3.5, -2.1, 'même total, mais seules les parts du bas sont égales', G, 13)]
    return pic(L)


FIGURES['cours_rangement'] = groups(30, 8, '30 objets, boîtes de 8')
FIGURES['cours_argent'] = parts_bar(1200, 3, '12 € partagés entre 3 enfants : 1 200 centimes', 'c')
FIGURES['cours_probleme_billes'] = share(45, 5, '45 billes pour 5 enfants')
FIGURES['cours_oeufs'] = groups(50, 7, '50 œufs, boîtes de 7')
FIGURES['fiche_groupes'] = groups(24, 6, '24 jetons, 6 dans chaque groupe')
FIGURES['fiche_reste'] = groups(38, 6, '38 jetons, 6 dans chaque groupe')
FIGURES['ex4725_q4_corrige'] = groups(48, 8, '48 cartes, 8 par paquet')
FIGURES['ex4726_q3_corrige'] = share(0, 5, '0 objet pour 5 enfants')
FIGURES['ex4726_q4_corrige'] = groups(54, 6, '54 objets, groupes de 6')
FIGURES['ex4727_q3_corrige'] = parts_inegales([12, 16, 16, 16], 15)
FIGURES['ex4727_q4_corrige'] = share(60, 5, '60 images pour 5 enfants')
FIGURES['ex4728_q3_corrige'] = groups(42, 7, '42 crayons, 7 par boîte')
FIGURES['ex4728_q4_corrige'] = groups(42, 5, '42 crayons, 5 par boîte')
FIGURES['ex4729_q4_corrige'] = share(29, 5, '29 jetons pour 5 enfants')
FIGURES['ex4730_q1_corrige'] = groups(35, 8, '35 photos, 8 par page')
FIGURES['ex4730_q4_corrige'] = groups(46, 8, '46 photos, 8 par page')
FIGURES['ex4731_q3_corrige'] = groups(54, 6, '54 perles, bracelets de 6', bracelet=True)
FIGURES['ex4731_q4_corrige'] = groups(53, 9, '53 perles, colliers de 9')
FIGURES['ex4732_q4_corrige'] = parts_bar(840, 4, '8,40 € pour 4 enfants : 840 centimes', 'c')
FIGURES['ex4733_q4_corrige'] = groups(44, 6, 'Groupement de Tom : 44 objets')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
