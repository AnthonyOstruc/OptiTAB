# -*- coding: utf-8 -*-
"""Début commun des scripts verif_<id>.py (assemblés par creer_verif.py).

Charge le cours, la fiche et les exercices du dossier de la notion, et fournit :
  ok(condition, message)          contrôle (arrêt au premier échec, avec le message)
  r(x, d)                         arrondi « demi vers le haut » à d décimales
  egal(x, attendu, d, message)    x arrondi à d décimales doit valoir attendu
  sci(x, mantisse, ch, message)   x en écriture scientifique : mantisse à ch chiffres significatifs
  bilan("2 H2 + O2 -> 2 H2O")     équation chimique équilibrée (éléments et charges)
Le milieu (propre à la notion) recalcule TOUTES les valeurs du texte ; la fin (verif_pied.py)
contrôle la structure et la largeur des formules, puis affiche « TOUT EST JUSTE : n contrôles. »
"""
import contextlib
import io
import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
COURS = next(ICI.glob("cours_*.txt")).read_text(encoding="utf-8")
FICHE = next(ICI.glob("fiche_*.txt")).read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
TOUT = COURS + FICHE + EXOS
TITRE = re.search(r"^Titre: (.+)$", COURS, re.M).group(1).strip()
OK = [0]


def ok(c, m):
    if not c:
        raise AssertionError(m)
    OK[0] += 1


def r(x, d):
    return float(f"{x + 1e-12:.{d}f}")


def egal(x, attendu, d, m=""):
    ok(r(x, d) == attendu, f"{m} : {x} -> {r(x, d)} ≠ {attendu}")


def sci(x, mant, ch=2, m=""):
    ex = int(f"{x:e}".split("e")[1])
    ok(r(x / 10 ** ex, ch - 1) == mant, f"{m} : {x:.4e} ≠ {mant}e{ex}")


# ---------------------------------------------------------------- équations chimiques (mhchem)
def espece(t):
    """'Cr2O7^2-' -> (Counter des atomes, charge)."""
    if t == "e-":
        return Counter(), -1
    if "^" in t:
        corps, c = t.split("^")
        q = int(c[:-1] or 1) * (1 if c[-1] == "+" else -1)
    elif t[-1] in "+-":
        corps, q = t[:-1], (1 if t[-1] == "+" else -1)
    else:
        corps, q = t, 0
    at = re.findall(r"([A-Z][a-z]?)(\d*)", corps)
    ok("".join(a + n for a, n in at) == corps, f"formule illisible : {t}")
    cpt = Counter()
    for a, n in at:
        cpt[a] += int(n or 1)
    return cpt, q


def membre(s):
    cpt, q = Counter(), 0
    for terme in s.split(" + "):
        terme = terme.strip()
        m = re.fullmatch(r"(\d+)\s+(\S+)", terme)
        k, sp = (int(m.group(1)), m.group(2)) if m else (1, terme)
        c, qq = espece(sp)
        for a in c:
            cpt[a] += k * c[a]
        q += k * qq
    return cpt, q


def bilan(eq):
    g, d = re.split(r" -> | = ", eq)
    return membre(g) == membre(d)


def lance(code):
    """Exécute un programme Python du texte et renvoie ce qu'il affiche."""
    with contextlib.redirect_stdout(io.StringIO()) as s_:
        exec(code, {})
    return s_.getvalue().strip()


BLOCS_PYTHON = re.findall(r"```python\n(.*?)```", TOUT, re.S)


# ================================================================ contrôles propres à la notion 398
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


# ================================================================ fin commune (outils/chaine/verif_pied.py)
# Nombre et types d'exercices attendus : à adapter en tête du milieu si besoin, par exemple
#   TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2   (5e → CP, 10 exercices)
try:
    TYPES_ATTENDUS
except NameError:
    TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2

# ---------------------------------------------------------------- structure
titres = [t_ for t_ in re.findall(r"^=== (.+)$", EXOS, re.M) if t_.strip()]
n_exos = len(TYPES_ATTENDUS)
ok(len(titres) == n_exos and len(set(titres)) == n_exos, f"{n_exos} titres uniques attendus, {len(titres)} trouvés")
types = [t_.split(" - ")[0] for t_ in titres]
ok(types == TYPES_ATTENDUS, f"types : {types}")
ok(len(re.findall(r"^Id: ", EXOS, re.M)) == n_exos, "un Id par exercice")
ok(f"Titre: Résumé : {TITRE}" in FICHE, "titre de la fiche = « Résumé : » + titre du cours")
ok("Fiche de synthèse dans l’onglet Fiches !" in COURS, "renvoi à la fiche à la fin du cours")
ok("SWEELCO" not in TOUT.upper(), "jamais le nom SWEELCO")
ok("Erreur fréquente\nErreur fréquente" not in EXOS and "::: attention\nErreur fréquente :" not in EXOS,
   "format des erreurs fréquentes : « ::: attention Erreur fréquente »")
