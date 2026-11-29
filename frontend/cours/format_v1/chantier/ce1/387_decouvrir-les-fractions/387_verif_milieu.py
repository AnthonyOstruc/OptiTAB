# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json,math
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f387',ICI/'figures/figures.py')
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
IDS=[str(x) for x in range(5110,5119)]+['nouveau-1']
DENS=[5,2,3,5,10,6,4,4,8,4]
NAMES={2:'demi',3:'tiers',4:'quart',5:'cinquième',6:'sixième',8:'huitième',10:'dixième'}
for den,name in NAMES.items():
 ok(F.NAMES[den]==name,'nom de la fraction '+str(den))
 egal(den*(1/den),1,10,'reconstitution du tout '+str(den))
 ok(rf'\frac{{1}}{{{den}}}' in COURS,'fraction unitaire présente '+str(den))
def algebra(formule):
 f=re.sub(r'\\frac\{(\d+)\}\{(\d+)\}',r'(\1/\2)',formule)
 f=f.replace(r'\times','*');return re.sub(r'\s','',f)
relations=0
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=algebra(formule)
 ok(re.fullmatch(r'[\d+*()/=.-]+',f) is not None,'expression numérique reconnue '+f)
 if '=' not in f:continue
 for left,right in zip(f.split('='),f.split('=')[1:]):
  ok(S.simplify(S.sympify(left)-S.sympify(right))==0,'égalité imprimée '+f);relations+=1
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités imprimées recalculées')
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'ordre et identifiants')
for k,block in enumerate(blocks):
 ident=IDS[k];den=DENS[k];en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 answers=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S);sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 ok(len(answers)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(answers==sol,ident+' solutions identiques aux résultats')
 if k in [0,1,2,3,4,5,8]:
  first=(rf'$\frac{{1}}{{{den}}}$ : un '+NAMES[den]+'.') if k not in [3,4] else ('un demi ; un tiers ; un quart ; un cinquième.' if k==3 else 'un sixième ; un huitième ; un dixième.')
  ok(answers==[first,f'{den} parts égales dans le tout.','1 part choisie.',f'{den} parts.','Non : les parts doivent être égales.'],ident+' réponses du partage recalculées')
  ok('comptant seulement les morceaux' in en,ident+' condition du partage inégal explicitée')
 elif k==6:
  ok(answers==['Non : quatre morceaux inégaux ne constituent pas un partage en quarts.','Il faut obtenir quatre parts égales.','Quatre parts égales.',r'$\frac{1}{4}$.','4 quarts.'],ident+' correction des parts inégales')
 elif k==7:
  ok(answers==[r'$\frac{1}{4}$ : un quart du contenu initial.','Tout le contenu initial de la bouteille.','Pour que chaque part soit un quart du contenu initial.','4 quarts.',r'Non : chaque part est $\frac{1}{3}$, un tiers.'],ident+' changement de quatre parts à trois parts')
 else:
  ok(answers==['Le disque entier.','Le disque est partagé en quatre parts égales.',r'$\frac{1}{4}$ : un quart.','4 quarts.','Non : une part sur quatre parts égales reste un quart.'],ident+' conservation du quart par changement de position')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 imageq=1 if k==7 else 3
 ok('[IMAGE_2]' in re.split(r'^## Question \d+ : ',et,flags=re.M)[imageq],ident+' image au bon endroit')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'neuf identifiants conservés')
ok(len(F.FIGURES)==25,'vingt-cinq figures')
for name,d in F.SPECS.items():
 code=F.FIGURES[name]
 if name.startswith('ex'):
  k=int(re.match(r'ex(\d+)',name)[1])-1
  if d['kind'] not in ['glasses','disk']:egal(d['n'],DENS[k],0,name+' partage du texte')
 if d['kind']=='comparison':
  egal(sum(d['bad']),6.4,8,name+' mauvais partage recouvre le tout')
  egal(sum(d['good']),6.4,8,name+' bon partage recouvre le tout')
  ok(len(set(d['bad']))==4 and len(set(d['good']))==1,name+' tailles effectivement inégales puis égales')
  for width in d['bad']:ok(abs(width-1.6)>0.01,name+' aucun morceau initial ne vaut un quart')
 elif d['kind']=='glasses':
  egal(d['count'],4,0,name+' quatre verres')
  ok(0<d['lh']<d['ch'],name+' liquide dans la capacité')
  egal(sum(d['volumes'])-d['total'],0,9,name+' conservation du volume')
  for volume in d['volumes']:egal(volume/d['total'],.25,9,name+' chaque verre contient un quart')
  egal(code.count('\\fill'),4 if d['cor'] else 0,0,name+' remplissage avant après')
 elif d['kind']=='disk':
  egal(d['angle'],90,0,name+' quatre secteurs identiques')
  egal(d['n']*d['angle'],360,0,name+' disque entier')
  egal(d['colored']/d['n'],.25,9,name+' quart colorié')
  egal(code.count('arc'),1,0,name+' une seule part coloriée')
 else:
  egal(sum(d['widths'])-d['W'],0,8,name+' recouvrement de la bande')
  for j in range(len(d['widths'])):egal(d['boundaries'][j+1]-d['boundaries'][j]-d['widths'][j],0,8,name+' séparations calculées')
  if d['kind']=='unequal' and not d['cor']:
   ok(len(set(d['widths']))==4,name+' parts réellement inégales')
  else:
   for width in d['widths']:egal(width-d['W']/d['n'],0,8,name+' largeur égale')
  if d['cor']:ok(rf'\frac{{1}}{{{d["n"]}}}' in code,name+' bonne fraction imprimée')
 if d['cor']:ok(F.G in code,name+' compléments en vert')
 else:
  ok(r'\frac' not in code,name+' pas de fraction réponse dans l’énoncé')
  ok(F.G not in code,name+' données sans réponse en vert')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet quatre figures')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche complète')
