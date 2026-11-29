# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f383',ICI/'figures/figures.py')
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
EXPECTED=[(360,145,215,2),(412,238,174,0),(500,367,133,2),(243,186,57,0),(302,254,48,1),(125,89,36,2),(363,278,85,0),(510,384,126,0),(165,140,25,0),(340,305,35,1)]
IDS=['5074','5075','5076','5077','5078','5079','5080','5081','5082','nouveau-1']
for total,left,right,unknown in EXPECTED:
 egal(left+right,total,0,'tout indépendant')
 egal(total-left,right,0,'partie droite')
 egal(total-right,left,0,'partie gauche')
for a,b,z in [(215,-10,205),(238,8,246),(246,174,420),(133,-20,113),(367,20,387),(387,113,500),(243,-50,193),(254,50,304),(89,-10,79),(36,10,46),(46,79,125),(363,-350,13),(350,13,363),(510,-100,410),(165,-30,135),(305,40,345)]:egal(a+b,z,0,'variante indépendante')
relations=0
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=re.sub(r'\s','',formule.replace(r'\times','*').replace(r'\,',''))
 if '=' not in f:continue
 parts=f.split('=')
 for left,right in zip(parts,parts[1:]):
  ok(re.fullmatch(r'[\d+*()-]+',left) is not None and re.fullmatch(r'[\d+*()-]+',right) is not None,'égalité numérique reconnue')
  egal(int(S.sympify(left)),int(S.sympify(right)),0,'égalité imprimée '+f);relations+=1
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités recalculées')
FIRSTCALC={'5074':r'$360-145$.','5075':r'$238+174$.','5076':r'$500-367$.','5077':r'$186+57$.','5078':r'$302-48$.','5079':r'$125-89$.','5081':r'$384+126$.','nouveau-1':r'$340-35$.'}
LASTVALUES={'5074':205,'5075':420,'5076':113,'5077':193,'5078':304,'5079':79,'5081':410,'5082':135,'nouveau-1':345}
INITIAL={'5074':215,'5075':412,'5076':133,'5077':243,'5078':254,'5079':36,'5080':363,'5081':510,'5082':165,'nouveau-1':305}
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok(len(blocks)==10,'dix exercices')
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'ordre des exercices')
for block in blocks:
 ident=re.search(r'^Id: (\S+)',block,re.M)[1]
 en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 answers=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S)
 sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 ok(len(answers)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(answers==sol,ident+' résultats identiques aux solutions')
 # Les dollars entourant les entiers sont conservés pour les réponses existantes.
 clean=[s.replace('$','') for s in answers]
 if ident=='5080':
  ok(answers[0]=='Il faut comparer 350 au total des deux collections.','toutes les photos à comparer')
  ok(str(INITIAL[ident]) in clean[1],'total des photos')
  ok(answers[2]=='Non, l’album ne suffit pas.','capacité insuffisante')
  ok(clean[3]=='13 places.','places manquantes')
  ok(answers[4]=='13 places supplémentaires permettent de ranger les 363 photos.','contrôle capacité')
 elif ident=='5082':
  ok(answers[0]=='140 représente le nombre d’objets qui restent.','rôle du reste')
  ok(answers[1]=='J’ai donné 25 cartes et il m’en reste 140. Combien en avais-je au départ ?','histoire cohérente')
  ok(str(INITIAL[ident]) in clean[2],'départ reconstitué')
  ok('165' in clean[3],'départ vérifié')
 else:
  ok(answers[1].replace(' ','')==FIRSTCALC[ident].replace(' ',''),ident+' opération choisie')
  ok(str(INITIAL[ident]) in clean[2],ident+' quantité cherchée calculée')
  total,left,right,unknown=EXPECTED[IDS.index(ident)]
  expectedcalc=(f'{total}-{right}={left}' if unknown==0 else (f'{left}+{right}={total}' if unknown==1 else f'{right}+{left}={total}'))
  ok(expectedcalc in clean[3].replace(' ',''),ident+' contrôle inverse')
  direction='plus grande' if unknown==0 else 'plus petite'
  ok(direction in answers[0],ident+' taille relative de la quantité cherchée')
 if ident in LASTVALUES:ok(str(LASTVALUES[ident]) in clean[4],ident+' variante exacte')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 ok('[IMAGE_1]' in en and '[IMAGE_2]' not in en,ident+' image énoncé')
 sec3=re.split(r'^## Question \d+ : ',et,flags=re.M)[3]
 ok('[IMAGE_2]' in sec3,ident+' schéma à la question de calcul')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'tous les identifiants existants conservés')
course={'c_partie':EXPECTED[0],'c_total':EXPECTED[1],'c_don':EXPECTED[3],'c_recu':EXPECTED[4],'f_partie':EXPECTED[0]}
ok(len(F.FIGURES)==25,'vingt-cinq figures')
for name,data in F.SPECS.items():
 code=F.FIGURES[name]
 expected=EXPECTED[int(re.match(r'ex(\d+)',name)[1])-1] if name.startswith('ex') else course[name]
 total,left,right,unknown=expected
 ok((data['total'],data['left'],data['right'],data['unknown'])==expected,name+' données du texte')
 egal(left+right,total,0,name+' tout et parties')
 W=data['width'];cut=data['cut'];rects=data['rectangles']
 egal(cut/W-left/total,0,6,name+' partie gauche proportionnelle')
 egal((W-cut)/W-right/total,0,6,name+' partie droite proportionnelle')
 ok(rects[0][2]==rects[1][0] and rects[0][0]==0 and rects[1][2]==W,name+' réunion sans recouvrement')
 ok(code.count('rectangle')==3,name+' tout et deux parties dessinés')
 if data['cor']:
  ok(f'{left} + {right} = {total}' in code,name+' vérification imprimée')
  ok(F.G in code,name+' réponse en vert')
 else:
  ok(code.count('?')==1,name+' une inconnue masquée')
  ok(F.G not in code,name+' pas de réponse en vert')
  sought=[total,left,right][unknown]
  ok('{'+str(sought)+'};' not in code,name+' réponse absente des étiquettes')
 if name.startswith('ex7_'):
  ok(data['capacity']==350,name+' capacité album')
  if data['cor']:ok('363 − 350 = 13 places' in code,name+' manque exact')
 else:ok(data['capacity'] is None,name+' pas de capacité ajoutée')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet et quatre figures')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche complète')
