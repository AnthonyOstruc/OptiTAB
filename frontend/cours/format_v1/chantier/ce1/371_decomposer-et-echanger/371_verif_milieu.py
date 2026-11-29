# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
spec=importlib.util.spec_from_file_location('fig371',ICI/'figures/figures.py')
FM=importlib.util.module_from_spec(spec);spec.loader.exec_module(FM)
def val(c,d,u):return 100*c+10*d+u
def dec(n):return [n//100,n//10%10,n%10]

# Les données initiales ne sont pas déduites des réponses rédigées.
INPUTS=[('4966',[4,1,6],416),('4967',[5,12,7],627),('4968',[0,28,0],280),
('4969',[3,0,5],305),('4970',[2,9,14],304),('4971',[5,8,3],583),
('4972',[2,3,6],236),('4973',[4,8,17],497),('4974',[4,7,0],470),('nouveau-1',[1,24,15],355)]
for got,(ident,rep,total) in zip(FM.DATA,INPUTS):
 ok(got['id']==ident and got['rep']==rep,ident+' données des figures = énoncé')
 egal(val(*rep),total,0,ident+' total initial')

# Toutes les décompositions correctes utilisées dans les explications.
REPS={352:[[3,5,2],[2,15,2],[0,35,2],[3,4,12]],438:[[4,3,8]],306:[[3,0,6],[0,30,6]],
17:[[0,0,17],[0,1,7]],26:[[0,0,26],[0,2,6]],46:[[0,3,16],[0,4,6]],
130:[[0,13,0],[1,3,0]],330:[[2,13,0],[3,3,0]],304:[[2,9,14],[2,10,4],[3,0,4]],
416:[[4,1,6],[3,11,6],[0,41,6]],627:[[5,12,7],[6,2,7],[0,62,7]],
280:[[0,28,0],[2,8,0],[0,27,10]],305:[[3,0,5],[0,30,5],[2,10,5],[0,29,15]],
583:[[5,8,3],[0,58,3],[5,0,83],[4,18,3]],236:[[2,3,6],[1,13,6],[0,23,6],[2,2,16]],
497:[[4,8,17],[4,9,7],[0,49,7],[4,0,97]],407:[[4,0,7],[0,40,7],[3,10,7]],
355:[[1,24,15],[1,25,5],[3,5,5],[2,15,5],[0,35,5]]}
for total,reps in REPS.items():
 for rep in reps:egal(val(*rep),total,0,f'{total} et {rep}')
 for rep in reps:
  # Chaque nombre peut être rangé canoniquement en répétant les échanges.
  c,d,u=rep
  d+=u//10;u%=10;c+=d//10;d%=10
  ok([c,d,u]==dec(total),f'{rep} échanges successifs vers {total}')

# Les propositions fausses sont reconnues comme telles, et corrigées.
for rep,wrong,target in [([3,1,16],326,416),([0,3,5],35,305),([4,7,0],470,407),([0,35,15],365,355),([2,5,12],262,352)]:
 egal(val(*rep),wrong,0,'valeur réelle de la proposition erronée')
 ok(wrong!=target,'proposition rejetée pour le bon motif')

# Chaque égalité réellement imprimée est refaite, sans recopier sa valeur attendue.
equations=0
for name,t in [('cours',COURS),('fiche',FICHE),('exercices',EXOS)]:
 t=t.replace(r'\,','').replace(r'\times','*').replace('×','*')
 t=re.sub(r'(?<=\d)[ \u00a0\u202f](?=\d{3}(?!\d))','',t)
 for m in re.finditer(r'(?<!\d)(\d+(?:\s*[+*\-]\s*\d+)+)\s*=\s*(\d+)',t):
  egal(int(S.sympify(m[1])),int(m[2]),0,name+' '+m[0]);equations+=1
 for m in re.finditer(r'(?<!\d)(\d+)\s*=\s*(\d+(?:\s*[+*\-]\s*\d+)+)',t):
  egal(int(m[1]),int(S.sympify(m[2])),0,name+' '+m[0]);equations+=1
egalites_imprimees=re.sub(r'^===.*$','',TOUT,flags=re.M).count('=')
ok(equations==egalites_imprimees and equations>0,f'toutes les égalités du chapitre : {equations}')

EXPECTED={
'4966':[[416],[416,4,1,6],[3,11,6],[41,6],[326,416]],
'4967':[[120],[6,2,7],[627],[62,7],[10,1,100]],
'4968':[[280],[2,8],[280,8],[270],[27,10,280]],
'4969':[[305,3,0,5],[30,5],[2,10,5],[29,15,305],[3,5,35,305]],
'4970':[[14,1,4],[10],[3,0,4],[304],[10,1]],
'4971':[[583,8],[58,3],[5,83],[18,4,3],[8,80,58,3,583]],
'4972':[[2,3,6],[1,13,6],[23,6],[2,2,16],[236]],
'4973':[[9,7,4],[9,10],[497],[49,7],[4,97,497]],
'4974':[[470],[7,7],[4,0,7],[40,7],[3,10,7]],
'nouveau-1':[[24,240],[355],[3,5,5],[2,15,5],[35,5,355]]}
blocs=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok(len(blocs)==10,'dix exercices')
for b in blocs:
 ident=re.search(r'^Id: (\S+)',b,re.M)[1]
 enonce=b.split('Énoncé:')[1].split('Étapes:')[0]
 etapes=b.split('Étapes:')[1].split('Solution:')[0]
 resultats=re.findall(r'::: resultat\n(.*?)\n:::',etapes,re.S)
 sols=re.findall(r'^\d+\. (.*)',b.split('Solution:')[1],re.M)
 ok(resultats==sols,ident+' solutions identiques mot pour mot')
 ok(len(resultats)==len(re.findall(r'^\d+\. ',enonce,re.M))==5,ident+' cinq questions')
 for j,(res,att) in enumerate(zip(resultats,EXPECTED[ident]),1):
  ok(list(map(int,re.findall(r'\d+',res)))==att,f'{ident} Q{j} valeurs exactes')
 for sec in re.split(r'^## Question \d+ : ',etapes,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes distinctes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' ordre corrigé')
 ok(len(etapes)>=3000,ident+' corrigé développé')
 ok('::: retenir' in etapes.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(EXPECTED)-{'nouveau-1'},'tous les identifiants en ligne conservés')

# Les pièces dessinées partagent une unité d'aire ; aucune quantité n'est placée à vue.
ok(len(FM.FIGURES)==25,'25 figures')
for name,rep in {'ex1_cor':[3,11,6],'ex4_cor':[2,10,5],'ex7_cor':[0,23,6]}.items():
 ok(any(r_['kind']=='collection' and r_['rep']==rep for r_ in FM.SPECS[name]),name+' décomposition demandée à la question de son insertion')
ok(any(r_['kind']=='table' and r_['reps']==[[5,0,83]] for r_ in FM.SPECS['ex6_cor']),'ex6_cor centaines complètes et reste')
for name,records in FM.SPECS.items():
 pieces=[]
 for item in records:
  if item['kind']=='piece':
   pieces.append(item)
   egal(item['w']*item['h']/item['unit']**2,item['value'],6,name+' valeur de la pièce dessinée')
  elif item['kind']=='collection':
   ok(sum(p['value'] for p in pieces)==item['value'],name+' total des pièces')
   ok([sum(p['value']==v for p in pieces) for v in [100,10,1]]==item['rep'],name+' comptage par rang')
   ok(len({p['unit'] for p in pieces})<=1,name+' unité graphique commune')
   pieces=[]
  elif item['kind']=='exchange':
   ok(val(*item['start'])==val(*item['end']),name+' conservation de la quantité')
  elif item['kind']=='table':
   for rep in item['reps']:egal(val(*rep),item['value'],0,name+' rangs de la figure')
 if name.startswith('en'):ok('otGreenDark' not in FM.FIGURES[name],name+' sans réponse verte')
 if name.startswith('ex'):ok('otGreenDark' in FM.FIGURES[name],name+' corrigé complété')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')>=3,'cours développé et illustré')
ok('::: prerequis' in COURS,'prérequis')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche complète')
ok(not BLOCS_PYTHON,'pas de programmation ajoutée au CE1')
