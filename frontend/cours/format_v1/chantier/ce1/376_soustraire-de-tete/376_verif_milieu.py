# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('fig376',ICI/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
ok(not any(c in TOUT for c in ['\t','\b','\f']),'aucun antislash LaTeX corrompu')
CASES={'5012':(541,20,521),'5013':(157,5,152),'5011':(432,7,425),'5015':(450,30,420),'5014':(375,9,366),'5016':(700,5,695),'5019':(402,7,395),'5017':(624,8,616),'5018':(389,9,380)}
relations=0;trous=0
def arith(texte):
 global relations,trous
 for m in re.finditer(r'\$\$(.*?)\$\$|\$([^$\n]+)\$',texte,re.S):
  f=(m[1] if m[1] is not None else m[2]).replace(r'\times','*');parts=f.split('=')
  if len(parts)<2:continue
  if r'\ldots' in f:
   match=re.fullmatch(r'\s*(\d+)\s*([+-])\s*\\ldots\s*=\s*(\d+)\s*',f)
   ok(match is not None,'addition ou soustraction à trou lisible')
   a,op,z=match.groups();a=int(a);z=int(z);answer=z-a if op=='+' else a-z
   allowed={v[1] for v in CASES.values()}|{4}
   ok(answer in allowed,'quantité manquante attendue')
   parts=[p.replace(r'\ldots',str(answer)) for p in parts];trous+=1
  for a,b in zip(parts,parts[1:]):egal(int(S.sympify(a)),int(S.sympify(b)),0,'égalité imprimée '+f);relations+=1
arith(TOUT)
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités imprimées recalculées')
ok(trous==11,'onze égalités à trou contrôlées')
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b];ok(len(blocks)==10,'dix exercices')
for b in blocks:
 ident=re.search(r'^Id: (\S+)',b,re.M)[1]
 en=b.split('Énoncé:')[1].split('Étapes:')[0];et=b.split('Étapes:')[1].split('Solution:')[0]
 res=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S)
 sol=re.findall(r'^\d+\. (.*)',b.split('Solution:')[1],re.M)
 ok(len(res)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(res==sol,ident+' résultat et solution identiques')
 if ident in CASES:
  a,n,z=CASES[ident];egal(a-n,z,0,ident+' retrait initial')
  if ident=='5016':ok(res[0]=='Les nombres manquants sont 4 et 5.','deux trous distincts')
  else:ok(f'${a}-{n}={z}$' in res[0],ident+' reste imprimé')
  ok(res[1]==f'${z}+{n}={a}$.',ident+' vérification imprimée')
  ok(res[2]==f'${a}-{n+1}={z-1}$.',ident+' retrait plus grand')
  ok(res[3]==f'Il manque {n}.',ident+' quantité retirée')
  ok(res[4]==f'${a}-{n-1}={z+1}$.',ident+' retrait plus petit')
  egal(a-(n+1),z-1,0,ident+' enlever davantage laisse moins')
  egal(a-(n-1),z+1,0,ident+' enlever moins laisse davantage')
 else:
  ok(ident=='nouveau-1','seul ajout nouveau-1')
  ok(res==['Il reste 493 feuilles.','On retrouve 500 feuilles.','Il reste 492 feuilles.','On a pris 7 feuilles.','Il reste 494 feuilles.'],'cinq réponses de la réserve')
  for n,z in [(7,493),(8,492),(6,494)]:egal(500-n,z,0,'prélèvement dans la réserve')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(CASES),'tous les identifiants conservés')
for a,n,z in [(765,200,565),(380,60,320),(302,6,296),(600,4,596),(708,400,308),(510,2,508),(821,9,812),(523,7,516),(541,19,522),(157,0,157),(157,157,0)]:egal(a-n,z,0,'autres retraits du cours et des exercices')

FLOW={'c_dizaines':(541,[-20]),'c_franchir':(523,[-3,-4]),'c_neuf':(375,[-10,1]),'f_neuf':(375,[-10,1]),'ex1':(541,[-20]),'ex2':(157,[-5]),'ex3':(432,[-2,-5]),'ex4':(450,[-30]),'ex5':(375,[-10,1]),'ex7':(402,[-2,-5]),'ex8':(624,[-4,-4]),'ex9':(389,[-10,1]),'ex10':(500,[-7])}
ok(len(F.FIGURES)==25,'vingt-cinq figures')
for name,data in F.SPECS.items():
 code=F.FIGURES[name]
 if data['kind']=='flow':
  key=name.rsplit('_',1)[0] if name.startswith('ex') else name;a,steps=FLOW[key]
  ok((data['start'],data['steps'])==(a,steps),name+' données du texte')
  vals=[a]
  for n in steps:vals.append(vals[-1]+n)
  ok(data['values']==vals,name+' résultats successifs')
  ok(vals[-1]<a,name+' retrait net positif')
  if name.endswith('_en'):ok(code.count('?')==len(steps) and F.G not in code,name+' réponses masquées')
 elif data['kind']=='round':
  ok((data['start'],data['removed'],data['prefix'],data['kept'],data['slots'])==(600,4,590,6,10),'zoom des dix dernières unités')
  egal(data['prefix']+data['slots'],data['start'],0,'décomposition avant retrait')
  egal(data['prefix']+data['kept'],data['start']-data['removed'],0,'reste après retrait')
  ok(code.count('rectangle')==10 and code.count(r'$\bullet$')==6,'dix cases dont six unités restantes')
 elif data['kind']=='missing':
  ok((data['start'],data['end'],data['removed'])==(700,695,5),name+' départ reste retrait')
  egal(data['start']-data['end'],data['removed'],0,name+' quantité inconnue')
  if name.endswith('_en'):ok('− ?' in code and F.G not in code,name+' retrait masqué')
 if name.endswith('_cor'):ok(data['cor'] and F.G in code,name+' correction complétée')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours et quatre figures')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche conforme')
