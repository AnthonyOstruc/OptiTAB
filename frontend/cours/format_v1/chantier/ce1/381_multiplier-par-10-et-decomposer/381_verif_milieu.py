# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f381',ICI/'figures/figures.py')
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
CASES={'5056':(37,10,370),'5057':(24,10,240),'5058':(13,4,52),'5059':(18,5,90),'5060':(15,7,105),'5061':(45,10,450),'5062':(25,10,250),'5063':(14,8,112),'5064':(17,3,51),'nouveau-1':(12,6,72)}
for a,b,z in [(37,10,370),(24,10,240),(60,10,600),(99,10,990),(28,10,280),(45,10,450),(25,10,250),(13,4,52),(16,3,48),(18,5,90),(17,4,68),(19,6,114),(15,7,105),(14,8,112),(17,3,51),(12,6,72),(14,6,84),(12,4,48)]:
 egal(a*b,z,0,'produit indépendant')
 if b!=10:egal(10*b+(a-10)*b,z,0,'deux parties du facteur')
for a,b,z in [(38,10,380),(25,10,250),(46,10,460),(26,10,260),(12,4,48),(17,5,85),(14,7,98),(13,8,104),(16,3,48),(11,6,66)]:egal(a*b,z,0,'produit voisin indépendant')
# Toutes les égalités mathématiques imprimées, y compris les produits à trou.
relations=trous=0
UNKNOWN={'X*10=370':37,'X*10=240':24,'X*10=450':45,'28*10=X':280,'X*10=250':25}
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=re.sub(r'\s','',formule.replace(r'\times','*').replace(r'\,',''))
 if '=' not in f:continue
 if r'\ldots' in f:
  key=f.replace(r'\ldots','X');ok(key in UNKNOWN,'produit à trou prévu '+key)
  f=f.replace(r'\ldots',str(UNKNOWN[key]));trous+=1
 parts=f.split('=')
 for left,right in zip(parts,parts[1:]):
  ok(re.fullmatch(r'[\d+*()-]+',left) is not None and re.fullmatch(r'[\d+*()-]+',right) is not None,'égalité numérique reconnue')
  egal(int(S.sympify(left)),int(S.sympify(right)),0,'égalité imprimée '+f);relations+=1
ok(trous==6,'six produits à trou')
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités recalculées')
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok(len(blocks)==10,'dix exercices')
for block in blocks:
 ident=re.search(r'^Id: (\S+)',block,re.M)[1];a,b,total=CASES[ident]
 en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 answers=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S)
 sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 ok(len(answers)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(answers==sol,ident+' résultat identique à solution')
 if ident=='5061':ok(answers[0]=='Les nombres manquants sont 45 et 280.','deux trous indépendants')
 else:ok(str(total) in answers[0],ident+' produit initial exact')
 if ident=='5057':ok(re.findall(r'=([0-9]+)',answers[0])==['240','600','990'],'trois produits par dix')
 if ident=='5058':ok(re.findall(r'=([0-9]+)',answers[0])==['52','48'],'deux produits décomposés')
 if ident=='5059':ok(re.findall(r'=([0-9]+)',answers[0])==['90','68','114'],'trois produits décomposés')
 compact=[s.replace(' ','') for s in answers]
 if b==10:
  c,d=divmod(a,10)
  ok(answers[1]==f'{c} centaines, {d} dizaines et 0 unité isolée.',ident+' rangs du produit')
  ok(answers[2]==f'Le facteur manquant est {a}.',ident+' trou du produit par dix')
  ok(str(total+10) in answers[3] and '10 de plus' in answers[3],ident+' produit voisin')
  ok(answers[4]=='Le rang des unités contient zéro, car le résultat compte des dizaines entières.',ident+' explication zéro')
 else:
  ok(compact[1]==f'$10\\times{b}={10*b}$.',ident+' dix groupes')
  ok(compact[2]==f'${a-10}\\times{b}={(a-10)*b}$.',ident+' partie restante')
  ok(str((a-10)*b) in answers[3],ident+' quantité oubliée')
  ok(compact[4]==f'${a-1}\\times{b}={total-b}$.',ident+' un groupe retiré')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 ok('[IMAGE_1]' in en and '[IMAGE_2]' not in en,ident+' image énoncé')
 ok('[IMAGE_2]' in et,ident+' image corrigé')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(CASES)-{'nouveau-1'},'tous les identifiants existants conservés')
EXPECTED={'c_rangs':(37,10),'c_dizaines':(45,10),'c_parties':(13,4),'c_crayons':(14,8),'f_parties':(13,4)}
for k,(a,b,z) in enumerate(CASES.values(),1):EXPECTED[f'ex{k}']=(a,b)
ok(len(F.FIGURES)==25,'vingt-cinq figures')
for name,data in F.SPECS.items():
 code=F.FIGURES[name];key=name.rsplit('_',1)[0] if name.startswith('ex') else name
 a,b=EXPECTED[key]
 if data['kind']=='ranks':
  ok(data['n']==a and b==10,name+' nombre du texte')
  egal(data['total'],a*10,0,name+' total')
  c,d=divmod(a,10);ok((data['c'],data['d'])==(c,d),name+' chiffres de départ')
  egal(c*100+d*10,a*10,0,name+' valeur après multiplication')
  if not data['cor']:ok(code.count('?')==3 and f'= {a*10}' not in code,name+' résultats masqués')
 else:
  ok((data['a'],data['b'],data['r'])==(a,b,a-10),name+' groupes du texte')
  ok(len(data['coords'])==len(set(data['coords']))==a*b,name+' points distincts')
  ok(code.count('circle (.085)')==a*b,name+' points réellement dessinés')
  boundary=-b*.34-.5
  ok(sum(y>boundary for x,y in data['coords'])==10*b,name+' dix premiers groupes')
  ok(sum(y<boundary for x,y in data['coords'])==(a-10)*b,name+' groupes restants')
  if data['cor']:ok(f'{10*b} + {(a-10)*b} = {a*b}' in code,name+' réunion exacte')
  else:ok(code.count('?')==2,name+' totaux partiels masqués')
 if name.endswith('_en'):ok(F.G not in code,name+' pas de réponse en vert')
 else:ok(data['cor'] and F.G in code,name+' correction complétée')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet et quatre figures')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche complète')