for bloc in EXOS.split("\n===\n"):
    nums = sorted({int(n) for n in re.findall(r"\[IMAGE_(\d+)\]", bloc)})
    ok(nums == list(range(1, len(nums) + 1)), f"images non continues : {nums}")
    if "Id: " not in bloc:
        continue
    ident = re.search(r"Id: (\S+)", bloc).group(1)
    enonce = bloc.split("Énoncé:")[1].split("Étapes:")[0]
    etapes = bloc.split("Étapes:")[1].split("Solution:")[0]
    sol = bloc.split("Solution:")[1]
    ok("[IMAGE_" in enonce, f"{ident} : énoncé sans schéma")
    ok("[IMAGE_" in etapes, f"{ident} : corrigé sans schéma")
    nq = len(re.findall(r"^\d+\. ", enonce, re.M))
    sections = re.split(r"^## Question \d+ : ", etapes, flags=re.M)[1:]
    ok(nq == len(sections) == len(re.findall(r"^\d+\. ", sol, re.M)), f"{ident} : {nq} questions, corrigé et solution alignés")
    for k, sec in enumerate(sections, 1):
        ok(sec.count("::: methode") >= 1 and sec.count("::: etape") >= 1 and sec.count("::: resultat") == 1,
           f"{ident} Q{k} incomplète (méthode, étape, résultat)")
        ok(sec.index("::: methode") < sec.index("::: etape") < sec.index("::: resultat"), f"{ident} Q{k} ordre")
        ok("::: attention Erreur fréquente" in sec, f"{ident} Q{k} sans erreur fréquente")
    ok("::: retenir" in etapes, f"{ident} : pas de « retenir » à la fin des étapes")
for t_ in (COURS, FICHE, EXOS):
    for ligne in t_.splitlines():
        if ligne.startswith("|"):
            ok(ligne.count("|") <= 4, f"tableau trop large pour le téléphone : {ligne}")


# ---------------------------------------------------------------- largeur des formules et du code (téléphone)
def visible(s):
    s = re.sub(r"\\(mathrm|text|ce|operatorname)\{([^{}]*)\}", r"\2", s)
    for _ in range(3):
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}",
                   lambda m: m.group(1) if len(m.group(1)) > len(m.group(2)) else m.group(2), s)
    s = re.sub(r"\\(times|cdot|approx|leq|geq|le|ge|lt|gt|quad|qquad|longrightarrow|rightarrow|to|iff)\b", " x ", s)
    s = re.sub(r"\\(eta|Delta|rho|tau|lambda|sigma|mu|pi|theta|omega|alpha|beta|gamma|varphi|phi|Pi|varepsilon|ell)\b", "x", s)
    s = re.sub(r"\\(sin|cos|tan|log|ln|exp|sum)\b", "fff", s)
    s = re.sub(r"\\[a-zA-Z]+", "", s)
    s = s.replace("{,}", ",").replace("->", ">")
    s = re.sub(r"[{}&^_\\]", "", s)
    return len(s.replace(" ", ""))


larges = []
for nom, t_ in (("cours", COURS), ("fiche", FICHE), ("exercices", EXOS)):
    for m in re.finditer(r"\$\$(.*?)\$\$", t_, re.S):
        for ligne in m.group(1).split("\\\\"):
            ligne = ligne.replace(r"\begin{aligned}", "").replace(r"\end{aligned}", "")
            if visible(ligne) > 30:
                larges.append(f"{nom} ({visible(ligne)}) : {ligne.strip()[:110]}")
            OK[0] += 1
    sans = re.sub(r"```.*?```", "", re.sub(r"\$\$.*?\$\$", "", t_, flags=re.S), flags=re.S)
    for m in re.finditer(r"\$([^$\n]+)\$", sans):
        if visible(m.group(1)) > 28:
            larges.append(f"{nom} en ligne ({visible(m.group(1))}) : {m.group(1)[:110]}")
        OK[0] += 1
ok(not larges, "formules trop larges pour le téléphone :\n" + "\n".join(larges))
for code in BLOCS_PYTHON:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne de code trop longue (> 36) : {ligne!r}")

print(f"TOUT EST JUSTE : {OK[0]} contrôles.")
