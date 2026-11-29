# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f390',ICI/'figures/figures.py')
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
IDS=[str(x) for x in range(5137,5146)]+['nouveau-1']
ANSWER=[['Le centimètre (cm).','1 cm.','8 cm.','7 cm.','Parce que le segment commence à 1 cm, et non à zéro.'],['100 cm.','1 000 m.','Le centimètre.','200 cm.','Non, seule l’écriture change.'],['La graduation zéro.','À la graduation 8 cm.','Avec un trait droit de A à B.','Une longueur de 8 cm.','3 cm.'],['200 cm.','147 cm.','300 cm.','305 cm.','Parce qu’il faut ajouter 5 cm, pas 50 cm.'],['Pour comparer des nombres de centimètres.','108 cm.','La bande A.','10 cm.','En alignant leurs débuts et en mesurant le dépassement.'],['Non.','Non.','6 cm < longueur < 7 cm.','Non, il serait trop court.','Il mesure entre 6 et 7 cm, sans être égal à l’une de ces limites.'],['136 cm.','Une soustraction : 136 − 48.','96 cm.','88 cm.','48 cm et 88 cm reconstituent bien 136 cm.'],['École → mairie → piscine.','700 m.','100 m.','800 m.','200 m.'],['Le centimètre (cm).','Le mètre (m).','Le kilomètre (km).','Environ 20 cm.','En mesurant sa largeur avec une règle.'],['Départ : 2 cm ; arrivée : 9 cm.','7 cm.','125 cm.','118 cm.',r'$118+7=125$ : les deux morceaux reconstituent 125 cm.']]
for a,b,z in [(8,-1,7),(9,-3,6),(8,-5,3),(100,100,200),(100,47,147),(300,5,305),(100,8,108),(108,-98,10),(98,10,108),(136,-40,96),(96,-8,88),(48,88,136),(450,350,800),(400,300,700),(50,50,100),(700,100,800),(1000,-800,200),(800,200,1000),(9,-2,7),(100,25,125),(125,-7,118),(118,7,125)]:egal(a+b,z,0,'calcul indépendant de longueur')
for m,cm,z in [(1,0,100),(2,0,200),(3,0,300),(1,47,147),(3,5,305),(1,8,108),(1,25,125)]:egal(100*m+cm,z,0,'conversion indépendante')
ok(6<6.5<7 and not 6<5<7,'encadrement strict, exemple et contre-exemple')
def algebra(formule):
 f=formule.replace(r'\,','')
 f=re.sub(r'(\d+)\\\s*\\text\{(cm|km|m)\}',lambda m:'('+m[1]+'*'+str({'cm':1,'m':100,'km':100000}[m[2]])+')',f)
 return re.sub(r'\s','',f.replace(r'\times','*'))
relations=0
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=algebra(formule);ok(re.fullmatch(r'[\d+*()/=.-]+',f) is not None,'formule reconnue avec unités '+f)
 for left,right in zip(f.split('='),f.split('=')[1:]):
  ok(S.simplify(S.sympify(left)-S.sympify(right))==0,'égalité imprimée et unités '+f);relations+=1
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes égalités et relations d’unités recalculées')
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'ordre et identifiants conservés')
for k,block in enumerate(blocks):
 ident=IDS[k];en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 answers=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S);sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 ok(len(answers)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(answers==ANSWER[k],ident+' cinq réponses vérifiées indépendamment')
 ok(answers==sol,ident+' solutions identiques aux résultats')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 imageq=[4,4,2,4,3,1,4,4,4,4][k]
 ok('[IMAGE_2]' in re.split(r'^## Question \d+ : ',et,flags=re.M)[imageq],ident+' image à la bonne question')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'neuf anciens exercices conservés')
ok(len(F.FIGURES)==25,'vingt-cinq figures')
for name,data in F.SPECS.items():
 code=F.FIGURES[name];kind=data['kind']
 if kind=='ruler':
  start,end=(0,8) if name.startswith('ex3_') else (2,9) if name=='ex10_en' else (1,8)
  ok((data['start'],data['end'])==(start,end),name+' repères du texte')
  egal(data['length'],end-start,0,name+' longueur indépendante')
  for left,right in zip(data['ticks'],data['ticks'][1:]):egal(right-left-data['U'],0,8,name+' intervalles réguliers')
  ok(data['visible']==(name!='ex3_en'),name+' construction sans réponse')
  if data['cor']:ok(str(end-start)+' cm' in code,name+' cote corrigée')
 elif kind=='convert':
  expected=(1,0,100) if name=='c_metre' else (2,0,200) if name.startswith('ex2_') else (3,5,305)
  ok((data['m'],data['cm'],data['total'])==expected,name+' données de conversion')
  egal(data['m']*100+data['cm'],data['total'],0,name+' relation m cm')
  if not data['cor']:ok('? cm' in code and str(data['total'])+' cm' not in code,name+' conversion masquée')
 elif kind=='compare':
  ok((data['small'],data['large'],data['gap'])==(98,108,10),name+' données des bandes')
  egal(data['L']-data['W']*98/108,0,8,name+' échelle commune')
  if not data['cor']:ok('Écart : ? cm' in code and '108 cm' not in code,name+' conversion et écart masqués')
 elif kind=='cut':
  expected=(125,7,118) if name=='ex10_cor' else (136,48,88)
  ok((data['total'],data['removed'],data['rest'])==expected,name+' données de coupe')
  egal(data['removed']+data['rest'],data['total'],0,name+' reconstitution')
  egal(data['X']-data['W']*data['removed']/data['total'],0,8,name+' proportions des morceaux')
  if not data['cor']:ok('? cm' in code and str(data['rest'])+' cm' not in code,name+' reste masqué')
 elif kind=='route':
  ok((data['a'],data['b'],data['total'],data['missing'])==(450,350,800,200),name+' données du trajet')
  egal(data['X']-data['W']*450/800,0,8,name+' étapes proportionnelles')
  if not data['cor']:ok('Total : ? m' in code and '800 m' not in code,name+' total masqué')
 elif kind=='interval':
  ok((data['lo'],data['hi'])==(6,7),name+' limites du texte')
  ok(data['lo']<data['example']<data['hi'],name+' extrémité strictement entre les limites')
  ok('Un exemple' in code and '6,5' not in code,name+' aucune précision numérique ajoutée')
 elif kind=='units':
  ok(data['units']==['cm','m','km'],name+' unités adaptées')
  if not data['cor']:ok(code.count('?')==3,name+' unités masquées')
 else:ok(False,name+' type inconnu')
 if data['cor']:ok(F.G in code,name+' correction en vert')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet quatre figures')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche complète')
