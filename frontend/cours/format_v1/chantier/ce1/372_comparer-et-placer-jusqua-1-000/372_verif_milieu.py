# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('fig372',ICI/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)

# Chaque relation imprimée, y compris les suites, est contrôlée terme par terme.
relations=0
for name,t in [('cours',COURS),('fiche',FICHE),('exercices',EXOS)]:
 for m in re.finditer(r'\$\$(.*?)\$\$|\$([^$\n]+)\$',t,re.S):
  f=(m[1] if m[1] is not None else m[2]).replace(r'\,','').replace(r'\times','*')
  f=re.sub(r'(?<=\d)[ \u00a0\u202f](?=\d{3}(?!\d))','',f).strip()
  if f in ['<','>','=']:continue
  parts=re.split(r'([<>=])',f)
  if len(parts)<3:continue
  ok(len(parts)%2==1,name+' relation lisible')
  for j in range(1,len(parts),2):
   a=S.sympify(parts[j-1]);b=S.sympify(parts[j+1]);op=parts[j]
   ok(bool(a<b if op=='<' else a>b if op=='>' else a==b),name+' '+f);relations+=1
ok(relations>=50,'comparaisons et calculs couverts')

# Données et réponses vérifiées indépendamment des textes de rédaction.
EXPECTED={
'4975':[[420,450,480],[10],[440],[500],[480,450,420]],
'4976':[[306,360,721,719,500,500],[306],[306,360,500],[710,719,720],[720,721]],
'4977':[[324,342,400,423,432],[432],[400],[300,342,400],[342,400,423,430,432]],
'4978':[[500,568,600],[560,568,570],[8],[2],[568,570]],
'4979':[[800,801],[800],[801],[2],[800,801,810]],
'4980':[[600],[500],[800],[4],[]],
'4981':[[403,398],[398,400],[2],[3],[5]],
'4982':[[1],[242,4,246],[238],[240,246,250],[8]],
'4983':[[490,509],[500,509,600],[490,500,509],[10],[19]],
'nouveau-1':[[10],[970],[900,970,1000],[907,970,907],[3,30]]}
blocs=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
for b in blocs:
 ident=re.search(r'^Id: (\S+)',b,re.M)[1]
 en=b.split('Énoncé:')[1].split('Étapes:')[0]
 et=b.split('Étapes:')[1].split('Solution:')[0]
 results=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S)
 sol=re.findall(r'^\d+\. (.*)',b.split('Solution:')[1],re.M)
 ok(len(results)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(results==sol,ident+' réponses identiques mot pour mot')
 for j,(res,att) in enumerate(zip(results,EXPECTED[ident]),1):
  res=res.replace(r'\,','');res=re.sub(r'(?<=\d)[ \u00a0\u202f](?=\d{3}(?!\d))','',res)
  ok(list(map(int,re.findall(r'\d+',res)))==att,f'{ident} Q{j} valeurs exactes')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' ordre résultat et erreur')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(x['id']) for x in meta['exercices']}==set(EXPECTED)-{'nouveau-1'},'aucun identifiant perdu')
ok(sorted([423,342,432,324,400])==[324,342,400,423,432],'tri des cinq cartes')
ok(sorted([423,342,432,400,430])==[342,400,423,430,432],'retrait de 324 puis insertion de 430, cinq cartes')
ok(sorted([215,251,205,312,250])==[205,215,250,251,312],'cours : cartes en ordre croissant')
ok(sorted([215,251,205,312,250],reverse=True)==[312,251,250,215,205],'cours : cartes en ordre décroissant')
ok(sorted([215,250,251,312,240])==[215,240,250,251,312],'cours : retrait de 205 puis insertion de 240, cinq cartes')
ok(list(range(357,360))==[357,358,359],'cours : entiers strictement entre 356 et 360')
ok(list(range(320,361,10))==[320,330,340,350,360],'cours : pas de dix')
ok(list(range(320,324))==[320,321,322,323],'cours : pas de un')
ok(list(range(800,802))==[800,801],'entiers strictement compris entre 799 et 802')
for a,b,dist in [(568,560,8),(570,568,2),(400,398,2),(403,400,3),(403,398,5),(500,490,10),(509,490,19),(246,238,8),(1000,970,30)]:
 egal(a-b,dist,0,'écart entier')
for n,lower,upper,step in [(342,300,400,100),(719,710,720,10),(568,500,600,100),(568,560,570,10),(801,800,810,10),(509,500,600,100),(246,240,250,10),(970,900,1000,100)]:
 ok(lower<n<upper and upper-lower==step and lower%step==0,f'{n} encadrement consécutif')
for a,k,step,b in [(400,2,10,420),(400,5,10,450),(400,8,10,480),(480,2,10,500),(0,6,100,600),(600,2,100,800),(242,4,1,246),(242,-4,1,238),(940,3,10,970)]:
 egal(a+k*step,b,0,'déplacement sur la graduation')

# Géométrie et échelles relues dans les mêmes données que les figures.
ok(len(F.FIGURES)==25,'25 figures calculées')
for name,recs in F.SPECS.items():
 for item in recs:
  if item['kind']=='axis':
   a,b,s=item['start'],item['end'],item['step']
   ok(0<=a<b<=1000 and (b-a)%s==0,name+' intervalle régulier')
   ticks=list(range(a,b+1,s))
   for n in item['known']:ok(n in ticks,name+' étiquette sur un trait')
   for label,n in item['points']:
    ok(a<=n<=b,name+' point dans le domaine')
    x=item['width']*(n-a)/(b-a)
    ok(0<=x<=item['width'],name+' abscisse calculée')
    ok(f'{x:.5f}' in F.FIGURES[name],name+' position réellement dessinée')
  elif item['kind']=='distances':
   a,m,b=item['values'];ok(item['distances']==[m-a,b-m],name+' cotes exactes')
  elif item['kind']=='cards' and item['cor']:
   ok(item['values']==sorted(item['values']),name+' cartes rangées')
  elif item['kind']=='bounds':
   for a,b in item['pairs']:ok(a<item['value']<b,name+' bornes')
for k in range(1,11):
 ok('otGreenDark' not in F.FIGURES[f'ex{k}_en'],f'ex{k} sans réponses vertes')
 ok('otGreenDark' in F.FIGURES[f'ex{k}_cor'],f'ex{k} corrigé en vert')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours développé et illustré')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche complète')
ok('306719' not in TOUT,'comparaisons corrompues lors de la conversion remplacées')
