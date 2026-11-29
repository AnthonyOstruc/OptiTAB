# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f394',ICI/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
IDS=[str(i) for i in range(5173,5182)]+['nouveau-1']
ANSWER=[['10 h.','30 min.','15 min.','45 min.','On retrouve bien 10 h 15.'],['60 min.','120 min.','90 min.','1 h 30 min.','Parce qu’une heure vaut 60 min, pas 100 min.'],['Non.','120 min.','130 min.','10 min.','2 h 10 min.'],['16 h.','15 min.','15 min.','30 min.','Une demi-heure.'],['15 min.','30 min.','45 min.','Trois quarts d’heure.','15 min.'],['30 min.','11 h.','30 min.','11 h.','Non, cela ne durerait qu’un quart d’heure.'],['45 min.','30 min.','75 min.','1 h 15 min.','15 h 30.'],['L’arrivée, c’est-à-dire la fin.','Reculer.','16 h 30.','On retrouve la fin annoncée.','Non, le début doit être avant 17 h 30.'],['Parce qu’une heure vaut 60 minutes, pas 100.','30 min.','15 min.','45 min.','En avançant par deux bonds de 30 min et 15 min.'],['15 min.','30 min.','45 min.','15 min.','15 h 45.']]
# Calculs indépendants : tous les totaux, conversions et écarts utilisés.
for actual,expected,name in [(60*2,120,'deux heures'),(60+30,90,'heure et demie'),(90-60,30,'reste de 90'),(130-120,10,'écart'),(130//60,2,'heures de 130'),(130%60,10,'reste de 130'),(60-45,15,'dernier quart'),(15+15,30,'deux quarts'),(15+30,45,'jeux'),(60-45,15,'complément jeux'),(60-15,45,'lecture'),(45+30,75,'lecture dessin'),(75//60,1,'heure totale'),(75%60,15,'reste total'),(15*60+30,930,'fin de Lina'),(17*60+30-60,990,'début film'),(9*60+15-(8*60+30),45,'Noé'),(16*60+30-(15*60+45),45,'atelier'),(45-30,15,'écart demi-heure'),(16*60+30-45,945,'début atelier'),(20-12,8,'midi vingt heures')]:egal(actual,expected,0,name)
def algebra(f):
 f=f.replace(r'\,','')
 f=re.sub(r'(\d+)\\\s*\\text\{(h|min)\}',lambda m:'('+m[1]+'*'+str({'h':60,'min':1}[m[2]])+')',f)
 return re.sub(r'\s','',f.replace(r'\times','*'))
relations=0
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=algebra(formule);ok(re.fullmatch(r'[\d+*()/=.-]+',f) is not None,'formule reconnue '+f)
 for a,b in zip(f.split('='),f.split('=')[1:]):
  ok(S.simplify(S.sympify(a)-S.sympify(b))==0,'égalité imprimée avec unités '+f);relations+=1
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes égalités imprimées recalculées')
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'ordre et identifiants')
for k,block in enumerate(blocks):
 block=block.replace('\u00a0',' ');ident=IDS[k]
 en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 answers=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S);sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 ok(len(answers)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(answers==ANSWER[k],ident+' réponses indépendantes');ok(answers==sol,ident+' résultats et solutions identiques')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes');ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 iq=[4,3,4,4,3,4,3,3,4,3][k]
 ok('[IMAGE_2]' in re.split(r'^## Question \d+ : ',et,flags=re.M)[iq],ident+' figure à la question utile')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'neuf anciens identifiants conservés')
EXPECTED={'c_frise':[570,600,615],'c_lina':[855,900,930],'f_frise':[570,600,615]}
for k,times in [(1,[570,600,615]),(4,[945,960,975]),(6,[630,660]),(7,[855,900,930]),(8,[990,1050]),(9,[510,540,555]),(10,[945,960,990])]:
 for suffix in ['en','cor']:EXPECTED[f'ex{k}_{suffix}']=times
ok(len(F.FIGURES)==25,'25 figures')
for name,data in F.SPECS.items():
 code=F.FIGURES[name];kind=data['kind'];cor=data['cor']
 if kind=='timeline':
  times=EXPECTED[name];ok(data['times']==times,name+' horaires du texte')
  total=times[-1]-times[0];egal(data['total'],total,0,name+' durée totale')
  for i,(a,b) in enumerate(zip(times,times[1:])):
   egal(data['deltas'][i],b-a,0,name+' bond calculé depuis horaires')
   egal((data['xs'][i+1]-data['xs'][i])/data['width']-(b-a)/total,0,8,name+' longueur proportionnelle')
   if cor:ok('{'+str(b-a)+' min}' in code,name+' durée corrigée affichée')
  for i,v in enumerate(times):
   x=data['width']*(v-times[0])/total
   egal(data['xs'][i]-x,0,8,name+' position temporelle')
   ok(f'({x:.6f},-.12)' in code,name+' graduation réellement dessinée')
   if cor or i not in data['hidden']:ok('{'+F.hour(v)+'}' in code,name+' horaire affiché exact')
   else:ok('{'+F.hour(v)+'}' not in code,name+' horaire cherché masqué')
  if not cor:
   ok(code.count('{? min}')==len(times)-1,name+' durées des bonds masquées')
   if not data['back']:ok('{Durée totale : ?}' in code,name+' total masqué')
  if name=='ex8_cor':ok(data['back'] and 'Reculer : 1 h' in code,name+' retour depuis fin')
  if name=='ex8_en':ok('Reculer' not in code and 'Durée du film : 1 h' in code,name+' méthode non donnée')
 elif kind=='compare':
  ok((data['short'],data['long'])==(120,130),name+' valeurs de comparaison')
  egal(data['shortwidth']/data['width']-120/130,0,8,name+' bandes proportionnelles')
  if not cor:ok('120 min' not in code and '10 min' not in code,name+' conversion et écart masqués')
  else:ok('130 min = 2 h 10 min' in code,name+' décomposition corrigée')
 elif kind=='games':
  ok((data['first'],data['second'],data['total'])==(15,30,45),name+' valeurs des jeux')
  egal(data['split']/data['width']-15/45,0,8,name+' jeu premier un tiers du total')
  if not cor:ok('15 min' not in code and '30 min' not in code and '45 min' not in code,name+' conversions masquées')
 elif kind=='conversions':
  for row,expected in zip(data['rows'],[60,120,90]):
   egal(row['minutes'],expected,0,name+' durée référence');egal(sum(row['parts']),expected,0,name+' somme des morceaux')
   egal(row['width']/data['width']-expected/120,0,8,name+' proportions de conversion')
   if not cor:ok(str(expected)+' min' not in code,name+' résultat masqué')
 else:ok(False,name+' type inconnu')
 if cor:ok(F.G in code,name+' compléments verts')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche complète')
