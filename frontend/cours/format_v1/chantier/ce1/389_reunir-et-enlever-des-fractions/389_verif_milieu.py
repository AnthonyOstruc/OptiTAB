# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f389',ICI/'figures/figures.py')
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
IDS=[str(x) for x in range(5128,5137)]+['nouveau-1']
EXPECTED=[([(1,3,6,'+')],'operation'),([(2,3,8,'+'),(4,2,10,'+')],'operation'),([(5,2,6,'-'),(3,1,5,'-')],'operation'),([(2,3,5,'+'),(3,5,8,'+')],'complement'),([(3,1,4,'+')],'operation'),([(4,3,10,'+')],'colors'),([(10,3,10,'-')],'red'),([(1,2,4,'+')],'operation'),([(1,3,6,'+'),(2,2,6,'+')],'target'),([(7,2,8,'-')],'operation')]
def fraction(a,b):return rf'\frac{{{a}}}{{{b}}}'
def algebra(formule):
 if r'\ldots' in formule:
  match=re.fullmatch(r'\\frac\{(\d+)\}\{(\d+)\}\+\\ldots=1',formule)
  ok(match is not None,'complément inconnu reconnu')
  aa,dd=map(int,match.groups());ok(0<=aa<=dd,'fraction initiale du complément')
  formule=formule.replace(r'\ldots',fraction(dd-aa,dd))
 return re.sub(r'\s','',re.sub(r'\\frac\{(\d+)\}\{(\d+)\}',r'(\1/\2)',formule).replace(r'\times','*'))
relations=0
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=algebra(formule);ok(re.fullmatch(r'[\d+*()/=.-]+',f) is not None,'formule numérique reconnue '+f)
 for left,right in zip(f.split('='),f.split('=')[1:]):
  ok(S.simplify(S.sympify(left)-S.sympify(right))==0,'égalité imprimée '+f);relations+=1
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités recalculées')
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'ordre et identifiants conservés')
for k,block in enumerate(blocks):
 ident=IDS[k];cases,kind=EXPECTED[k]
 en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 answers=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S);sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 ok(len(answers)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(answers==sol,ident+' solutions identiques aux résultats')
 if kind=='complement':
  expected=['5 cinquièmes.',r'$\frac{3}{5}$.',r'$\frac{5}{8}$.',r'$\frac{2}{5}+\frac{3}{5}=1$.',r'$\frac{3}{8}+\frac{5}{8}=1$.']
 elif kind=='target':
  expected=[r'$\frac{1}{6}+\frac{3}{6}=\frac{4}{6}$.',r'$\frac{2}{6}+\frac{2}{6}=\frac{4}{6}$.','Les parts restent des sixièmes.',r'$\frac{2}{6}$.',r'$\frac{4}{6}+\frac{2}{6}=1$.']
 else:
  a,b,den,op=cases[0];num=a+b if op=='+' else a-b;missing=den-num
  res=[fraction(aa+bb if oo=='+' else aa-bb,dd) for aa,bb,dd,oo in cases]
  q3=(' ; '.join('$'+z+'$' for z in res)+'.') if ident=='5129' else ' ; '.join('$'+fraction(aa,dd)+oo+fraction(bb,dd)+'='+z+'$' for (aa,bb,dd,oo),z in zip(cases,res))+'.'
  expected=[f'Le dénominateur est {den} : le tout est partagé en {den} parts égales.',f'{num} parts.',q3,'$'+fraction(missing,den)+'$ : '+(f'{missing} parts.' if missing>1 else '1 part.' if missing==1 else 'aucune part.'),'$'+fraction(num,den)+'+'+fraction(missing,den)+'=1$.']
 ok(answers==expected,ident+' cinq réponses indépendantes recalculées')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 ok('[IMAGE_2]' in re.split(r'^## Question \d+ : ',et,flags=re.M)[3],ident+' schéma au calcul')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'neuf anciens exercices conservés')
course={'c_addition':EXPECTED[0],'c_retrait':([(5,2,6,'-')],'operation'),'c_complement':([(2,3,5,'+')],'complement'),'c_quarts':EXPECTED[7],'f_addition':EXPECTED[0]}
ok(len(F.FIGURES)==25,'vingt-cinq figures')
for name,data in F.SPECS.items():
 expected=EXPECTED[int(re.match(r'ex(\d+)',name)[1])-1] if name.startswith('ex') else course[name]
 ok((data['cases'],data['kind'])==expected,name+' données du texte')
 for first,second in zip(data['geometry'],data['geometry'][1:]):
  egal(first['y']-second['y'],5 if data['cor'] else 3.5,1,name+' espacement des deux calculs')
  if data['cor']:ok(first['y']-1.8-(second['y']+1.4)>=1,name+' légendes des calculs séparées')
 for case,g in zip(data['cases'],data['geometry']):
  a,b,den,op=case;num=a+b if op=='+' else a-b
  ok(0<=num<=den,name+' résultat dans le tout')
  if data['kind']=='complement':
   egal(a+b,den,0,name+' complément indépendant')
   result=b;missing=a
  else:result=num;missing=den-num
  egal(g['result'],result,0,name+' résultat figuré')
  egal(g['missing'],missing,0,name+' complément figuré')
  if data['kind']=='target':
   egal(g['initial'],a if data['cor'] else num,0,name+' premier groupe ou objectif masqué')
   egal(g['second'],b if data['cor'] else 0,0,name+' deuxième groupe masqué puis complété')
   egal(g['initial']+g['second'],num,0,name+' objectif reconstitué')
  elif data['kind']=='complement':egal(g['second'],b if data['cor'] else 0,0,name+' complément masqué dans énoncé')
  elif data['kind']=='red':
   egal(g['initial'],b,0,name+' trois dixièmes bleus')
   egal(g['second'],num if data['cor'] else 0,0,name+' sept dixièmes rouges masqués puis complétés')
  elif data['cor']:
   egal(g['initial'],num,0,name+' choix final colorié')
   egal(g['second'],0,0,name+' choix retiré absent du résultat')
  else:
   egal(g['initial'],a,0,name+' choix de départ')
   egal(g['second'],b,0,name+' quantité ajoutée ou retirée')
  for left,right in zip(g['boundaries'],g['boundaries'][1:]):egal(right-left-g['W']/den,0,8,name+' parts égales et proportionnelles')
  egal(g['boundaries'][-1],g['W'],8,name+' tout conservé')
 if data['cor']:ok('Résultat :' in F.FIGURES[name] or 'Complément :' in F.FIGURES[name],name+' légende du corrigé')
 else:ok('Résultat :' not in F.FIGURES[name] and 'Complément :' not in F.FIGURES[name],name+' réponse écrite masquée')
ok('otGreenDark!20' in F.FIGURES['ex6_en'] and 'otNavy!18' in F.FIGURES['ex6_en'],'quatre bleues et trois vertes du texte')
ok('red!20' in F.FIGURES['ex7_cor'] and 'otNavy!18' in F.FIGURES['ex7_cor'],'bleu et rouge respectés')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet quatre figures')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche complète')
