# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f388',ICI/'figures/figures.py')
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
IDS=[str(x) for x in range(5119,5128)]+['nouveau-1']
EXPECTED=[([(3,8,6.4)],'read'),([(3,4,6.4)],'construct'),([(2,6,6.4),(5,6,6.4),(4,8,6.4),(3,8,6.4)],'compare'),([(1,3,6.4),(1,6,6.4)],'compare'),([(1,5,6.4),(1,10,6.4),(1,8,6.4),(1,4,6.4)],'compare'),([(5,5,6.4),(4,5,6.4)],'whole'),([(7,10,6.4),(4,10,6.4)],'compare'),([(1,2,4.0),(1,2,6.4)],'different'),([(2,4,6.4),(1,2,6.4)],'compare'),([(2,5,6.4),(4,5,6.4),(1,4,6.4),(1,8,6.4)],'compare')]
ANSWER={
 '5119':[r'$\frac{3}{8}$.','Numérateur : 3, nombre de parts choisies.','Dénominateur : 8, nombre de parts égales du tout.',r'Oui : $\frac{3}{8}<1$.','5 parts.'],
 '5120':[r'$\frac{3}{4}$.','Numérateur : 3, nombre de parts choisies.','Dénominateur : 4, nombre de parts égales du tout.',r'Oui : $\frac{3}{4}<1$.','1 part.'],
 '5124':[r'$\frac{5}{5}=1$.','5 parts égales.','5 parts choisies.',r'$\frac{4}{5}<1$ : il manque une part.',r'$\frac{8}{8}=1$.'],
 '5126':['Non : les touts sont de tailles différentes.',r'$\frac{1}{2}$ de sa propre bande.','Non : il faut aussi connaître les touts.','Prendre deux bandes identiques.',r'Oui : $\frac{1}{2}=\frac{1}{2}$.'],
 '5127':[r'Oui : $\frac{2}{4}=\frac{1}{2}$.','4 quarts.','2 moitiés.',r'$\frac{1}{4}<\frac{1}{2}$.','Les bandes entières doivent être identiques.'],
 'nouveau-1':['Numérateur : 2 parts choisies ; dénominateur : 5 parts égales du tout.',r'$\frac{2}{5}<\frac{4}{5}$.',r'$\frac{1}{4}>\frac{1}{8}$.',r'$\frac{5}{5}=1$.','Pour garder le même tout de référence et comparer les quantités représentées.']}
def algebra(formule):
 f=re.sub(r'\\frac\{(\d+)\}\{(\d+)\}',r'(\1/\2)',formule)
 return re.sub(r'\s','',f.replace(r'\times','*'))
relations=0
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=algebra(formule)
 ok(re.fullmatch(r'[\d+*()/=<>.-]+',f) is not None,'formule reconnue '+f)
 parts=re.split(r'([=<>])',f)
 for j in range(1,len(parts),2):
  left=S.sympify(parts[j-1]);right=S.sympify(parts[j+1]);op=parts[j]
  ok(bool(left==right if op=='=' else left<right if op=='<' else left>right),'relation imprimée '+f);relations+=1
ok(relations==sum(re.sub(r'^===.*$','',TOUT,flags=re.M).count(x) for x in ['=','<','>'])-2*TOUT.count('<!-- optitab:1 -->'),'toutes relations imprimées recalculées')
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'ordre et identifiants conservés')
for k,block in enumerate(blocks):
 ident=IDS[k];en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 answers=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S);sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 ok(len(answers)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(answers==sol,ident+' solutions identiques aux résultats')
 if ident in ANSWER:ok(answers==ANSWER[ident],ident+' cinq réponses indépendantes')
 else:
  same=ident in ['5121','5125'];rows=EXPECTED[k][0]
  a,b,_=rows[0];c,d,_=rows[1];small=(a,b) if a*d<c*b else (c,d)
  ok(answers[1]=='Le même tout, ou deux touts identiques.',ident+' même référence')
  ok(answers[2]==('Oui : même dénominateur.' if same else 'Non : les dénominateurs sont différents.'),ident+' taille des parts')
  ok(answers[3]==rf'$\frac{{{small[0]}}}{{{small[1]}}}$.',ident+' plus petite fraction recalculée')
  ok('Pour un même tout et deux fractions de numérateur 1' in answers[4],ident+' règle limitée à une part')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 imageq=2 if k==7 else 3 if k==9 else 1
 ok('[IMAGE_2]' in re.split(r'^## Question \d+ : ',et,flags=re.M)[imageq],ident+' image utile à la bonne question')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'neuf anciens exercices conservés')
course={'c_trois':EXPECTED[0],'c_sixieme':([(2,6,6.4),(5,6,6.4)],'compare'),'c_unitaire':EXPECTED[3],'c_egalite':EXPECTED[8],'f_sixieme':([(2,6,6.4),(5,6,6.4)],'compare')}
ok(len(F.FIGURES)==25,'vingt-cinq figures')
for name,data in F.SPECS.items():
 expected=EXPECTED[int(re.match(r'ex(\d+)',name)[1])-1] if name.startswith('ex') else course[name]
 ok((data['rows'],data['kind'])==expected,name+' données du texte')
 for row,g in zip(data['rows'],data['geometry']):
  num,den,width=row
  ok(0<num<=den and den in [2,3,4,5,6,8,10],name+' fraction du programme inférieure ou égale au tout')
  chosen=0 if data['kind']=='construct' and not data['cor'] else num
  egal(g['chosen'],chosen,0,name+' nombre de parts effectivement coloriées')
  egal(g['coloredwidth']-width*chosen/den,0,8,name+' couleur proportionnelle')
  egal(g['boundaries'][0],0,0,name+' premier bord')
  egal(g['boundaries'][-1],width,8,name+' dernier bord')
  for left,right in zip(g['boundaries'],g['boundaries'][1:]):egal(right-left-width/den,0,8,name+' parts de largeur égale')
 for a,b,op,c,d in data['relations']:
  ok((a*d<c*b if op=='<' else a*d>c*b if op=='>' else a*d==c*b),name+' signe de comparaison indépendant')
 if data['kind']=='different':
  ok(data['rows'][0][2]<data['rows'][1][2],name+' tailles des touts différentes')
 else:ok(len({w for a,b,w in data['rows']})==1,name+' mêmes dimensions des touts')
 if data['cor']:
  ok(F.G in F.FIGURES[name],name+' correction en vert')
  ok(r'\dfrac' in F.FIGURES[name],name+' fractions agrandies et lisibles')
 else:
  ok(not data['relations'] and F.G not in F.FIGURES[name],name+' aucune comparaison réponse')
  if data['kind'] in ['construct','read']:ok(re.search(r'\\d?frac',F.FIGURES[name]) is None,name+' écriture fraction réponse absente')
egal(8-3,5,0,'cinq parts manquantes')
egal(4-3,1,0,'une part manquante')
egal(5-4,1,0,'un cinquième manque au tout')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet quatre figures')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche complète')
