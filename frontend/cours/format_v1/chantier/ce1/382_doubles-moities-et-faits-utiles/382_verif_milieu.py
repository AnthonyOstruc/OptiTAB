# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f382',ICI/'figures/figures.py')
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
CASES={'5066':('double',12,24),'5065':('half',560,280),'5067':('half',26,13),'5068':('double',150,300),'5069':('half',300,150),'5070':('groups',25,50),'5071':('double',135,270),'5072':('half',486,243),'5073':('half',738,369),'nouveau-1':('half',470,235)}
for n,z in [(12,24),(15,30),(25,50),(45,90),(150,300),(250,500),(300,600),(500,1000),(135,270),(22,44),(160,320),(145,290),(13,26),(35,70),(280,560),(281,562),(279,558),(14,28),(12,24),(151,302),(149,298),(243,486),(244,488),(242,484),(369,738),(370,740),(368,736),(235,470),(236,472),(234,468)]:egal(2*n,z,0,'double et moitié indépendants')
for parts,total,half in [([400,70],470,235),([500,60],560,280),([20,6],26,13),([200,100],300,150),([400,80,6],486,243),([600,120,18],738,369)]:
 egal(sum(parts),total,0,'décomposition du total')
 ok(all(p%2==0 for p in parts),'parties paires')
 egal(sum(p//2 for p in parts),half,0,'réunion des moitiés')
 egal(half*2,total,0,'contrôle par double')
for k,z in [(1,25),(2,50),(3,75),(4,100)]:egal(k*25,z,0,'groupes de vingt-cinq')
relations=trous=0
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=re.sub(r'\s','',formule.replace(r'\times','*').replace(r'\,',''))
 if '=' not in f:continue
 if r'\ldots' in f:
  ok(f==r'\ldots*25=50','seul produit à trou prévu')
  f=f.replace(r'\ldots','2');trous+=1
 parts=f.split('=')
 for left,right in zip(parts,parts[1:]):
  ok(re.fullmatch(r'[\d+*()-]+',left) is not None and re.fullmatch(r'[\d+*()-]+',right) is not None,'égalité numérique reconnue')
  egal(int(S.sympify(left)),int(S.sympify(right)),0,'égalité imprimée '+f);relations+=1
ok(trous==1,'un produit à trou vérifié')
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités recalculées')
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok(len(blocks)==10,'dix exercices')
for block in blocks:
 ident=re.search(r'^Id: (\S+)',block,re.M)[1];kind,n,z=CASES[ident]
 en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 answers=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S)
 sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 ok(len(answers)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(answers==sol,ident+' résultat identique à solution')
 ok(str(z) in answers[0],ident+' réponse initiale exacte')
 compact=[s.replace(' ','') for s in answers]
 if kind=='double':
  ok(answers[1]==f'La moitié de {z} est {n}.',ident+' retour au départ')
  ok(compact[2]==f'$2\\times{n+10}={z+20}$.',ident+' nouveau double')
  ok(answers[3]==f'La moitié de {z+20} est {n+10}.',ident+' nouvelle moitié')
  ok(answers[4]==f'Le double de {n} est {z}.',ident+' correction proposition')
 elif kind=='half':
  ok(compact[1]==f'$2\\times{z}={n}$.',ident+' double contrôle')
  ok(answers[2]==f'La moitié de {n+2} est {z+1}.',ident+' total plus deux')
  ok(answers[3]==f'La moitié de {n-2} est {z-1}.',ident+' total moins deux')
  ok(answers[4]==f'La moitié correcte de {n} est {z}.',ident+' correction proposition')
 else:
  ok(re.findall(r'=(\d+)',answers[0])==['50','75','100'],'trois produits vingt-cinq')
  ok(compact[1]==r'$25\times2=50$.','échange des facteurs')
  ok(compact[2]==r'$3\times25=75$.','groupe supplémentaire')
  ok(answers[3]=='Le facteur manquant est 2.','facteur manquant')
  ok(compact[4]==r'$1\times25=25$.','groupe retiré')
 if ident=='5066':ok(re.findall(r'=(\d+)',answers[0])==['24','30','50','90'],'quatre petits doubles')
 if ident=='5068':ok(re.findall(r'=(\d+)',answers[0])==['300','500','600','1000'],'quatre grands doubles')
 if ident=='5067':ok(re.findall(r'est (\d+)',answers[0])==['13','25','35','45'],'quatre petites moitiés')
 if ident=='5069':ok(re.findall(r'est (\d+)',answers[0])==['150','250','300','500'],'quatre grandes moitiés')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 ok('[IMAGE_1]' in en and '[IMAGE_2]' not in en,ident+' image énoncé')
 ok('[IMAGE_2]' in et,ident+' image corrigé')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(CASES)-{'nouveau-1'},'identifiants existants conservés')
EXPECTED={'c_double':('double',25,[20,5]),'c_moitie':('half',26,[20,6]),'c_decomposer':('half',470,[400,70]),'f_decomposer':('half',470,[400,70])}
PARTS=[[10,2],[500,60],[20,6],[100,50],[200,100],[],[100,30,5],[400,80,6],[600,120,18],[400,70]]
for k,((kind,n,z),parts) in enumerate(zip(CASES.values(),PARTS),1):EXPECTED[f'ex{k}']=(kind,n,parts)
ok(len(F.FIGURES)==25,'vingt-cinq figures')
for name,data in F.SPECS.items():
 code=F.FIGURES[name];key=name.rsplit('_',1)[0] if name.startswith('ex') else name
 if data['kind']=='groups':
  ok(key in ['c_vingtcinq','ex6'],name+' figure des vingt-cinq')
  ok((data['size'],data['groups'],data['totals'])==(25,4,[25,50,75,100]),name+' données exactes')
  ok(code.count('rectangle')==4,name+' quatre groupes dessinés')
  if not data['cor']:ok('{50}' not in code and '{75}' not in code and '{100}' not in code,name+' totaux masqués')
 else:
  kind,n,parts=EXPECTED[key]
  ok((data['kind'],data['n'],data['parts'])==(kind,n,parts),name+' données du texte')
  total=2*n if kind=='double' else n;h=total//2
  egal(data['total'],total,0,name+' total');egal(data['h'],h,0,name+' une part')
  egal(sum(parts),n,0,name+' décomposition')
  if kind=='half':ok(all(p%2==0 for p in parts),name+' parties paires')
  whole=data['whole'];halves=data['halves'];areas=[(x2-x1)*(y2-y1) for x1,y1,x2,y2 in halves]
  egal(areas[0],areas[1],6,name+' parts de même aire')
  egal(sum(areas),(whole[2]-whole[0])*(whole[3]-whole[1]),6,name+' parts redonnent le tout')
  ok(halves[0][2]==halves[1][0],name+' parts jointives sans recouvrement')
  ok(code.count('rectangle')==3,name+' tout et deux parts dessinés')
  if data['cor']:ok(f'{h} + {h} = {total}' in code,name+' contrôle imprimé exact')
  elif kind=='half':ok(code.count('?')==2 and '{'+str(h)+'};' not in code,name+' moitiés masquées')
  else:ok(code.count('?')==1 and 'Total : ?' in code,name+' double masqué')
 if name.endswith('_en'):ok(F.G not in code,name+' aucune réponse en vert')
 else:ok(data['cor'] and F.G in code,name+' correction complétée')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet et quatre figures')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche complète')
