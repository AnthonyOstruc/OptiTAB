# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('fig374',ICI/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
ok(not any(c in TOUT for c in ['\t','\b','\f']),'aucun antislash LaTeX corrompu')
relations=0;trous=0;x=S.Symbol('x')
complements={4994:60,4995:9,4993:19,4998:29,4996:2,4997:132,4999:80,5001:29,5000:19}
def calcule(texte,ident=None):
 global relations,trous
 for m in re.finditer(r'\$\$(.*?)\$\$|\$([^$\n]+)\$',texte,re.S):
  f=(m[1] if m[1] is not None else m[2]).replace(r'\times','*');parts=f.split('=')
  if len(parts)<2:continue
  if r'\ldots' in f:
   ok(ident in complements,'trou dans un exercice connu')
   match=re.fullmatch(r'\s*(\d+)\s*\+\s*\\ldots\s*=\s*(\d+)\s*',f)
   ok(match is not None,'forme du complément à recalculer')
   a,z=map(int,match.groups());answer=25 if (a,z)==(275,300) else complements[ident]
   egal(z-a,answer,0,'complément imprimé '+f)
   parts=[p.replace(r'\ldots',str(answer)) for p in parts];trous+=1
  for a,b in zip(parts,parts[1:]):
   egal(int(S.sympify(a)),int(S.sympify(b)),0,'égalité imprimée '+f);relations+=1
calcule(COURS);calcule(FICHE)
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok(len(blocks)==10,'dix exercices')
expected={
'4994':[294,294,295,60,304], '4995':[177,178,177,9,187],
'4993':[194,195,194,19,204], '4998':[89,90,89,29,99],
'4996':[2,78,70,2,80], '4997':[378,386,378,132,388],
'4999':[367,367,368,80,377], '5001':[356,357,356,29,366],
'5000':[475,476,475,19,485], 'nouveau-1':[285,295,267,62,267]}
results={}
for b in blocks:
 ident=re.search(r'^Id: (\S+)',b,re.M)[1];calcule(b,int(ident) if ident.isdigit() else None)
 en=b.split('Énoncé:')[1].split('Étapes:')[0];et=b.split('Étapes:')[1].split('Solution:')[0]
 res=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S);results[ident]=res
 sol=re.findall(r'^\d+\. (.*)',b.split('Solution:')[1],re.M)
 ok(len(res)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(res==sol,ident+' solution identique aux résultats')
 for j,(txt,att) in enumerate(zip(res,expected[ident]),1):ok(str(att) in re.findall(r'\d+',txt),f'{ident} Q{j} réponse attendue')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités, y compris les trous, contrôlées')
ok(trous==11,'onze additions à trou vérifiées')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(expected)-{'nouveau-1'},'identifiants existants conservés')

# Recalcul indépendant des réponses, sans lire les résultats du générateur.
cases=[(4994,234,60),(4995,168,9),(4993,175,19),(4998,60,29),(4996,68,2),(4997,246,132),(4999,287,80),(5001,327,29),(5000,456,19)]
for ident,a,b in cases:
 ans=expected[str(ident)]
 if ident==4996:egal(70-a,ans[0],0,'4996 premier complément')
 else:egal(a+b,ans[0],0,str(ident)+' somme première')
 egal((a+b)-a,ans[3],0,str(ident)+' complément')
 egal(a+b+10,ans[4],0,str(ident)+' dix de plus')
for ident,extras in [('4994',[(407,200,607),(650,70,720)]),('4995',[(472,19,491),(351,29,380)]),('4998',[(401,9,410)]),('4997',[(378,45,423)])]:
 for a,b,c in extras:
  egal(a+b,c,0,ident+' autre calcul Q1');ok(str(c) in results[ident][0],ident+' résultat secondaire imprimé')
ok('25' in results['4996'][0],'second complément imprimé')
egal(300-275,25,0,'second complément à trois cents')
for a,b,c in [(238,47,285),(238,57,295),(238,29,267),(238,62,300),(30,1,31),(327,31,358),(327,29,356)]:egal(a+b,c,0,'sommes et erreur de compensation')

# Figure : données mathématiques et géométrie recalculées.
ok(len(F.FIGURES)==25,'vingt-cinq figures')
expected_figs={
'c_decomposition':(246,[100,30,2]),'c_detour':(246,[20,-1]),'f_detour':(246,[20,-1]),
'ex1':(234,[60]),'ex2':(168,[10,-1]),'ex3':(175,[20,-1]),'ex4':(60,[30,-1]),
'ex6':(246,[100,30,2]),'ex8':(327,[30,-1]),'ex10':(238,[40,7])}
for name,d in F.SPECS.items():
 code=F.FIGURES[name];kind=d['kind']
 if kind=='flow':
  key=name.rsplit('_',1)[0] if name.startswith('ex') else name
  a,steps=expected_figs[key];ok((d['start'],d['steps'])==(a,steps),name+' données du texte')
  v=[a]
  for n in steps:v.append(v[-1]+n)
  ok(v==d['values'],name+' totaux successifs')
  if name.endswith('_en'):ok(code.count('?')==len(steps) and F.G not in code,name+' résultats inconnus non révélés')
 elif kind=='parts':
  a,b=(287,80) if name.startswith('ex7') else (456,19)
  ok((d['a'],d['b'])==(a,b),name+' parties du texte')
  egal(d['total'],a+b,0,name+' somme')
  egal(d['cut']/7,r(a/(a+b),9),9,name+' longueur à l’échelle')
  if name.endswith('_en'):ok('Total : ?' in code and F.G not in code,name+' total masqué')
 elif kind=='complement':
  ok(d['values']==[275,280,300],name+' trajet du texte')
  egal((d['mid']-d['start'])*d['scale'],1.4,8,name+' point intermédiaire à l’échelle')
  egal(d['end']-d['start'],25,0,name+' complément')
  if name.endswith('_en'):ok(code.count('?')==3 and F.G not in code,name+' trois ajouts masqués')
 elif kind=='table':
  for row,v in zip(d['rows'],[234,294]):egal(sum(n*p for n,p in zip(row,[100,10,1])),v,0,'table C D U')
  egal(d['start']+d['add'],d['total'],0,'table ajout de dizaines')
 if name.endswith('_cor'):ok(F.G in code,name+' correction complétée en vert')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours long et quatre figures')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche avec figure et erreurs')
