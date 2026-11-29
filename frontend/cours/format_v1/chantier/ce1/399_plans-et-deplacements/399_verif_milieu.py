# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json,math,importlib.util
_liens=json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel,_logique in _liens.items():EXOS=re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique,EXOS,flags=re.M)
TOUT=COURS+FICHE+EXOS
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
IDS=['5218','5219','5220','5223','5221','5222','5225','5224','5226','nouveau-1']
ANSWER=[['Vers le haut.','2 cases.','Non.','Vers la droite du plan.','2 cases au-dessus et 1 à droite du départ.'],['Vus de dessus.','Par exemple la classe, la cour et la cantine.','Avec leur nom ou une légende.','En comparant les voisinages et les directions.','Pour garder un plan simple et lisible.'],['Le repère : la porte.','Réponse selon la pièce : un objet proche de la porte, nommé précisément.','Réponse selon la pièce : un objet éloigné de la porte, nommé précisément.','En utilisant la même porte comme repère.','Oui, cela dépend du repère.'],['Le départ et la direction du regard.','Une instruction de rotation à droite ou à gauche.','Une instruction pour avancer avec le nombre de cases.','Au plus 10 instructions et 3 virages.','En faisant suivre le trajet depuis les mêmes repères.'],['Vers la droite du plan.','Vers le bas du plan.','Non.','Une case vers le bas.','Vers le haut du plan.'],['2 cases au-dessus du départ.','Vers la droite.','Vers le bas.','Sur la même ligne que le départ.','3 cases à droite du départ, en regardant vers le bas.'],['Deux lieux connus, par exemple l’école et sa cour.','Parce que le plan simplifie la photographie.','En alignant les mêmes repères et les mêmes directions.','Leurs positions et leurs voisins.','En montrant les mêmes lieux avec un repère commun.'],['1 case vers le haut, puis 2 vers la droite.','1 case vers le bas, puis 2 vers la gauche.','Au point de départ.','Vers le haut du plan.','4 virages et 4 déplacements.'],['Non.','Son orientation.','Sa direction de départ.','Vers le haut du plan.','Tourner à droite change le regard, sans déplacer le pion.'],['Vers la droite du plan.','2 cases à droite de D.','Vers le haut du plan.','Vers la droite du plan.','3 cases à droite et 1 au-dessus de D, en regardant vers la droite.']]
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'identifiants dans ordre pédagogique')
for k,b in enumerate(blocks):
 en=b.split('Énoncé:')[1].split('Étapes:')[0];et=b.split('Étapes:')[1].split('Solution:')[0]
 a=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S);sol=re.findall(r'^\d+\. (.*)',b.split('Solution:')[1],re.M)
 ok(a==ANSWER[k],IDS[k]+' cinq réponses vérifiées indépendamment');ok(a==sol,IDS[k]+' solutions identiques')
 ok(len(re.findall(r'^\d+\. ',en,re.M))==5,IDS[k]+' cinq questions')
 secs=re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]
 for sec in secs:ok(sec.count('::: etape ')==2 and '::: attention Erreur fréquente' in sec,IDS[k]+' explications complètes')
 ok('[IMAGE_2]' in secs[[5,4,4,5,4,5,4,4,4,5][k]-1],IDS[k]+' image au bon endroit')
 if k in [1,2]:ok('adapter à ton espace réel' in en,IDS[k]+' exemple et espace réel distingués')
 if k==6:ok('ne remplace pas le vrai plan' in en and 'pas forcément été fabriqué' in et,'vrai support et illustration distingués')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'tous anciens identifiants conservés')
