# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f386',ICI/'figures/figures.py')
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
IDS=['5101','5102','5103','5104','5105','5106','5107','5108','5109','nouveau-1']
EXPECTED=[(36,4,9,0,'partage','cartes','9 cartes par enfant.'),(54,6,9,0,'groupes','enfants','9 équipes.'),(80,10,8,0,'partage','perles','8 perles par part.'),(120,10,12,0,'groupes','cartes','12 paquets.'),(25,10,2,5,'tout','photos','3 pages.'),(41,6,6,5,'groupes','œufs','6 boîtes.'),(150,5,30,0,'partage','cartes','30 cartes par groupe.'),(189,10,18,9,'tout','images','19 pages.'),(75,6,12,3,'groupes','œufs','12 boîtes.'),(27,4,6,3,'partage','billes','6 billes par sachet.')]
for n,f,q,reste,mode,unit,answer in EXPECTED:
 egal(f*q+reste,n,0,'collection reconstituée indépendamment')
 ok(0<=reste<f,'reste inférieur au facteur fixé')
 ok(f*(q+1)>n,'groupe ou tour supplémentaire impossible')
 egal(n-f*q,reste,0,'soustraction du reste')
relations=0
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=re.sub(r'\s','',formule.replace(r'\times','*'))
 if '=' not in f:continue
 for left,right in zip(f.split('='),f.split('=')[1:]):
  ok(re.fullmatch(r'[\d+*()-]+',left) is not None and re.fullmatch(r'[\d+*()-]+',right) is not None,'égalité numérique reconnue')
  egal(int(S.sympify(left)),int(S.sympify(right)),0,'égalité imprimée '+f);relations+=1
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités recalculées')
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'ordre et conservation des identifiants')
for k,block in enumerate(blocks):
 n,f,q,reste,mode,unit,answer=EXPECTED[k];ident=IDS[k]
 en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 a=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S)
 sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 expect=['Le contenu d’une part.' if mode=='partage' else 'Le nombre de groupes.',rf'${q}\times{f}={q*f}$.',f'{reste} {unit} restent.',answer,rf'${q}\times{f}+{reste}={n}$.']
 ok(a==expect,ident+' cinq réponses recalculées avec leur rôle')
 ok(a==sol,ident+' solution identique aux résultats')
 ok(len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 ok('[IMAGE_2]' in re.split(r'^## Question \d+ : ',et,flags=re.M)[4],ident+' image dans la réponse adaptée')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'neuf anciens exercices conservés')
course={'c_partage':0,'c_equipes':1,'c_oeufs':5,'c_photos':4,'f_partage':0}
ok(len(F.FIGURES)==25,'vingt-cinq figures')
for name,d in F.SPECS.items():
 k=int(re.match(r'ex(\d+)',name)[1])-1 if name.startswith('ex') else course[name]
 n,f,q,reste,mode,unit,answer=EXPECTED[k];code=F.FIGURES[name]
 ok((d['total'],d['fixed'],d['mode'],d['unit'])==(n,f,mode,unit),name+' données du texte')
 egal(d['q'],q,0,name+' quantité recherchée')
 egal(d['r'],reste,0,name+' reste')
 egal(d['used'],q*f,0,name+' objets groupés')
 egal(d['left']*d['right'],q*f,0,name+' produit du schéma')
 ok(code.count('rectangle')==2 and code.count('->')==2,name+' deux facteurs liés au produit')
 ok('sans échelle' in code,name+' organisation annoncée')
 if d['cor']:
  ok(f'{q*f} + {reste} = {n}' in code,name+' contrôle affiché exact')
  ok(F.G in code,name+' résultats en vert')
 else:
  ok(code.count('?')==3,name+' inconnue produit et reste masqués')
  ok(F.G not in code,name+' aucune réponse colorée')
  ok('Objets groupés : ?' in code and 'Objets restants : ?' in code,name+' résultats non donnés')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet quatre figures')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche complète')
