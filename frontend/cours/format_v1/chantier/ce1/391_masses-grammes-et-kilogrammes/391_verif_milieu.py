# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f391',ICI/'figures/figures.py')
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
IDS=['5146','5147','5148','5149','5150','5151','5152','5153','5154','nouveau-1']
ANSWER=[['Les masses des deux plateaux sont égales.','500 g, 200 g et 20 g.','700 g.','720 g.','280 g.'],['1 000 g.','Non.','Oui.','10 sachets.','Les dix contenus doivent équilibrer 1 kg, avec les récipients compensés.'],['1 kg.','1 000 g.','80 g.','80 g, puis 500 g, puis 750 g, puis 1 kg.','250 g.'],['20 g.','20 kg représentent une masse beaucoup trop grande.','Une balance.','Le gramme (g).','En retirant la masse du récipient ou en faisant la tare.'],['Elle augmente.','600 g.','650 g.','Oui.','400 g.'],['1 000 g.','200 g.','Oui.','Non.','On doit obtenir l’équilibre.'],['850 g.','750 g.','680 g.','675 g.','On retrouve bien 850 g.'],['Non.','Les soupeser.','Une balance.','L’objet le plus lourd.','Les deux objets ont la même masse.'],['Le nom de l’objet, le nombre et l’unité.','1 000 g.','A, puis B, puis C.','170 g.','En vérifiant le zéro et en pesant à nouveau.'],['400 g.','600 g.','400 g.',r'$600+400=1\,000$ g de graines.','Faire la tare avec le bol vide, puis ajouter les graines.']]
for numbers,total in [([200,100,50],350),([500,200,20],720),([720,280],1000),([750,250],1000),([400,250],650),([800,200],1000),([800,20],820),([175,675],850),([80,170],250),([50,400],450),([400,200,400],1000)]:egal(sum(numbers),total,0,'somme indépendante des masses')
for whole,part,rest in [(1000,720,280),(1000,750,250),(650,250,400),(1000,800,200),(850,100,750),(750,70,680),(680,5,675),(850,175,675),(250,80,170),(450,50,400),(1000,600,400)]:egal(whole-part,rest,0,'retrait ou complément indépendant')
egal(10*100,1000,0,'dix contenus de cent grammes')
ok(sorted([750,1000,80,500])==[80,500,750,1000],'ordre des quatre masses')
ok(100<1000 and 650<1000 and 820<1000,'comparaisons indépendantes')

def algebra(formule):
 f=formule.replace(r'\,','')
 f=re.sub(r'(\d+)\\\s*\\text\{(kg|g)\}',lambda m:'('+m[1]+'*'+str({'g':1,'kg':1000}[m[2]])+')',f)
 return re.sub(r'\s','',f.replace(r'\times','*'))
relations=0
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=algebra(formule);ok(re.fullmatch(r'[\d+*()/=.-]+',f) is not None,'formule reconnue '+f)
 for left,right in zip(f.split('='),f.split('=')[1:]):
  ok(S.simplify(S.sympify(left)-S.sympify(right))==0,'égalité imprimée avec unités '+f);relations+=1
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités imprimées recalculées')
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'ordre et identifiants conservés')
for k,block in enumerate(blocks):
 ident=IDS[k];en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 answers=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S);sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 ok(len(answers)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(answers==ANSWER[k],ident+' réponses contrôlées indépendamment')
 ok(answers==sol,ident+' résultats identiques aux solutions')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 imageq=[4,4,4,5,3,2,4,5,3,1][k]
 ok('[IMAGE_2]' in re.split(r'^## Question \d+ : ',et,flags=re.M)[imageq],ident+' image à la bonne question')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'neuf identifiants existants conservés')
ok('sans les emballages' in blocks[1] and 'récipients compensés' in blocks[1],'masse nette et vérification des dix contenus')
ok(len(F.FIGURES)==25,'vingt-cinq figures')
for name,data in F.SPECS.items():
 code=F.FIGURES[name];kind=data['kind']
 if kind=='balance':
  expected=[500,200,20] if name.startswith('ex1_') else [200,100,50]
  ok(data['weights']==expected,name+' masses marquées du texte')
  egal(sum(data['weights']),data['total'],0,name+' total sur balance')
  ok(data['arms']==[2.4,2.4] and data['levels'][0]==data['levels'][1],name+' bras égaux et équilibre horizontal')
  if not data['cor']:ok('Boîte : ? g' in code and f"{data['total']} g" not in code,name+' masse cherchée masquée')
 elif kind=='kg':
  egal(data['kg']*1000,data['grams'],0,name+' relation kg g')
 elif kind=='groups':
  ok((data['count'],data['unit'],data['total'])==(10,100,1000),name+' données des sachets')
  egal(data['count']*data['unit'],data['total'],0,name+' reconstitution kilogramme')
  ok(code.count('{100 g}')==10,name+' dix contenus dessinés')
  if not data['cor']:ok('10 ×' not in code,name+' réponse non écrite')
 elif kind=='rank':
  expected=[80,250,1000] if name.startswith('ex9_') else [750,1000,80,500]
  ok(data['values']==expected,name+' relevé du texte')
  ok([data['values'][i] for i in data['order']]==sorted(expected),name+' ordre croissant calculé')
  if not data['cor']:ok('Ordre à rechercher' in code and 'Du plus léger' not in code,name+' ordre masqué')
 elif kind=='parts':
  expected=(400,250,'add') if name.startswith('ex5_') else (850,175,'subtract')
  ok((data['a'],data['b'],data['action'])==expected,name+' données des parties')
  egal(data['first']+data['second'],data['total'],0,name+' reconstitution masse totale')
  egal(data['X']-data['W']*data['first']/data['total'],0,8,name+' proportions des masses')
  if not data['cor']:ok(('Total : ? g' if data['action']=='add' else '? g') in code,name+' réponse masquée')
 elif kind=='complement':
  ok((data['have'],data['target'],data['missing'])==(800,1000,200),name+' données du complément')
  egal(data['have']+data['missing'],data['target'],0,name+' total un kilogramme')
  egal(data['X']-data['W']*.8,0,8,name+' proportion huit cents sur mille')
  if not data['cor']:ok('? g' in code and '200 g' not in code,name+' complément masqué')
 elif kind=='tare':
  ok(data['initial']==0,name+' tare à zéro avant gomme')
  if not data['cor']:ok('Tare avant' not in code,name+' préparation recherchée')
 elif kind=='sizes':
  ok(data['mass_known']==False and 'masses non données' in code,name+' aucune pesée inventée')
 elif kind=='bowl':
  ok((data['empty'],data['full'],data['content'])==(50,450,400),name+' données du bol')
  egal(data['full']-data['empty'],data['content'],0,name+' masse nette')
  if not data['cor']:ok('Graines seules : ? g' in code and '400 g' not in code,name+' contenu masqué')
 else:ok(False,name+' type inconnu')
 if data['cor']:ok(F.G in code,name+' correction en vert')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet et quatre figures')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche conforme')
