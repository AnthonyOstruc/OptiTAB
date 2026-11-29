# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json,math
from fractions import Fraction
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f393',ICI/'figures/figures.py')
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
IDS=['5164','5165','5166','5167','5168','5169','5170','5171','5172','nouveau-1']
ANSWER=[['La grande aiguille.','15 minutes.','9 h 15.','11 h 30.','Parce qu’elle avance progressivement vers 12.'],['Trois quarts d’heure.','Sur le 9.','Entre 6 et 7.','Plus près du 7.','Sept heures moins le quart.'],['Sur le 12.','Sur le 4.','16 h.','Oui.','Quatre heures de l’après-midi, ou 16 h.'],['15 minutes.','Deux heures.','14 h 15.','45 minutes.','17 h 45.'],['30 min.','15 min.','30 min.','Oui.','45 min.'],['8 heures.','Sur le 6.','À mi-chemin entre 8 et 9.','Huit heures et demie du soir.','Le dessin représente bien 20 h 30.'],['11 h.','15 min.','Un quart d’heure.','Oui.','Sur le 9.'],['Une demi-heure.','Non.','À mi-chemin entre 7 et 8.','Sur le 6.','Déplacer la petite aiguille au milieu entre 7 et 8.'],['6 heures.','Un quart d’heure.','Six heures et quart du soir.','Sur le 3.','Un peu après le 6, entre 6 et 7.'],['Neuf heures du soir.','Sur le 9.','Entre 9 et 10, plus près du 10.','Dix heures moins le quart du soir.','21:45.']]
for minute,quarters in [(15,1),(30,2),(45,3),(60,4)]:egal(quarters*15,minute,0,'durée des quarts indépendante')
for hour,cadran in [(14,2),(16,4),(17,5),(18,6),(20,8),(21,9)]:egal(hour-12,cadran,0,'conversion vingt-quatre heures')
egal(60-45,15,0,'complément au prochain quart')
def algebra(formule):
 f=formule.replace(r'\,','')
 f=re.sub(r'(\d+)\\\s*\\text\{(h|min)\}',lambda m:'('+m[1]+'*'+str({'min':1,'h':60}[m[2]])+')',f)
 return re.sub(r'\s','',f.replace(r'\times','*'))
relations=0
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=algebra(formule);ok(re.fullmatch(r'[\d+*()/=.-]+',f) is not None,'formule reconnue '+f)
 for left,right in zip(f.split('='),f.split('=')[1:]):
  ok(S.simplify(S.sympify(left)-S.sympify(right))==0,'égalité imprimée avec unités '+f);relations+=1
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
 iq=[4,3,3,5,3,3,5,3,5,3][k]
 ok('[IMAGE_2]' in re.split(r'^## Question \d+ : ',et,flags=re.M)[iq],ident+' image à la bonne question')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'neuf anciens identifiants conservés')
ok(len(F.FIGURES)==25,'vingt-cinq figures')
EXPECTED={'c_quart':[(9,15)],'c_demie':[(11,30)],'c_apresmidi':[(17,45)],'c_construire':[(20,30)],'f_demie':[(11,30)]}
for k,times in [(1,[(9,15),(11,30)]),(2,[(6,45)]),(3,[(16,0)]),(4,[(14,15),(17,45)]),(6,[(20,30)]),(7,[(10,45)]),(8,[(7,30)]),(9,[(18,15)]),(10,[(21,45)])]:
 for suffix in ['en','cor']:EXPECTED[f'ex{k}_{suffix}']=times
for name,data in F.SPECS.items():
 code=F.FIGURES[name]
 if data['kind']=='quarters':
  ok((data['whole'],data['count'],data['part'])==(60,4,15),name+' durée totale et quarts')
  egal(sum(data['widths'])-data['W'],0,8,name+' quatre parts couvrent la bande')
  for width in data['widths']:egal(width-data['W']/4,0,8,name+' parts égales')
  if not data['cor']:ok('15 min' not in code and code.count('{?}')==4,name+' quatre durées masquées')
 else:
  ok(data['kind']=='clocks',name+' type cadran')
  ok(data['times']==[list(t) for t in EXPECTED[name]],name+' heures du texte')
  for i,c in enumerate(data['clocks']):
   h,m=EXPECTED[name][i];wrong=name=='ex8_en';blank=name in ['ex2_en','ex3_en','ex6_en','ex9_en','ex10_en']
   ok(c['wrong']==wrong and c['blank']==blank,name+' intention lire, construire ou erreur signalée')
   minute_angle=90-6*m
   hour_angle=float(Fraction(90)-30*(h%12+ (0 if wrong else Fraction(m,60))))
   egal(c['minute_angle'],minute_angle,8,name+' angle minute indépendant')
   egal(c['hour_angle'],hour_angle,8,name+' angle heure avec progression')
   for role,angle,length in [('minute',minute_angle,1.32),('hour',hour_angle,.9)]:
    x,y=c[role];theta=math.radians(angle)
    egal(x-length*math.cos(theta),0,8,name+' abscisse '+role)
    egal(y-c['cy']-length*math.sin(theta),0,8,name+' ordonnée '+role)
    egal(math.hypot(x,y-c['cy'])-length,0,8,name+' longueur '+role)
   ok(c['minute_length']>c['hour_length'] and c['minute_length']<1.5,name+' longueurs distinctes et pas de contact graduations')
   for k in range(1,13):
    x,y=F.xy(90-30*k,2,c['cy']);egal(math.hypot(x,y-c['cy'])-2,0,8,name+' nombre hors cadran')
    ok('{'+str(k)+'}' in code,name+' repère '+str(k))
   if not blank:
    for role in ['minute','hour']:
     x,y=c[role];ok(f'({x:.6f},{y:.6f})' in code,name+' coordonnées effectivement dessinées '+role)
   else:ok('line width=1.3pt,->' not in code and 'line width=1.8pt,->' not in code,name+' aiguilles non données')
  if name=='ex8_en':ok('Dessin de Noé à corriger' in code,name+' dessin volontairement faux explicitement signalé')
  if name in ['ex2_en','ex3_en','ex6_en','ex7_en','ex9_en','ex10_en']:
   ok('moins le quart' not in code and 'et demie' not in code and 'et quart' not in code,name+' lecture verbale non donnée')
  if data['cor']:
   for h,m in EXPECTED[name]:ok(f'{h} h {m:02d}' in code,name+' lecture complète corrigée')
 if data['cor']:ok(F.G in code,name+' correction en vert')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet quatre figures')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche conforme')
