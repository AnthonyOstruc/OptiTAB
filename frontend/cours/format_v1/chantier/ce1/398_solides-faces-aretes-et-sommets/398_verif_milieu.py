# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import json,math,importlib.util
_liens=json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel,_logique in _liens.items():EXOS=re.sub(r'^Id: '+_reel+r'$', 'Id: '+_logique,EXOS,flags=re.M)
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
IDS=[str(i) for i in range(5209,5218)]+['nouveau-1']
ANSWER=[['A est un cube ; B est un pavé droit.','Une boule.','Un cylindre.','Un cône.','Une pyramide à base carrée.'],['Un carré.','6 faces.','12 arêtes.','8 sommets.','En marquant ce qui a déjà été compté.'],['Des rectangles, parfois des carrés.','6 faces.','12 arêtes.','8 sommets.','Le cube a six faces carrées égales ; le pavé peut avoir des faces rectangulaires de tailles différentes.'],['Un carré.','4 côtés.','4 faces triangulaires.','5 faces.','Parce qu’il faut aussi compter la base carrée.'],['Une arête.','Un sommet.','12 tiges.','8 boules de pâte.','3 tiges.'],['Le carré.','4 triangles.','Les bases des triangles avec les côtés du carré, puis les côtés libres des triangles entre eux.','Au sommet de la pyramide.','Un carré en base et quatre triangles réunis au sommet.'],['Un cylindre.','Une boule.','Non.','Oui, deux bases en forme de disque.','Parce que leurs surfaces et leurs formes sont différentes.'],['6 faces.','3 faces.','3 faces.','Oui.','En tournant la boîte pour voir les six faces.'],['3 cubes.','Deux cubes côte à côte.','Sur le cube de gauche.','L’assemblage serait différent du modèle.','En comparant les trois positions dans la même orientation.'],['4 tiges.','4 tiges.','8 tiges.','4 boules de pâte.','5 boules de pâte.']]
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'ordre et identifiants')
for k,b in enumerate(blocks):
 b=b.replace('\u00a0',' ');en=b.split('Énoncé:')[1].split('Étapes:')[0];et=b.split('Étapes:')[1].split('Solution:')[0]
 a=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S);sol=re.findall(r'^\d+\. (.*)',b.split('Solution:')[1],re.M)
 ok(a==ANSWER[k],IDS[k]+' cinq réponses indépendantes');ok(a==sol,IDS[k]+' solutions identiques')
 ok(len(re.findall(r'^\d+\. ',en,re.M))==5,IDS[k]+' cinq questions')
 secs=re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]
 for sec in secs:ok(sec.count('::: etape ')==2 and '::: attention Erreur fréquente' in sec,IDS[k]+' raisonnement détaillé')
 ok('[IMAGE_2]' in secs[[5,4,5,4,5,3,4,3,3,5][k]-1],IDS[k]+' figure au bon endroit')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
meta['exercices']=[e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'tous les anciens exercices conservés')
from sympy import sympify
for f in re.findall(r'(?<!\$)\$(?!\$)(.*?)\$(?!\$)',COURS+FICHE+EXOS,re.S):
 parts=f.split('=');ok(len(parts)==2,'calcul explicitement égalitaire')
 if len(parts)==2:egal(float(sympify(parts[0]))-float(sympify(parts[1])),0,8,'égalité du texte '+f)
