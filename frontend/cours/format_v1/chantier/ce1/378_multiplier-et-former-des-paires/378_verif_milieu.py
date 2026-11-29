# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f378',ICI/'figures/figures.py')
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
CASES={'5029':(4,6,24),'5030':(4,7,28),'5031':(5,3,15),'5034':(1,8,8),'5035':(6,4,24),'5037':(3,8,24)}
EXPECTED_SPECIAL={
'5032':['Pairs : 124 et 678. Impairs : 305 et 911.','62 paires et aucun objet isolé.','152 paires et 1 objet isolé.','679 est impair.','912 est pair ; on peut former 456 paires.'],
'5033':['768 ; 770 ; 772 ; 774 ; 776 ; 778.','780.','766.','773 est impair.','La liste contient 6 nombres.'],
'5036':['8 paires complètes et 1 cube isolé ; 17 est impair.','9 paires et aucun cube isolé.','8 paires et aucun cube isolé.','9 paires et 1 cube isolé.','Il faut ajouter 1 cube ; on obtient 18, qui est pair.'],
'nouveau-1':['Il y a 16 bracelets : $8\\times2=16$.','On forme 8 paires complètes, sans bracelet isolé.','On obtient 8 paires complètes et 1 bracelet isolé ; 17 est impair.','Le facteur manquant est 8.','Il faut ajouter 1 bracelet : on obtient 18 bracelets, soit 9 paires.']}
relations=trous=0
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=formule.replace(r'\times','*').replace(r'\,','')
 if '=' not in f:continue
 parts=f.split('=')
 if r'\ldots' in f:
  m=re.fullmatch(r'\s*\\ldots\s*\*\s*(\d+)\s*=\s*(\d+)\s*',f)
  ok(m is not None,'trou multiplicatif reconnu')
  size,total=map(int,m.groups())
  ok(size>0 and total%size==0,'nombre entier de groupes')
  count=total//size
  ok((count,size,total) in list(CASES.values())+[(8,2,16)],'données du trou conformes')
  parts=[p.replace(r'\ldots',str(count)) for p in parts];trous+=1
 for left,right in zip(parts,parts[1:]):
  ok(re.fullmatch(r'[\d\s+*()-]+',left) is not None and re.fullmatch(r'[\d\s+*()-]+',right) is not None,'égalité numérique analysée')
  egal(int(S.sympify(left)),int(S.sympify(right)),0,'égalité imprimée '+f);relations+=1
ok(trous==7,'sept produits à trou vérifiés')
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités imprimées recalculées')

for ident,(a,b,total) in CASES.items():
 egal(a*b,total,0,ident+' total indépendant')
 egal(sum([b]*a),total,0,ident+' addition répétée')
 egal(b*a,total,0,ident+' échange des facteurs')
 egal((a+1)*b,total+b,0,ident+' groupe ajouté')
 egal((a-1)*b,total-b,0,ident+' groupe retiré')
for n,pa,isol in [(0,0,0),(17,8,1),(18,9,0),(16,8,0),(19,9,1),(124,62,0),(305,152,1),(912,456,0),(773,386,1)]:
 ok(divmod(n,2)==(pa,isol),'paires indépendantes '+str(n))
 egal(2*pa+isol,n,0,'reconstitution '+str(n))
for n,pair in [(0,True),(124,True),(305,False),(678,True),(911,False),(679,False),(912,True),(773,False),(205,False)]:
 ok((n%2==0)==pair and ((n%10) in [0,2,4,6,8])==pair,'parité '+str(n))
suite=[768,770,772,774,776,778]
ok(suite==list(range(768,779,2)) and len(suite)==6,'suite complète avec bornes incluses')
egal(778+2,780,0,'pair suivant');egal(768-2,766,0,'pair précédent')
for n in [17,18,124,678,911,768,778]:
 ok((n%2)==((n+2)%2),'ajouter deux conserve la parité')
 ok((n%2)!=((n+1)%2),'ajouter un change la parité')

blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok(len(blocks)==10,'dix exercices')
for block in blocks:
 ident=re.search(r'^Id: (\S+)',block,re.M)[1]
 en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 answers=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S)
 sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 ok(len(answers)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(answers==sol,ident+' résultats identiques aux solutions')
 if ident in CASES:
  a,b,total=CASES[ident]
  ok(f'{a}\\times' in answers[0],ident+' produit initial présent')
  ok(f'${b}\\times {a}={total}$' in answers[1],ident+' ordre échangé exact')
  ok(f'${a+1}\\times {b}={total+b}$' in answers[2],ident+' groupe ajouté exact')
  ok(answers[3]==f'Le facteur manquant est {a}.',ident+' facteur manquant exact')
  ok(answers[4]==f'${a-1}\\times {b}={total-b}$.',ident+' groupe retiré exact')
 else:ok(answers==EXPECTED_SPECIAL[ident],ident+' cinq réponses indépendantes exactes')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes par question')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 ok('[IMAGE_1]' in en and '[IMAGE_2]' not in en,ident+' schéma énoncé seul')
 ok('[IMAGE_2]' in et,ident+' schéma corrigé')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(CASES)|{'5032','5033','5036'},'tous les identifiants existants conservés')

GROUPS={'c_groupes':(3,4),'c_rectangle':(4,6),'f_groupes':(3,4),'ex1':(4,6),'ex2':(4,7),'ex3':(5,3),'ex6':(1,8),'ex7':(6,4),'ex9':(3,8),'ex10':(8,2)}
ok(len(F.FIGURES)==26,'vingt-six figures')
for name,data in F.SPECS.items():
 code=F.FIGURES[name];kind=data['kind'];key=name.rsplit('_',1)[0] if name.startswith('ex') else name
 if kind=='groups':
  a,b=GROUPS[key]
  ok((data['a'],data['b'])==(a,b),name+' données du texte')
  ok(len(data['coords'])==a*b and len(set(data['coords']))==a*b,name+' chaque point une seule fois')
  ok(code.count('circle (.085)')==a*b,name+' points réellement dessinés')
  if data['rectangle']:
   ok(len({x for x,y in data['coords']})==b and len({y for x,y in data['coords']})==a,name+' lignes et colonnes exactes')
  else:
   ok(code.count('rectangle')==a,name+' un contour par groupe')
   for j in range(a):
    cx=j%3*2.;cy=-(j//3)*2.
    ok(sum(abs(x-cx)<.65 and abs(y-cy)<.65 for x,y in data['coords'])==b,name+' effectif exact de chaque groupe')
 elif kind=='pairs':
  ok(data['n']==17 and len(data['coords'])==17,name+' dix-sept points')
  ok(code.count('circle (.085)')==17,name+' points réellement dessinés')
  if data['cor']:
   ok(len(data['boxes'])==8,name+' huit paires entourées')
   for x,y in data['boxes']:ok(sum(x-.25<px<x+.85 and y-.3<py<y+.3 for px,py in data['coords'])==2,name+' deux points par paire')
  else:ok('rectangle' not in code,name+' aucune paire dévoilée')
 elif kind=='cards':
  ok(data['nums']==[124,305,678,911],name+' nombres exacts')
  if not data['cor']:ok('impair' not in code,name+' classement masqué')
 elif kind=='sequence':
  ok(data['nums']==suite,name+' suite du texte')
  if not data['cor']:ok(all(str(n) not in code for n in suite[1:-1]),name+' termes intermédiaires masqués')
 elif kind=='empty':ok(data['a']==5 and code.count('rectangle')==5 and 'circle' not in code,name+' cinq boîtes vraiment vides')
 if name.endswith('_en'):ok(F.G not in code,name+' aucune réponse colorée')
 else:ok(data['cor'] and F.G in code,name+' correction complétée')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==5,'cours et cinq figures')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche conforme')
