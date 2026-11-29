# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f380',ICI/'figures/figures.py')
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
CASES={'5047':(6,7,42),'5048':(6,6,36),'5049':(8,6,48),'5050':(9,7,63),'5051':(8,6,48),'5052':(8,8,64),'5053':(7,9,63),'5054':(7,8,56),'5055':(8,7,56),'nouveau-1':(9,8,72)}
INPUTS=[(6,7,5,42),(6,6,5,36),(7,8,5,56),(8,6,4,48),(9,7,5,63),(8,8,4,64),(7,9,5,63),(8,7,4,56),(9,8,5,72)]
for a,b,split,total in INPUTS:
 egal(a*b,total,0,'total indépendant')
 egal(split*b+(a-split)*b,total,0,'séparation en deux parties')
 egal((a+1)*b,total+b,0,'un groupe supplémentaire')
 egal((a-1)*b,total-b,0,'un groupe retiré')
for a,b,total in [(7,7,49),(8,8,64),(9,9,81),(9,4,36),(6,6,36),(8,9,72)]:egal(a*b,total,0,'produit repère indépendant')
for n,ten,nine in [(7,70,63),(4,40,36),(9,90,81),(8,80,72)]:
 egal(10*n,ten,0,'dix groupes');egal(ten-n,nine,0,'neuf groupes')
for n,four,eight in [(6,24,48),(7,28,56),(8,32,64)]:
 egal(4*n,four,0,'quatre groupes');egal(four+four,eight,0,'huit groupes')

relations=trous=0
UNKNOWN={'8*X=48':6,'7*X=63':9,'X*9=72':8,'X*7=42':6,'X*6=36':6,'X*6=48':8,'X*7=63':9,'X*8=64':8,'X*9=63':7,'X*8=56':7,'X*7=56':8,'X*8=72':9}
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=re.sub(r'\s','',formule.replace(r'\times','*').replace(r'\,',''))
 if '=' not in f:continue
 parts=f.split('=')
 if r'\ldots' in f:
  clean=f.replace(r'\ldots','X');ok(clean in UNKNOWN,'trou attendu '+clean)
  parts=[p.replace(r'\ldots',str(UNKNOWN[clean])) for p in parts];trous+=1
 for left,right in zip(parts,parts[1:]):
  ok(re.fullmatch(r'[\d+*()-]+',left) is not None and re.fullmatch(r'[\d+*()-]+',right) is not None,'égalité numérique analysée')
  egal(int(S.sympify(left)),int(S.sympify(right)),0,'égalité imprimée '+f);relations+=1
ok(trous==13,'treize produits à trou contrôlés')
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités imprimées recalculées')
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok(len(blocks)==10,'dix exercices')
for block in blocks:
 ident=re.search(r'^Id: (\S+)',block,re.M)[1];a,b,total=CASES[ident]
 en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 answers=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S)
 sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 ok(len(answers)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(answers==sol,ident+' résultats identiques aux solutions')
 if ident=='5049':ok([int(v) for v in re.findall(r'\d+',answers[0])]==[6,9,8],'trois facteurs manquants')
 elif ident=='5054':ok(answers[0]=='Il y a 7 équipes de 8 enfants.','équipes complètes')
 else:ok(str(total) in answers[0],ident+' produit initial exact')
 if ident=='5048':ok([int(v) for v in re.findall(r'=([0-9]+)',answers[0])]==[36,56,36],'trois produits initiaux')
 if ident=='5052':ok([int(v) for v in re.findall(r'=([0-9]+)',answers[0])]==[64,81,49],'trois produits égaux')
 compact=[s.replace(' ','') for s in answers]
 ok(compact[1]==f'${b}\\times{a}={total}$.',ident+' échange des facteurs')
 ok(compact[2]==f'${a+1}\\times{b}={total+b}$.',ident+' groupe ajouté')
 ok(answers[3]==f'Le facteur manquant est {a}.',ident+' facteur manquant')
 ok(compact[4]==f'${a-1}\\times{b}={total-b}$.',ident+' groupe retiré')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes par question')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 ok('[IMAGE_1]' in en and '[IMAGE_2]' not in en,ident+' énoncé sans correction')
 ok('[IMAGE_2]' in et,ident+' schéma corrigé')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(CASES)-{'nouveau-1'},'identifiants existants conservés')

ROWS={'c_six':(6,7,5),'c_huit':(8,6,4),'ex1':(6,7,5),'ex2':(6,6,5),'ex5':(8,6,4),'ex7':(7,9,5),'ex8':(7,8,5),'ex9':(8,7,4),'ex10':(9,8,5)}
ok(len(F.FIGURES)==25,'vingt-cinq figures')
for name,data in F.SPECS.items():
 code=F.FIGURES[name];kind=data['kind'];key=name.rsplit('_',1)[0] if name.startswith('ex') else name
 if kind=='rows':
  a,b,split=ROWS[key]
  ok((data['a'],data['b'],data['split'])==(a,b,split),name+' données du texte')
  ok(len(data['coords'])==len(set(data['coords']))==a*b,name+' points distincts')
  ok(code.count('circle (.085)')==a*b,name+' points réellement dessinés')
  ok(len({x for x,y in data['coords']})==b and len({y for x,y in data['coords']})==a,name+' lignes et colonnes')
  y=-(split-.5)*.57
  ok(sum(py>y for px,py in data['coords'])==split*b,name+' première partie du rectangle')
  ok(sum(py<y for px,py in data['coords'])==(a-split)*b,name+' seconde partie du rectangle')
  if data['cor']:ok(f'{split*b} + {(a-split)*b} = {a*b}' in code,name+' décomposition imprimée exacte')
 elif kind=='nine':
  ok((data['b'],data['start'],data['end'])==(7,70,63),name+' détour par dix groupes')
  if not data['cor']:ok(code.count('?')==2 and '{70}' not in code and '{63}' not in code,name+' résultats masqués')
 elif kind=='squares':
  ok(data['inputs']==[7,8,9],name+' produits repères du texte')
  if not data['cor']:ok(code.count('?')==3,name+' résultats masqués')
 elif kind=='holes':
  ok(data['answers']==[6,9,8],name+' facteurs du texte')
  if not data['cor']:ok(code.count('?')==3,name+' facteurs masqués')
 if name.endswith('_en'):ok(F.G not in code,name+' réponse non dévoilée')
 else:ok(data['cor'] and F.G in code,name+' correction complétée')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet et quatre figures')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche conforme')
