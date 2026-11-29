# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('fig373',ICI/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
ok(not any(c in TOUT for c in ['\t','\b','\f']),'aucun antislash LaTeX corrompu')
relations=0
for m in re.finditer(r'\$\$(.*?)\$\$|\$([^$\n]+)\$',TOUT,re.S):
 f=(m[1] if m[1] is not None else m[2]).replace(r'\times','*')
 parts=f.split('=')
 if len(parts)<2:continue
 for a,b in zip(parts,parts[1:]):
  egal(int(S.sympify(a)),int(S.sympify(b)),0,'égalité imprimée '+f);relations+=1
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités imprimées sont recalculées')

EXPECTED={
'4984':[[2],[],[],[],[]],
'4985':[[62],[62],[64],[70],[7]],
'4986':[[100],[98],[99],[5],[101]],
'4987':[[3],[],[],[],[]],
'4988':[[155,165],[125,135,145,155],[175],[5],[175,165]],
'4989':[[32,64],[2,4,8,16],[128],[6],[128,64]],
'4990':[[23],[1,3,5,7],[25],[12],[25,23]],
'4991':[[16,22],[1,2,4,7],[29],[7],[29,22]],
'4992':[[63],[36],[100],[36],[64]],
'nouveau-1':[[3],[30],[31],[10,30],[21,31]]}
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b];results={}
ok(len(blocks)==10,'dix exercices')
for b in blocks:
 ident=re.search(r'^Id: (\S+)',b,re.M)[1]
 en=b.split('Énoncé:')[1].split('Étapes:')[0]
 et=b.split('Étapes:')[1].split('Solution:')[0]
 res=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S);results[ident]=res
 sol=re.findall(r'^\d+\. (.*)',b.split('Solution:')[1],re.M)
 ok(len(res)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(res==sol,ident+' solutions identiques mot pour mot')
 for j,(text,att) in enumerate(zip(res,EXPECTED[ident]),1):ok(list(map(int,re.findall(r'\d+',text)))==att,f'{ident} Q{j} nombres exacts')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' résultat avant erreur')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(EXPECTED)-{'nouveau-1'},'tous les identifiants en ligne conservés')

def lettre(p,rang):return p[(rang-1)%len(p)]
for ident,p,rangs,att in [('4984','AB',[39,38,40,41],list('ABBA')),('4987','ABC',[60,59,61,63],list('CBAC'))]:
 ok([lettre(p,r) for r in rangs]==att,ident+' lettres recalculées')
 ok([s.removeprefix('La lettre ').rstrip('.') for s in results[ident][1:]]==att,ident+' lettres écrites')
ok('A B : 2 lettres.'==results['4984'][0] and 'A B C : 3 lettres.'==results['4987'][0],'longueur des motifs')
ok(lettre('AAB',30)=='B' and lettre('AAB',31)=='A','fanions : rangs 30 et 31')
ok(results['nouveau-1'][1]=='Au rang 30, on trouve B.' and results['nouveau-1'][2]=='Au rang 31, on trouve A.','fanions : lettres écrites')
fanions=''.join(lettre('AAB',r) for r in range(1,32))
egal(fanions[:30].count('B'),10,0,'dix B dans les trente premières places')
egal(fanions.count('A'),21,0,'vingt et un A dans les trente et une places')

# Règles des suites, sans formule hors du niveau CE1 dans les textes.
seq10=[125+10*j for j in range(6)];ok(seq10==[125,135,145,155,165,175],'pas de dix')
double=[2]
for _ in range(6):double.append(double[-1]*2)
ok(double==[2,4,8,16,32,64,128],'double à chaque rang')
odd=[1+2*j for j in range(13)];ok(odd==[1,3,5,7,9,11,13,15,17,19,21,23,25],'pas de deux')
grow=[1]
for step in range(1,8):grow.append(grow[-1]+step)
ok(grow==[1,2,4,7,11,16,22,29],'pas successifs de un à sept')
for total,rank,before,after in [(70,63,62,7),(105,100,99,5),(100,37,36,63),(100,36,35,64),(30,24,23,6),(30,23,22,7)]:
 egal(rank-1,before,0,'personnes devant');egal(total-rank,after,0,'personnes derrière');egal(before+1+after,total,0,'file entière')
ok([lettre('RST',r) for r in [23,24,25,26]]==list('STRS'),'cours et fiche : voisinage du rang 25')
ok([2,3,5,8,12,17,23]==[2]+[2+sum(range(1,j+1)) for j in range(1,7)],'cours : pas croissants depuis deux')
ok([3*2**j for j in range(5)]==[3,6,12,24,48],'cours : doubles depuis trois')
ok([210+10*j for j in range(5)]==[210,220,230,240,250],'cours : pas de dix depuis 210')

# Figures : rangs et lettres sont liés par le motif, comptes liés au total réel.
ok(len(F.FIGURES)==25,'25 figures')
for name,recs in F.SPECS.items():
 for item in recs:
  kind=item['kind']
  if kind=='motif':
   p=item['pattern'];indices=item['indices']
   ok(item['letters']==[lettre(p,r) for r in indices],name+' lettres calculées par rang')
   ok(all(b-a==1 for a,b in zip(indices,indices[1:])),name+' rangs consécutifs')
  elif kind=='file':
   ok(item['before']==item['rank']-1,name+' devant')
   ok(item['before']+1+item['after']==item['total'],name+' trois parties distinctes')
  elif kind=='seq':
   values=item['values'];ok(all(0<=v<=1000 for v in values),name+' valeurs CE1')
   if item['steps'] is not None:ok([b-a for a,b in zip(values,values[1:])]==item['steps'],name+' pas dessinés')
   if not item['cor']:ok(F.FIGURES[name].count('{?}')==len(values)-len(item['known']),name+' cases inconnues sans réponse')
  elif kind=='rank':ok(item['count']==8 and item['target']==5,name+' rang de X')
for k in range(1,11):
 ok('otGreenDark' not in F.FIGURES[f'ex{k}_en'],f'ex{k} aucune réponse verte dans l’énoncé')
 ok('otGreenDark' in F.FIGURES[f'ex{k}_cor'],f'ex{k} corrigé complété en vert')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours développé et illustré')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche complète')
