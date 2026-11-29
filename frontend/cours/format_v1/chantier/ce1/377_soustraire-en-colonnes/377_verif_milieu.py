# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
spec=importlib.util.spec_from_file_location('f377',ICI/'figures/figures.py')
F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)
CASES={'5020':(468,235,233,[0,4,6,8]),'5021':(325,147,178,[0,2,11,15]),'5022':(602,278,324,[0,5,9,12]),'5024':(741,68,673,[0,6,13,11]),'5023':(500,186,314,[0,4,9,10]),'5025':(1000,375,625,[0,9,9,10]),'5026':(420,287,133,[0,3,11,10]),'5027':(603,258,345,[0,5,9,13]),'5028':(402,168,234,[0,3,9,12]),'nouveau-1':(704,286,418,[0,6,9,14])}
W=[1000,100,10,1]
def value(v):return sum(x*y for x,y in zip(v,W))
for ident,(a,b,reste,groups) in CASES.items():
 data=F.prepare(a,b)
 egal(a-b,reste,0,ident+' différence indépendante')
 ok(data['available']==groups,ident+' groupes disponibles indépendants')
 egal(value(groups),a,0,ident+' conservation finale')
 ok(data['result']==[reste//p%10 for p in W],ident+' chiffres du résultat')
 for e in data['exchanges']:
  before,after,j=e['before'],e['after'],e['source']
  egal(value(before),a,0,ident+' conservation avant échange')
  egal(value(after),a,0,ident+' conservation après échange')
  ok(after[j]==before[j]-1 and after[j+1]==before[j+1]+10,ident+' échange entre deux rangs voisins')
  ok(all(before[k]==after[k] for k in range(4) if k not in [j,j+1]),ident+' autres rangs conservés')
 egal(reste+b,a,0,ident+' vérification')
 egal(a-(b-1),reste+1,0,ident+' retrait voisin')

# Toutes les égalités mathématiques imprimées, y compris les trous, sont recalculées.
relations=trous=0
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=formule.replace(r'\,','').replace(r'\times','*')
 f=re.sub(r'(?<=\d)[ \u00a0\u202f](?=\d{3}(?!\d))','',f)
 if '=' not in f:continue
 parts=f.split('=')
 if r'\ldots' in f:
  m=re.fullmatch(r'\s*(\d+)\s*\+\s*\\ldots\s*=\s*(\d+)\s*',f)
  ok(m is not None,'trou arithmétique explicite')
  a,z=map(int,m.groups());answer=z-a
  ok(answer in {v[1] for v in CASES.values()},'quantité manquante attendue')
  parts=[p.replace(r'\ldots',str(answer)) for p in parts];trous+=1
 for a,b in zip(parts,parts[1:]):
  ok(re.fullmatch(r'[\d\s+*()-]+',a) is not None and re.fullmatch(r'[\d\s+*()-]+',b) is not None,'expression numérique analysée')
  egal(int(S.sympify(a)),int(S.sympify(b)),0,'égalité imprimée '+f);relations+=1
ok(trous==10,'dix égalités à trou contrôlées')
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités imprimées recalculées')
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok(len(blocks)==10,'dix exercices')
for b in blocks:
 ident=re.search(r'^Id: (\S+)',b,re.M)[1];a,n,reste,groups=CASES[ident]
 en=b.split('Énoncé:')[1].split('Étapes:')[0];et=b.split('Étapes:')[1].split('Solution:')[0]
 results=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S)
 solutions=re.findall(r'^\d+\. (.*)',b.split('Solution:')[1],re.M)
 ok(len(results)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(results==solutions,ident+' solution identique aux résultats')
 ok(f'${a}-{n}={reste}$' in results[0],ident+' différence imprimée')
 ok(f'${reste}+{n}={a}$' in results[1],ident+' addition de contrôle')
 ok(results[2].startswith('Oui' if a%10>=n%10 else 'Non'),ident+' comparaison des unités initiales')
 ok(f'Le nombre manquant est {n}' in results[3],ident+' quantité manquante')
 ok(results[4]==f'${a}-{n-1}={reste+1}$.',ident+' retrait voisin imprimé')
 ok('[IMAGE_1]' in en and '[IMAGE_2]' not in en,ident+' figure sans correction dans énoncé')
 ok('[IMAGE_2]' in et,ident+' figure de corrigé présente')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes par question')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(CASES)-{'nouveau-1'},'identifiants existants conservés')
ok(len(F.FIGURES)==25,'vingt-cinq figures')
for name,data in F.SPECS.items():
 code=F.FIGURES[name];a,b=data['a'],data['b']
 egal(value(data['initial']),a,0,name+' départ')
 egal(value(data['bottom']),b,0,name+' retrait')
 egal(value(data['available']),a,0,name+' groupes avant retrait')
 egal(value(data['result']),a-b,0,name+' résultat')
 if name.startswith('ex'):
  k=int(re.search(r'ex(\d+)',name)[1]);ident=list(CASES)[k-1]
  ok((a,b)==CASES[ident][:2],name+' correspondance avec le texte')
 if name.endswith('_en'):
  ok('Différence à calculer' in code and F.G not in code,name+' réponse masquée')
  ok(not data['cor'] and data['initial']==[a//p%10 for p in W],name+' départ sans échanges dévoilés')
 else:ok(data['cor'] and F.G in code,name+' correction complétée')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours et quatre figures')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche conforme')
egal(366+168,534,0,'contre-exemple de Noé')
