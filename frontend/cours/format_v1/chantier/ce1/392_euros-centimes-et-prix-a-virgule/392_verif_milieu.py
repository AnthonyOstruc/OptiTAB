# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f392',ICI/'figures/figures.py')
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
IDS=['5155','5156','5157','5158','5159','5160','5161','5162','5163','nouveau-1']
ANSWER=[['La pièce de 1 €.','65 centimes.','1 € et 65 centimes.','1,65 €.','165 centimes.'],['100 centimes.','240 centimes.','85 centimes.','0,85 €.','2,40 €.'],['4,05 €.','4,50 €.','9,00 €.','4,50 €.','45 centimes.'],['2,00 €.','1,90 €.','2,50 €.','1,90 €, puis 2 €, puis 2,05 €, puis 2,50 €.','10 centimes.'],['80 centimes.','Quatre pièces de 20 centimes.','3 pièces pour la première ; 4 pour la seconde.','Non, les deux valent 80 centimes.','20 centimes.'],['125 centimes.','75 centimes.','200 centimes.','2 €.','Oui, le total est exactement 2 €.'],['500 centimes.','380 centimes.','120 centimes.','1 € et 20 centimes, soit 1,20 €.','3,80 € et 1,20 € font bien 5 €.'],['245 centimes et 135 centimes.','380 centimes.','3,80 €.','120 centimes.','1,20 € de monnaie.'],['Non.','100 centimes.','Non, c’est moins d’un euro.','12 €.','Comparer les montants dans la même unité.'],['205 centimes et 95 centimes.','300 centimes, soit 3 €.','200 centimes, soit 2 €.','Oui, avec une pièce de 2 €.','3 € d’achats et 2 € de monnaie font 5 €.']]
for numbers,total in [([200,20,10,5],235),([100,50,10,5],165),([50,20,10],80),([20]*4,80),([125,75],200),([245,135],380),([205,95],300),([380,120],500),([300,200],500)]:egal(sum(numbers),total,0,'total indépendant en centimes')
for whole,part,rest in [(450,405,45),(200,190,10),(100,80,20),(500,380,120),(500,300,200)]:egal(whole-part,rest,0,'différence ou monnaie indépendante')
for cents,euros_entiers,rest,text in [(405,4,5,'4,05 €'),(450,4,50,'4,50 €'),(900,9,0,'9,00 €'),(85,0,85,'0,85 €'),(240,2,40,'2,40 €'),(200,2,0,'2,00 €'),(120,1,20,'1,20 €'),(205,2,5,'2,05 €'),(250,2,50,'2,50 €'),(380,3,80,'3,80 €'),(95,0,95,'0,95 €')]:
 egal(euros_entiers*100+rest,cents,0,'conversion indépendante '+text)
 ok(F.euros(cents)==text,'affichage contrôlé '+text)
ok(60<100 and 12>1,'raisonnement référence un euro pour douze euros et soixante centimes')
ok(sorted([250,205,190,200])==[190,200,205,250],'ordre indépendant des prix')

def algebra(formule):
 f=formule.replace(r'\,','')
 f=re.sub(r'(\d+)\\\s*\\text\{(€|c)\}',lambda m:'('+m[1]+'*'+str({'c':1,'€':100}[m[2]])+')',f)
 return re.sub(r'\s','',f.replace(r'\times','*'))
relations=0
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=algebra(formule);ok(re.fullmatch(r'[\d+*()/=.-]+',f) is not None,'formule reconnue '+f)
 for left,right in zip(f.split('='),f.split('=')[1:]):
  ok(S.simplify(S.sympify(left)-S.sympify(right))==0,'égalité imprimée et unités '+f);relations+=1
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes égalités imprimées recalculées')
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'ordre et identifiants conservés')
for k,block in enumerate(blocks):
 block=block.replace('\u00a0',' ')
 ident=IDS[k];en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 answers=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S);sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 ok(len(answers)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(answers==ANSWER[k],ident+' réponses contrôlées indépendamment')
 ok(answers==sol,ident+' résultats identiques aux solutions')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 iq=[4,5,4,4,4,3,3,3,4,2][k]
 ok('[IMAGE_2]' in re.split(r'^## Question \d+ : ',et,flags=re.M)[iq],ident+' image à la bonne question')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'neuf anciens identifiants conservés')
ok(len(F.FIGURES)==25,'vingt-cinq figures')
for name,data in F.SPECS.items():
 code=F.FIGURES[name];kind=data['kind']
 if kind=='coins':
  expected=[100,50,10,5] if name.startswith('ex1_') else [200,20,10,5]
  ok(data['values']==expected,name+' pièces du texte')
  egal(sum(data['values']),data['total'],0,name+' somme des pièces')
  ok(data['dx']>2*data['radius'],name+' pièces espacées')
  if not data['cor']:ok('Valeur totale à rechercher' in code and '1,65 €' not in code,name+' somme masquée')
 elif kind=='convert':
  ok((data['cents'],data['euros'],data['rest'])==(240,2,40),name+' données du prix')
  egal(data['euros']*100+data['rest'],data['cents'],0,name+' conversion')
  if not data['cor']:ok('? centimes' in code and '240 centimes' not in code,name+' conversion masquée')
 elif kind=='places':
  ok(data['values']==[405,450] and data['rests']==[5,50],name+' cinq et cinquante centimes')
  egal(data['values'][1]-data['values'][0],data['difference'],0,name+' écart quarante-cinq centimes')
  if not data['cor']:ok('est plus grand' not in code and '45 centimes' not in code and '4,05' not in code and '4,50' not in code,name+' écritures et comparaison masquées')
 elif kind=='rank':
  ok(data['values']==[250,205,190,200],name+' étiquettes du texte')
  ok(data['order']==[190,200,205,250],name+' ordre croissant')
  if not data['cor']:ok('À construire' in code,name+' ordre à rechercher')
 elif kind=='composition':
  ok(data['sets']==[[50,20,10],[20,20,20,20]],name+' pièces autorisées')
  ok(data['totals']==[80,80],name+' valeurs égales')
  if not data['cor']:ok('80 c' not in code and 'Autre composition à construire' in code and code.count('{20 c}')==1,name+' autre composition et égalité non données')
 elif kind=='purchase':
  expected=([125,75],None) if name.startswith('ex6_') else ([245,135],500) if name.startswith('ex8_') else ([205,95],500) if name.startswith('ex10_') else ([380],500)
  ok((data['prices'],data['payment'])==expected,name+' données des achats et du paiement')
  egal(sum(data['prices']),data['total'],0,name+' somme des achats')
  base=data['payment'] if data['payment'] is not None else data['total']
  numerator=data['total'] if data['payment'] is not None else data['prices'][0]
  egal(data['X']-data['W']*numerator/base,0,8,name+' bande proportionnelle')
  if data['payment'] is not None:
   egal(data['total']+data['change'],data['payment'],0,name+' contrôle de monnaie')
   if not data['cor']:ok('Rendu : ?' in code,name+' monnaie masquée')
  elif not data['cor']:ok('Total : ?' in code,name+' total masqué')
 elif kind=='units':
  ok((data['euros'],data['cents'],data['reference'])==(12,60,100),name+' données de comparaison')
  ok(data['cents']<data['reference'] and data['euros']>1,name+' justification de l’ordre')
  if not data['cor']:ok('montant le plus grand' not in code and '100 c' not in code,name+' conversion et résultat masqués')
 else:ok(False,name+' type inconnu')
 if data['cor']:ok(F.G in code,name+' correction en vert')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet quatre figures')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche conforme')