sp=importlib.util.spec_from_file_location('f398',ICI/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def length(a,b):return math.sqrt(dot(sub(a,b),sub(a,b)))
def checkgeometry(g,name):
 kind=g['kind'];v=g['vertices'];faces=g['faces'];edges=g['edges'];pyr=kind=='pyramid'
 ok((len(faces),len(edges),len(v))==((5,8,5) if pyr else (6,12,8)),name+' nombres faces arêtes sommets')
 ev=set();centre=tuple(sum(p[j] for p in v)/len(v) for j in range(3));visible=[]
 for j,face in enumerate(faces):
  pts=[v[i] for i in face];n=cross(sub(pts[1],pts[0]),sub(pts[2],pts[0]));fc=tuple(sum(p[k] for p in pts)/len(pts) for k in range(3))
  if dot(n,sub(fc,centre))<0:n=tuple(-x for x in n)
  if dot(n,(.55,-1,.4))>1e-8:visible.append(j)
  for p in pts:egal(dot(n,sub(p,pts[0])),0,8,name+' face plane')
  for i,p in enumerate(pts):
   e=tuple(sorted((face[i],face[(i+1)%len(face)])));ok(e in edges,name+' côté de face arête')
   if j in g['visible_faces']:ev.add(e)
   if not pyr:
    egal(dot(sub(pts[i-1],p),sub(pts[(i+1)%4],p)),0,8,name+' face rectangulaire')
    if kind=='cube':egal(length(p,pts[(i+1)%4]),2.5,8,name+' côté carré')
 ok(visible==g['visible_faces'],name+' faces réellement visibles depuis projection')
 ok(sorted(ev)==g['visible_edges'],name+' arêtes visibles exactes')
 for a,b in edges:
  egal(sum(a in face and b in face for face in faces),2,0,name+' arête commune à deux faces')
 for i in range(len(v)):egal(sum(i in e for e in edges),4 if pyr and i==4 else 3,0,name+' degré du sommet')
 for p,q in zip(v,g['points']):
  expected=(p[0]+.55*p[1]-g['offset'][0],p[2]+.4*p[1]-g['offset'][1])
  for a,b in zip(q,expected):egal(a-b,0,8,name+' projection calculée')
 if pyr:
  for i in range(4):
   egal(length(v[i],v[(i+1)%4]),4,8,name+' base carrée côté quatre')
   m=tuple((v[i][k]+v[(i+1)%4][k])/2 for k in range(3));egal(length(m,v[4]),4,8,name+' hauteur de triangle compatible')
   egal(length(v[i],v[4])**2,20,8,name+' côtés latéraux identiques')
 else:
  ok(v[1]==((2.5,0,0) if kind=='cube' else (4,0,0)),name+' dimensions modèle')
def rounded(d,name):
 if d['kind']=='ball':egal(d['radius'],1.5,8,name+' boule')
 else:
  ok((d['a'],d['b'],d['height'])==(1.5,.42,3),name+' ellipse et hauteur')
  if d['kind']=='cone':
   for p in d['tangents']:
    egal((p[0]/d['a'])**2+(p[1]/d['b'])**2,1,8,name+' tangence sur ellipse')
    n=(p[0]/d['a']**2,p[1]/d['b']**2);egal(dot(n,sub(d['apex'],p)),0,8,name+' côté tangent exact')
ok(len(F.FIGURES)==25,'25 figures')
for name,d in F.SPECS.items():
 code=F.FIGURES[name];typ=d['type']
 if typ=='poly':
  g=d['geometry'];checkgeometry(g,name)
  for a,b in g['edges']:
   if d['hidden'] or (a,b) in g['visible_edges']:ok(F.xy(g['points'][a])+'--'+F.xy(g['points'][b]) in code,name+' arête tracée aux coordonnées exactes')
  if d['detail']:ok(d['anchors']=={'Face':(1.25,0,1.25),'Arête':(1.25,0,2.5),'Sommet':(2.5,0,0)},name+' rappels sur face arête sommet')
  if d.get('hidden_question'):egal(len(g['faces'])-len(g['visible_faces']),3,0,name+' trois faces cachées')
 elif typ=='six':
  ok([i['kind'] for i in d['items']]==['cube','pave','ball','cylinder','cone','pyramid'],name+' ordre A à F')
  for i in d['items']:
   if i['kind'] in ['cube','pave','pyramid']:checkgeometry(i['data'],name+i['kind'])
   else:rounded(i['data'],name+i['kind'])
  if not d['cor']:ok(all(x not in code for x in ['Cube','Pavé droit','Cylindre','Pyramide']),name+' noms non révélés')
 elif typ=='objects':
  ok([i['kind'] for i in d['items']]==['cylinder','ball'],name+' objets conformes')
  for item in d['items']:rounded(item,name)
 elif typ=='materials':ok('arête' not in code and 'sommet' not in code,name+' rôles laissés à trouver')
 elif typ=='faces':
  ok(d['base']==[(-2,-2),(2,-2),(2,2),(-2,2)],name+' base carrée')
  ok(len(d['triangles'])==4,name+' quatre triangles')
  for i,t in enumerate(d['triangles']):
   egal(length(t[0],t[1]),4,8,name+' base triangle égale côté carré')
   m=tuple((a+b)/2 for a,b in zip(t[0],t[1]));egal(length(m,t[2]),4,8,name+' hauteur triangle quatre')
   for p in t[:2]:egal(length(p,t[2])**2,20,8,name+' liaison compatible avec solide')
   ok(t[0] in d['base'] and t[1] in d['base'],name+' bordure partagée')
  egal(d['solid_height']**2+2**2,4**2,8,name+' pliage compatible en trois dimensions')
 elif typ=='assembly':
  ok(d['cells']==[(0,0,0),(1,0,0),(0,0,1)] and d['scale']==2,name+' positions exactes des trois cubes')
  ok((0,0,0) in d['cells'],name+' support cube supérieur')
  for face in d['faces']:
   x,y,z=face['cell'];p=face['points'];const=[j for j in range(3) if len({v[j] for v in p})==1]
   ok(len(const)==1,name+' face plane de cube');j=const[0]
   neighbor=(x,y-1,z) if j==1 else ((x+1,y,z) if j==0 else (x,y,z+1))
   ok(neighbor not in d['cells'],name+' aucune face interne montrée')
   for k,q in enumerate(p):egal(length(q,p[(k+1)%4]),2,8,name+' côtés des cubes')
   for q in p:ok(F.xy(F.project(q)) in code,name+' face effectivement projetée')
 else:ok(False,name+' type connu')
 if d['cor']:ok(F.G in code,name+' correction en vert')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche complète')
