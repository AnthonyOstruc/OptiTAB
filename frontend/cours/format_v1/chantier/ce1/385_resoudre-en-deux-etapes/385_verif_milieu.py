# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f385',ICI/'figures/figures.py')
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
IDS=['5092','5093','5094','5095','5096','5097','5098','5099','5100','nouveau-1']
EXPECTED=[((125,'+',38),(None,'−',47),163,116),((86,'+',74),(245,'−',None),160,85),((43,'−',18),(None,'+',27),25,52),((6,'×',2),(None,'+',5),12,17),((7,'×',4),(50,'−',None),28,22),((3,'+',2),(None,'×',8),5,40),((5,'×',6),(None,'+',9),30,39),((135,'+',78),(260,'−',None),213,47),((4,'×',5),(30,'−',None),20,10),((4,'×',8),(None,'−',11),32,21)]
FIRST=['Le nombre de livres après l’apport.','Le total des perles rouges et bleues.','Le nombre de voyageurs après la descente.','Le prix des six crayons.','Le prix des sept jeux.','Le coût pour un enfant.','Le nombre de balles dans les cinq sacs.','Le total des places réservées.','Le prix des quatre livres.','Le nombre de craies dans les quatre boîtes.']
SECOND=['163-47','245-160','25+27','12+5','50-28',r'5\times8','30+9','260-213','30-20','32-11']
CONTROLS=['116+47=163','85+160=245','52-27=25','17-5=12','22+28=50',r'8\times5=40','39-9=30','47+213=260','10+20=30','21+11=32']
def independent(a,op,b):
 if op=='+':return a+b
 if op=='−':return a-b
 if op=='×':return a*b
 raise AssertionError(op)
for first,second,mid,end in EXPECTED:
 egal(independent(*first),mid,0,'premier calcul indépendant')
 a,op,b=second
 ok((a is None)+(b is None)==1,'résultat repris une seule fois')
 egal(independent(mid if a is None else a,op,mid if b is None else b),end,0,'deuxième calcul indépendant')
for a,b,z in [(125,30,155),(155,8,163),(163,-40,123),(123,-7,116),(86,70,156),(156,4,160),(245,-100,145),(145,-60,85),(43,-10,33),(33,-8,25),(25,20,45),(45,7,52),(135,70,205),(205,8,213),(260,-200,60),(60,-13,47),(32,-10,22),(22,-1,21),(245,-86,159),(159,-74,85),(24,16,40)]:egal(a+b,z,0,'calcul intermédiaire indépendant')
for a,b,z in [(6,2,12),(7,4,28),(5,4,20),(2,4,8),(5,8,40),(8,5,40),(8,3,24),(8,2,16),(5,6,30),(4,5,20),(4,8,32),(2,8,16)]:egal(a*b,z,0,'produit indépendant')
relations=0
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=re.sub(r'\s','',formule.replace(r'\times','*').replace(r'\,',''))
 if '=' not in f:continue
 parts=f.split('=')
 for left,right in zip(parts,parts[1:]):
  ok(re.fullmatch(r'[\d+*()-]+',left) is not None and re.fullmatch(r'[\d+*()-]+',right) is not None,'égalité numérique reconnue')
  egal(int(S.sympify(left)),int(S.sympify(right)),0,'égalité imprimée '+f);relations+=1
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités imprimées recalculées')
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok(len(blocks)==10,'dix exercices')
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'ordre des exercices')
for k,block in enumerate(blocks):
 ident=IDS[k];first,second,mid,end=EXPECTED[k]
 en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 answers=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S)
 sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 ok(len(answers)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(answers==sol,ident+' résultats identiques aux solutions')
 ok(answers[0]==FIRST[k],ident+' bonne quantité intermédiaire')
 clean=[s.replace('$','').replace(' ','') for s in answers]
 egal(int(re.match(r'(\d+)',clean[1])[1]),mid,0,ident+' premier résultat')
 ok(clean[2]==SECOND[k]+'.',ident+' deuxième opération')
 egal(int(re.match(r'(\d+)',clean[3])[1]),end,0,ident+' résultat final')
 ok(clean[4]=='Lavérificationdonne'+CONTROLS[k]+'.',ident+' vérification adaptée')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 ok('[IMAGE_1]' in en and '[IMAGE_2]' not in en,ident+' schéma énoncé')
 sec4=re.split(r'^## Question \d+ : ',et,flags=re.M)[4]
 ok('[IMAGE_2]' in sec4,ident+' schéma au résultat final')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'identifiants existants conservés')
course={'c_livres':0,'c_perles':1,'c_crayons':3,'c_fournitures':5,'f_livres':0}
ok(len(F.FIGURES)==25,'vingt-cinq figures')
UNITS=['livres','perles','voyageurs','euros','euros','euros','balles','places','euros','craies']
for name,data in F.SPECS.items():
 code=F.FIGURES[name];k=int(re.match(r'ex(\d+)',name)[1])-1 if name.startswith('ex') else course[name]
 first,second,mid,end=EXPECTED[k]
 ok(tuple(data['first'])==first and tuple(data['second'])==second,name+' opérations du texte')
 egal(data['mid'],mid,0,name+' résultat intermédiaire')
 egal(data['end'],end,0,name+' résultat final')
 ok(data['unit']==UNITS[k],name+' unité des résultats')
 ok(code.count('rectangle')==2 and code.count('->')==1,name+' deux calculs reliés')
 if data['cor']:
  a,op,b=first;c,op2,d=second
  ok(f'{a} {op} {b} = {mid}' in code,name+' premier calcul imprimé exact')
  ok(f'{mid if c is None else c} {op2} {mid if d is None else d} = {end}' in code,name+' deuxième calcul imprimé exact')
  ok(F.G in code,name+' correction en vert')
 else:
  ok(code.count('?')==3,name+' deux résultats et leur liaison masqués')
  ok(F.G not in code,name+' aucune réponse en vert')
  ok('= '+str(mid)+'}' not in code and '= '+str(end)+'}' not in code,name+' résultats absents du texte')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet et quatre figures')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche complète')