ok(not re.findall(r'\$+(.*?)\$+',TOUT,re.S),'aucune formule symbolique non contrôlée')
sp=importlib.util.spec_from_file_location('f399',ICI/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
EXPECTED={
'simple':((1,1),0,[('A',2),('R',0),('A',1)],(2,3,1)),
'droite':((2,3),1,[('R',0),('A',1)],(2,2,2)),
'trois':((1,1),0,[('A',2),('R',0),('A',3),('R',0),('A',2)],(4,1,2)),
'retour':((1,1),0,[('A',1),('R',0),('A',2),('R',0),('A',1),('R',0),('A',2),('R',0)],(1,1,0)),
'noe':((2,2),3,[('R',0)],(2,2,0)),
'neuf':((1,1),1,[('A',2),('L',0),('A',1),('R',0),('A',1)],(4,2,1)),
'libre':((1,1),0,[('A',2),('R',0),('A',2),('R',0),('A',1),('L',0),('A',1)],(4,2,1))}
def simulate(start,d,instructions):
 x,y=start;records=[(x,y,d)];moves=[]
 for op,n in instructions:
  if op=='R':d={0:1,1:2,2:3,3:0}[d]
  elif op=='L':d={0:3,3:2,2:1,1:0}[d]
  else:
   before=(x,y)
   if d==0:y+=n
   elif d==1:x+=n
   elif d==2:y-=n
   else:x-=n
   moves.append((before,(x,y)))
  records.append((x,y,d))
 return records,moves
ok(len(F.FIGURES)==25,'25 figures')
for name,data in F.SPECS.items():
 code=F.FIGURES[name];typ=data['type'];cor=data['cor']
 if typ=='route':
  start,d,ins,end=EXPECTED[data['key']]
  ok((data['start'],data['direction'],data['instructions'])==(start,d,ins),name+' instructions exactes du texte')
  states,moves=simulate(start,d,ins);ok(data['states']==states and data['moves']==moves,name+' simulation indépendante de toutes les étapes')
  ok(states[-1]==end,name+' arrivée et regard indépendants')
  for x,y,df in states:ok(0<=x<=5 and 0<=y<=4 and 0<=df<=3,name+' reste dans quadrillage')
  for k,(op,n) in enumerate(ins):
   old,new=states[k:k+2]
   if op!='A':ok(old[:2]==new[:2],name+' pivot sans déplacement')
   else:egal(abs(new[0]-old[0])+abs(new[1]-old[1]),n,0,name+' nombre exact de passages')
  ok(len(ins)<=15 and sum(op!='A' for op,n in ins)<=4,name+' limites CE1')
  if data['key']=='libre':ok(len(ins)<=10 and sum(op!='A' for op,n in ins)<=3,name+' contraintes exercice dix et trois')
  if cor:
   for p,q in moves:ok(F.xy(p)+'--'+F.xy(q) in code,name+' segments réellement tracés')
   x,y,df=states[-1];vectors=[(0,.36),(.36,0),(0,-.36),(-.36,0)];dx,dy=vectors[df]
   ok(F.xy((x,y))+'--'+F.xy((x+dx,y+dy)) in code,name+' flèche finale dans bon sens')
  else:ok('otGreenDark' not in code and 'circle (.12)' not in code,name+' aucun trajet ni arrivée révélés')
 elif typ=='turns':
  ok([(r['before'],r['after']) for r in data['rows']]==[(0,1),(1,2),(2,3),(3,0)],name+' quatre quarts de tour corrects')
  for row in data['rows']:
   ok(F.arrow(row['p'],row['before'],F.B) in code,name+' avant effectivement tracé');ok(F.arrow(row['q'],row['after'],F.G) in code,name+' après effectivement tracé')
 elif typ=='plan':
  z=data['zones'];ok(z=={'classe':(-2,1.7,2.8,1.6),'cour':(1.6,0,2.4,5),'cantine':(-2,-1.7,2.8,1.6)},name+' dispositions de exemple')
  for key,(x,y,w,h) in z.items():
   ok(f'({x-w/2},{y-h/2}) rectangle ({x+w/2},{y+h/2})' in code,name+' zone réellement dessinée')
  ok(z['classe'][0]==z['cantine'][0]<z['cour'][0] and z['classe'][1]>z['cantine'][1],name+' voisinages cohérents')
  if not cor:ok(all(s not in code for s in ['Classe','Cour','Cantine']),name+' noms laissés à proposer')
 elif typ=='room':
  ok(data['door']==(0,0) and data['chair']==(1,1) and data['table']==(4,4),name+' positions partagées')
  egal(sum(v*v for v in data['chair']),2,0,name+' distance chaise au carré');egal(sum(v*v for v in data['table']),32,0,name+' distance table au carré')
  ok(sum(v*v for v in data['chair'])<sum(v*v for v in data['table']),name+' chaise plus proche que table de porte')
  egal(5-data['table'][1],1,0,name+' table proche du mur du haut')
  if not cor:ok('Près' not in code and 'Loin' not in code,name+' relations à observer')
 elif typ=='supports':
  items=data['items'];left=items[:2];right=items[2:]
  for a,b in zip(left,right):
   egal(b['point'][0]-a['point'][0]-4.4,0,8,name+' même disposition translatée');egal(b['point'][1]-a['point'][1],0,8,name+' même orientation')
  ok('vrai plan et une vraie photo' in code,name+' illustration annoncée')
 else:ok(False,name+' type reconnu')
 if cor:ok(F.G in code,name+' compléments verts')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche complète')
ok('quinze instructions, dont quatre virages' in COURS,'limite programme officiel')
egal(len(EXPECTED['simple'][2]),3,0,'cours exemple trois instructions')
egal(len(EXPECTED['trois'][2]),5,0,'cours exemple cinq instructions')
egal(len(EXPECTED['retour'][2]),8,0,'cours retour huit instructions')
egal(sum(op!='A' for op,n in EXPECTED['retour'][2]),4,0,'cours quatre virages')
egal(sum(op=='A' for op,n in EXPECTED['retour'][2]),4,0,'cours quatre avancées')
