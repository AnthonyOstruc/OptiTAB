# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f384',ICI/'figures/figures.py')
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
EXPECTED=[(125,153,28,'large'),(196,238,42,'gap'),(175,221,46,'large'),(226,304,78,'small'),(95,140,45,'gap'),(125,125,0,'gap'),(38,50,12,'large'),(54,63,9,'small'),(185,240,55,'gap'),(86,103,17,'gap')]
IDS=['5083','5084','5085','5086','5087','5088','5089','5090','5091','nouveau-1']
FIRST=['Noé.','L’école de 238 élèves.','Le bac rouge.','Mila.','La ficelle de 140 cm.','Les deux collections sont égales.','L’autre jeu.','Lina.','A.','L’équipe B.']
LAST=[23,37,41,73,40,5,7,4,50,12]
for k,(small,large,gap,unknown) in enumerate(EXPECTED):
 egal(large-small,gap,0,'écart indépendant')
 egal(small+gap,large,0,'grande quantité')
 egal(large-gap,small,0,'petite quantité')
 if gap:
  egal(large-(small+5),LAST[k],0,'petite plus cinq')
  egal(gap-5,LAST[k],0,'variation écart')
  ok(small+5<large,'ordre conservé après ajout de cinq')
 else:egal(small+5-large,5,0,'égalité rompue par ajout')
for a,b,z in [(125,20,145),(145,8,153),(196,4,200),(200,38,238),(175,40,215),(215,6,221),(304,-70,234),(234,-8,226),(95,5,100),(100,40,140),(38,10,48),(48,2,50),(63,-10,53),(53,1,54),(185,15,200),(200,40,240),(86,14,100),(100,3,103),(130,28,158)]:egal(a+b,z,0,'étape de calcul indépendante')
relations=0
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=re.sub(r'\s','',formule.replace(r'\times','*').replace(r'\,',''))
 if '=' not in f:continue
 parts=f.split('=')
 for left,right in zip(parts,parts[1:]):
  ok(re.fullmatch(r'[\d+*()-]+',left) is not None and re.fullmatch(r'[\d+*()-]+',right) is not None,'égalité numérique reconnue')
  egal(int(S.sympify(left)),int(S.sympify(right)),0,'égalité imprimée '+f);relations+=1
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités imprimées recalculées')
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok(len(blocks)==10,'dix exercices')
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'ordre des exercices')
for k,block in enumerate(blocks):
 ident=IDS[k];small,large,gap,unknown=EXPECTED[k]
 en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 answers=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S)
 sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 ok(len(answers)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(answers==sol,ident+' résultats identiques aux solutions')
 ok(answers[0]==FIRST[k],ident+' grande quantité identifiée')
 clean=[s.replace('$','').replace(' ','') for s in answers]
 calc=(f'{small}+{gap}' if unknown=='large' else f'{large}-{gap}' if unknown=='small' else f'{large}-{small}')
 if ident=='5091':ok(answers[1]=='Combien A possède-t-il de cartes de plus que B ?','question inventée cohérente')
 else:ok(clean[1]==calc+'.',ident+' opération adaptée')
 result={'large':large,'small':small,'gap':gap}[unknown]
 egal(int(re.match(r'(\d+)',clean[2])[1]),result,0,ident+' résultat demandé')
 ok(clean[3]==f'{small}+{gap}={large}.',ident+' comparaison vérifiée')
 egal(int(re.match(r'(\d+)',clean[4])[1]),LAST[k],0,ident+' nouvel écart')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 ok('[IMAGE_1]' in en and '[IMAGE_2]' not in en,ident+' image énoncé')
 sec3=re.split(r'^## Question \d+ : ',et,flags=re.M)[3]
 ok('[IMAGE_2]' in sec3,ident+' schéma question de calcul')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'identifiants existants conservés')
course={'c_noe':EXPECTED[0],'c_zoe':EXPECTED[3],'c_ecoles':EXPECTED[1],'c_egalite':EXPECTED[5],'f_zoe':EXPECTED[3]}
ok(len(F.FIGURES)==25,'vingt-cinq figures')
for name,data in F.SPECS.items():
 code=F.FIGURES[name]
 expected=EXPECTED[int(re.match(r'ex(\d+)',name)[1])-1] if name.startswith('ex') else course[name]
 small,large,gap,unknown=expected
 ok((data['small'],data['large'],data['gap'],data['unknown'])==expected,name+' données du texte')
 W=data['width'];L=data['smallwidth']
 egal(L/W-small/large,0,6,name+' longueurs proportionnelles')
 egal((W-L)/W-gap/large,0,6,name+' dépassement proportionnel à écart')
 ok(code.count('rectangle')==2,name+' deux barres réellement dessinées')
 rect=re.findall(r'\(0,([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\)',code)
 ok(len(rect)==2,name+' deux barres avec début aligné')
 ok(abs(float(rect[0][1])-L)<1e-6 and abs(float(rect[1][1])-W)<1e-6,name+' coordonnées imprimées exactes')
 egal(abs(float(rect[0][2])-float(rect[0][0]))-abs(float(rect[1][2])-float(rect[1][0])),0,6,name+' même épaisseur')
 if data['cor']:
  ok(f'{small} + {gap} = {large}' in code,name+' comparaison imprimée exacte')
  ok(F.G in code,name+' réponse en vert')
 else:
  ok(code.count('?')==1,name+' une inconnue masquée')
  ok(F.G not in code,name+' aucune réponse en vert')
  if unknown=='gap':ok(f'Écart : {gap} ' not in code,name+' écart absent')
  elif unknown=='small':ok(data['names'][0]+' : '+str(small) not in code,name+' petite quantité absente')
  else:ok(data['names'][1]+' : '+str(large) not in code,name+' grande quantité absente')
 if gap==0:egal(L,W,6,name+' égalité représentée exactement')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet et quatre figures')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche complète')
