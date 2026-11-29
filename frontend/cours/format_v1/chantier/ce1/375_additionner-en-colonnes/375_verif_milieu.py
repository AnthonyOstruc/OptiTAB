# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('fig375',ICI/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
ok(not any(c in TOUT for c in ['\t','\b','\f']),'aucun antislash LaTeX corrompu')
# Réponses attendues saisies séparément du générateur.
CASES={
'5002':([234,125],359,(9,0),(5,0),125,369),
'5004':([405,78],483,(3,1),(8,0),78,493),
'5003':([368,247],615,(5,1),(1,1),247,625),
'5007':([642,358],1000,(0,1),(0,1),358,990),
'5006':([579,321],900,(0,1),(0,1),321,910),
'5005':([186,47,238],471,(1,2),(7,1),285,481),
'5010':([234,7],241,(1,1),(4,0),7,251),
'5008':([278,146],424,(4,1),(2,1),146,434),
'5009':([185,76,239],500,(0,2),(0,2),315,510),
'nouveau-1':([307,286],593,(3,1),(9,0),286,603)}
relations=0;trous=0
def arith(texte,ident=None):
 global relations,trous
 for m in re.finditer(r'\$\$(.*?)\$\$|\$([^$\n]+)\$',texte,re.S):
  f=(m[1] if m[1] is not None else m[2]).replace(r'\times','*')
  parts=f.split('=')
  if len(parts)<2:continue
  if r'\ldots' in f:
   ok(ident in CASES,'addition à trou connue')
   match=re.fullmatch(r'\s*(\d+)\s*\+\s*\\ldots\s*=\s*(\d+)\s*',f)
   ok(match is not None,'syntaxe de l’addition à trou')
   a,z=map(int,match.groups());answer=CASES[ident][4]
   egal(z-a,answer,0,'complément imprimé '+ident)
   parts=[p.replace(r'\ldots',str(answer)) for p in parts];trous+=1
  for a,b in zip(parts,parts[1:]):
   egal(int(S.sympify(a)),int(S.sympify(b)),0,'égalité imprimée '+f);relations+=1
arith(COURS);arith(FICHE)
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok(len(blocks)==10,'dix exercices')
for b in blocks:
 ident=re.search(r'^Id: (\S+)',b,re.M)[1];arith(b,ident)
 nums,total,u,d,missing,near=CASES[ident]
 en=b.split('Énoncé:')[1].split('Étapes:')[0];et=b.split('Étapes:')[1].split('Solution:')[0]
 res=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S)
 sol=re.findall(r'^\d+\. (.*)',b.split('Solution:')[1],re.M)
 ok(len(res)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(res==sol,ident+' résultat et solution identiques')
 eq='+'.join(map(str,nums))+'='+str(total)
 ok('$'+eq+'$' in res[0],ident+' somme première imprimée')
 ok(tuple(map(int,re.findall(r'\d+',res[1])))==u,ident+' unités et report imprimés')
 ok(tuple(map(int,re.findall(r'\d+',res[2])))==d,ident+' dizaines et report imprimés')
 ok(res[3]==f'Le nombre manquant est {missing}.',ident+' complément imprimé')
 change=-10 if ident=='5007' else 10
 ok(res[4]==f'${nums[0]}+{missing+change}={near}$.',ident+' somme voisine imprimée')
 egal(sum(nums),total,0,ident+' somme recalculée')
 egal(sum(nums[1:]),missing,0,ident+' complément recalculé')
 egal(sum(nums)+change,near,0,ident+' effet de dix de plus ou de moins')
 us=sum(n%10 for n in nums);ds=sum(n//10%10 for n in nums)+us//10
 ok(divmod(us,10)==(u[1],u[0]),ident+' échange des unités')
 ok(divmod(ds,10)==(d[1],d[0]),ident+' échange des dizaines')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
ok(trous==10,'dix additions à trou vérifiées')
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités imprimées sont recalculées')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(CASES)-{'nouveau-1'},'tous les identifiants existants conservés')

# Figures : contrôler les chiffres à leur position et la valeur des reports.
ok(len(F.FIGURES)==26,'vingt-six figures')
course={'c_alignement':[405,78],'c_sans_retenue':[234,125],'c_deux_retenues':[386,257],'c_trois_nombres':[186,47,238],'c_mille':[642,358],'f_retenues':[386,257]}
order=list(CASES)
for name,data in F.SPECS.items():
 nums=CASES[order[int(re.search(r'ex(\d+)',name)[1])-1]][0] if name.startswith('ex') else course[name]
 ok(data['nums']==nums,name+' nombres du texte')
 egal(data['total'],sum(nums),0,name+' résultat')
 carry=0;out={}
 for row,p in zip(data['rows'],[1,10,100]):
  ds=[n//p%10 for n in nums];subtotal=sum(ds)+carry
  ok(row['power']==p and row['digits']==ds,name+' bons chiffres au bon rang')
  egal(row['incoming'],carry,0,name+' report entrant')
  egal(row['total'],subtotal,0,name+' total de colonne')
  egal(row['digit'],subtotal%10,0,name+' chiffre restant')
  carry=subtotal//10
  egal(row['outgoing'],carry,0,name+' report sortant')
  if carry:out[p*10]=carry
 ok(data['carries']==out,name+' reports placés dans les colonnes d’arrivée')
 code=F.FIGURES[name]
 if name.endswith('_en'):
  ok(not data['cor'] and F.G not in code and 'Somme à calculer' in code,name+' énoncé sans réponse')
 if name.endswith('_cor'):
  ok(data['cor'] and F.G in code,name+' corrigé complété')
 # Les coordonnées horizontales sont un multiple de 1,3 cm pour chaque rang.
 for k,n in enumerate(nums):
  for j,p in enumerate([1000,100,10,1]):
   if n>=p:ok(f'({j*1.3:.5f},{-k*.8:.5f})' in code,name+' chiffre aligné')
ok(F.SPECS['c_mille']['carries'][1000]==1,'dix centaines reportées en un millier')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==5,'cours et cinq figures')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche conforme')
