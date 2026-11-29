# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json,math
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f395',ICI/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
IDS=[str(i) for i in range(5182,5191)]+['nouveau-1']
ANSWER=[['A est droit.','B est aigu.','C est obtus.','Non.','Un petit carré.'],['Un carré.','Un rectangle qui n’est pas carré.','Un triangle rectangle.','Parce que ses propriétés n’ont pas changé.','Une équerre.'],['4 côtés.','4 sommets.','4 angles droits.','Les côtés opposés.','Oui, c’est un rectangle particulier.'],['Avec une règle, à partir de A.','Sur A.','Un bord sur le premier segment.','Le long de l’autre bord de l’équerre.','Un petit carré dans l’angle.'],['4 côtés.','Quatre côtés égaux.','Les quatre angles droits.','Non.','Avec l’équerre, à chaque sommet.'],['Par AB de 4 cm.','En A.','À 3 cm de A, sur l’autre bord de l’équerre.','En reliant B à C.','L’angle A est droit et se code par un petit carré.'],['5 côtés.','5 sommets.','Un polygone à cinq côtés.','Non, il reste cinq sommets.','En marquant le départ et en suivant le contour dans l’ordre.'],['Par exemple un coin de feuille, après vérification.','Par exemple un coin de cahier, après vérification.','Une ouverture de ciseaux qui ne coïncide pas avec le gabarit.','Aigu s’il est moins ouvert ; obtus s’il est plus ouvert.','Pour contrôler au lieu de se fier seulement au regard.'],['Non.','Non, ils restent droits.','Un rectangle.','Elles restent égales.','Un rectangle tourné reste un rectangle.'],['Deux triangles.','Un triangle rectangle.','Non.','Seulement à l’angle droit de A.','Un triangle rectangle.']]
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'ordre et identifiants')
for k,block in enumerate(blocks):
 ident=IDS[k];en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 answers=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S);sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 ok(len(answers)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(answers==ANSWER[k],ident+' réponses indépendantes');ok(answers==sol,ident+' résultats et solutions identiques')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes');ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 iq=[3,3,3,5,4,5,2,4,5,4][k]
 ok('[IMAGE_2]' in re.split(r'^## Question \d+ : ',et,flags=re.M)[iq],ident+' image utile')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'anciens identifiants conservés')
ok('pentagone' not in TOUT.lower() and 'quadrilatère' not in TOUT.lower(),'vocabulaire centré sur les attentes CE1')
# Fonctions de contrôle indépendantes des fonctions de fabrication.
def dist(p,q):return math.hypot(q[0]-p[0],q[1]-p[1])
def opening(p,a,b):
 u=(a[0]-p[0],a[1]-p[1]);v=(b[0]-p[0],b[1]-p[1])
 return math.degrees(math.acos(max(-1,min(1,(u[0]*v[0]+u[1]*v[1])/(math.hypot(*u)*math.hypot(*v))))))
def measurements(pts):
 lengths=[dist(p,pts[(i+1)%len(pts)]) for i,p in enumerate(pts)]
 aa=[opening(p,pts[i-1],pts[(i+1)%len(pts)]) for i,p in enumerate(pts)]
 return lengths,aa
ok(len(F.FIGURES)==25,'25 figures')
for name,data in F.SPECS.items():
 code=F.FIGURES[name];cor=data['cor'];kind=data['kind']
 if kind=='angles':
  for row,expected,word in zip(data['rows'],[90,45,120],['Droit','Aigu','Obtus']):
   p=row['vertex'];a,b=row['ends']
   egal(opening(p,a,b)-expected,0,8,name+' ouverture indépendante')
   egal(dist(p,a)-2.3,0,8,name+' premier côté');egal(dist(p,b)-2.3,0,8,name+' second côté')
   ok(row['word']==word,name+' nom de comparaison')
   for q in [p,a,b]:ok(F.coord(q) in code,name+' coordonnées effectivement tracées')
   if cor:ok('{'+word+'}' in code,name+' nom corrigé')
   else:ok('{'+word+'}' not in code,name+' réponse non écrite')
   # Les longueurs n’affectent pas les directions.
   longer=(p[0]+2*(a[0]-p[0]),p[1]+2*(a[1]-p[1]))
   egal(opening(p,longer,b)-expected,0,8,name+' prolongement sans changement d’angle')
 elif kind=='polygons':
  for row in data['rows']:
   pts=row['points'];src=row['source'];ll,aa=measurements(pts);ls,aas=measurements(src)
   ok(len(pts)==len(src),name+' même nombre de sommets')
   for actual,expected in zip(ll,ls):egal(actual-expected,0,8,name+' rotation conserve longueur')
   for actual,expected in zip(aa,aas):egal(actual-expected,0,8,name+' rotation conserve ouverture')
   ri=[i for i,a in enumerate(aa) if abs(a-90)<1e-8];ok(ri==row['right'],name+' angles droits indépendants')
   for p in pts:ok(F.coord(p) in code,name+' sommet réellement tracé')
   if cor:
    ok('{'+row['answer']+'}' in code,name+' conclusion affichée')
    for i in ri:ok(F.rightcode(pts,i) in code,name+' code situé au sommet droit')
   else:ok(row['answer'] not in code,name+' conclusion masquée')
   # Vérifier les propriétés, indépendamment de l’orientation.
   if src==F.SQUARE:
    ok(len(pts)==4 and len(ri)==4,name+' carré angles')
    for v in ll:egal(v-3,0,8,name+' carré côté de trois')
   elif src==F.RECT:
    ok(len(pts)==4 and len(ri)==4,name+' rectangle angles')
    for v,e in zip(ll,[5,3,5,3]):egal(v-e,0,8,name+' rectangle côtés opposés')
   elif src==F.TRI:
    ok(len(pts)==3 and ri==[0],name+' triangle rectangle au premier sommet')
    egal(dist(pts[0],pts[1])-4,0,8,name+' AB quatre');egal(dist(pts[0],pts[2])-3,0,8,name+' AC trois')
   elif src==F.RHOMB:
    ok(len(ri)==0 and len(pts)==4,name+' figure non carrée')
    for v in ll:egal(v-3,0,8,name+' quatre côtés égaux')
    for a in aa:ok(abs(a-60)<1e-8 or abs(a-120)<1e-8,name+' angles non droits')
   elif src==F.FIVE:
    ok(len(pts)==5,name+' cinq côtés et sommets')
    if cor:
     for i in range(1,6):ok('{'+str(i)+'}' in code,name+' comptage corrigé')
   elif src==F.ACUTE:ok(len(pts)==3 and len(ri)==0 and all(a<90 for a in aa),name+' second triangle sans angle droit')
   else:ok(False,name+' polygone inconnu')
 elif kind=='construct':
  if not cor:
   ok('otGreenDark' not in code and 'Angle contrôlé' not in code,name+' construction non donnée')
   if data['triangle']:ok('AB : 4 cm ; AC : 3 cm' in code and '--cycle' not in code,name+' données seules sans triangle complet')
  else:
   pts=data['points'];egal(opening(pts[1],pts[0],pts[2])-90,0,8,name+' angle construit droit')
   ok(F.rightcode(pts,1) in code,name+' code au sommet commun')
 elif kind=='reference':
  pts=data['points'];egal(opening(pts[1],pts[0],pts[2])-90,0,8,name+' gabarit droit')
  ok('feuille' not in code and 'cahier' not in code and 'ciseaux' not in code,name+' objets cherchés non donnés')
 else:ok(False,name+' figure non contrôlée')
 if cor:ok(F.G in code,name+' compléments verts')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche complète')
