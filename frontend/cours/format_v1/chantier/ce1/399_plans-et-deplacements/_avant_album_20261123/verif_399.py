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


# ================================================================ contrôles propres à la notion 399
# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json,math,importlib.util
_liens=json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel,_logique in _liens.items():EXOS=re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique,EXOS,flags=re.M)
TOUT=COURS+FICHE+EXOS
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
IDS=['5218','5219','5220','5223','5221','5222','5225','5224','5226','nouveau-1']
ANSWER=[['Vers le haut.','2 cases.','Non.','Vers la droite du plan.','2 cases au-dessus et 1 à droite du départ.'],['Vus de dessus.','Par exemple la classe, la cour et la cantine.','Avec leur nom ou une légende.','En comparant les voisinages et les directions.','Pour garder un plan simple et lisible.'],['Le repère : la porte.','Réponse selon la pièce : un objet proche de la porte, nommé précisément.','Réponse selon la pièce : un objet éloigné de la porte, nommé précisément.','En utilisant la même porte comme repère.','Oui, cela dépend du repère.'],['Le départ et la direction du regard.','Une instruction de rotation à droite ou à gauche.','Une instruction pour avancer avec le nombre de cases.','Au plus 10 instructions et 3 virages.','En faisant suivre le trajet depuis les mêmes repères.'],['Vers la droite du plan.','Vers le bas du plan.','Non.','Une case vers le bas.','Vers le haut du plan.'],['2 cases au-dessus du départ.','Vers la droite.','Vers le bas.','Sur la même ligne que le départ.','3 cases à droite du départ, en regardant vers le bas.'],['Deux lieux connus, par exemple l’école et sa cour.','Parce que le plan simplifie la photographie.','En alignant les mêmes repères et les mêmes directions.','Leurs positions et leurs voisins.','En montrant les mêmes lieux avec un repère commun.'],['1 case vers le haut, puis 2 vers la droite.','1 case vers le bas, puis 2 vers la gauche.','Au point de départ.','Vers le haut du plan.','4 virages et 4 déplacements.'],['Non.','Son orientation.','Sa direction de départ.','Vers le haut du plan.','Tourner à droite change le regard, sans déplacer le pion.'],['Vers la droite du plan.','2 cases à droite de D.','Vers le haut du plan.','Vers la droite du plan.','3 cases à droite et 1 au-dessus de D, en regardant vers la droite.']]
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'identifiants dans ordre pédagogique')
for k,b in enumerate(blocks):
 en=b.split('Énoncé:')[1].split('Étapes:')[0];et=b.split('Étapes:')[1].split('Solution:')[0]
 a=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S);sol=re.findall(r'^\d+\. (.*)',b.split('Solution:')[1],re.M)
 ok(a==ANSWER[k],IDS[k]+' cinq réponses vérifiées indépendamment');ok(a==sol,IDS[k]+' solutions identiques')
 ok(len(re.findall(r'^\d+\. ',en,re.M))==5,IDS[k]+' cinq questions')
 secs=re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]
 for sec in secs:ok(sec.count('::: etape ')==2 and '::: attention Erreur fréquente' in sec,IDS[k]+' explications complètes')
 ok('[IMAGE_2]' in secs[[5,4,4,5,4,5,4,4,4,5][k]-1],IDS[k]+' image au bon endroit')
 if k in [1,2]:ok('adapter à ton espace réel' in en,IDS[k]+' exemple et espace réel distingués')
 if k==6:ok('ne remplace pas le vrai plan' in en and 'pas forcément été fabriqué' in et,'vrai support et illustration distingués')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'tous anciens identifiants conservés')
ok(not re.findall(r'\$+(.*?)\$+',TOUT,re.S),'aucune formule symbolique non contrôlée')
sp=importlib.util.spec_from_file_location('f399',ICI/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
EXPECTED={
'simple':((1,1),0,[('A',2),('R',0),('A',1)],(2,3,1)),
'droite':((2,3),1,[('R',0),('A',1)],(2,2,2)),
'trois':((1,1),0,[('A',2),('R',0),('A',3),('R',0),('A',2)],(4,1,2)),
'retour':((1,1),0,[('A',1),('R',0),('A',2),('R',0),('A',1),('R',0),('A',2),('R',0)],(1,1,0)),
'noe':((2,2),3,[('R',0)],(2,2,0)),
'neuf':((1,1),1,[('A',2),('L',0),('A',1),('R',0),('A',1)],(4,2,1)),
'libre':((1,1),0,[('A',2),('R',0),('A',2),('R',0),('A',1),('L',0),('A',1)],(4,2,1))}
def simulate(start,d,instructions):
 x,y=start;records=[(x,y,d)];moves=[]
 for op,n in instructions:
  if op=='R':d={0:1,1:2,2:3,3:0}[d]
  elif op=='L':d={0:3,3:2,2:1,1:0}[d]
  else:
   before=(x,y)
   if d==0:y+=n
   elif d==1:x+=n
   elif d==2:y-=n
   else:x-=n
   moves.append((before,(x,y)))
  records.append((x,y,d))
 return records,moves
ok(len(F.FIGURES)==25,'25 figures')
for name,data in F.SPECS.items():
 code=F.FIGURES[name];typ=data['type'];cor=data['cor']
 if typ=='route':
  start,d,ins,end=EXPECTED[data['key']]
  ok((data['start'],data['direction'],data['instructions'])==(start,d,ins),name+' instructions exactes du texte')
  states,moves=simulate(start,d,ins);ok(data['states']==states and data['moves']==moves,name+' simulation indépendante de toutes les étapes')
  ok(states[-1]==end,name+' arrivée et regard indépendants')
  for x,y,df in states:ok(0<=x<=5 and 0<=y<=4 and 0<=df<=3,name+' reste dans quadrillage')
  for k,(op,n) in enumerate(ins):
   old,new=states[k:k+2]
   if op!='A':ok(old[:2]==new[:2],name+' pivot sans déplacement')
   else:egal(abs(new[0]-old[0])+abs(new[1]-old[1]),n,0,name+' nombre exact de passages')
  ok(len(ins)<=15 and sum(op!='A' for op,n in ins)<=4,name+' limites CE1')
  if data['key']=='libre':ok(len(ins)<=10 and sum(op!='A' for op,n in ins)<=3,name+' contraintes exercice dix et trois')
  if cor:
   for p,q in moves:ok(F.xy(p)+'--'+F.xy(q) in code,name+' segments réellement tracés')
   x,y,df=states[-1];vectors=[(0,.36),(.36,0),(0,-.36),(-.36,0)];dx,dy=vectors[df]
   ok(F.xy((x,y))+'--'+F.xy((x+dx,y+dy)) in code,name+' flèche finale dans bon sens')
  else:ok('otGreenDark' not in code and 'circle (.12)' not in code,name+' aucun trajet ni arrivée révélés')
 elif typ=='turns':
  ok([(r['before'],r['after']) for r in data['rows']]==[(0,1),(1,2),(2,3),(3,0)],name+' quatre quarts de tour corrects')
  for row in data['rows']:
   ok(F.arrow(row['p'],row['before'],F.B) in code,name+' avant effectivement tracé');ok(F.arrow(row['q'],row['after'],F.G) in code,name+' après effectivement tracé')
 elif typ=='plan':
  z=data['zones'];ok(z=={'classe':(-2,1.7,2.8,1.6),'cour':(1.6,0,2.4,5),'cantine':(-2,-1.7,2.8,1.6)},name+' dispositions de exemple')
  for key,(x,y,w,h) in z.items():
   ok(f'({x-w/2},{y-h/2}) rectangle ({x+w/2},{y+h/2})' in code,name+' zone réellement dessinée')
  ok(z['classe'][0]==z['cantine'][0]<z['cour'][0] and z['classe'][1]>z['cantine'][1],name+' voisinages cohérents')
  if not cor:ok(all(s not in code for s in ['Classe','Cour','Cantine']),name+' noms laissés à proposer')
 elif typ=='room':
  ok(data['door']==(0,0) and data['chair']==(1,1) and data['table']==(4,4),name+' positions partagées')
  egal(sum(v*v for v in data['chair']),2,0,name+' distance chaise au carré');egal(sum(v*v for v in data['table']),32,0,name+' distance table au carré')
  ok(sum(v*v for v in data['chair'])<sum(v*v for v in data['table']),name+' chaise plus proche que table de porte')
  egal(5-data['table'][1],1,0,name+' table proche du mur du haut')
  if not cor:ok('Près' not in code and 'Loin' not in code,name+' relations à observer')
 elif typ=='supports':
  items=data['items'];left=items[:2];right=items[2:]
  for a,b in zip(left,right):
   egal(b['point'][0]-a['point'][0]-4.4,0,8,name+' même disposition translatée');egal(b['point'][1]-a['point'][1],0,8,name+' même orientation')
  ok('vrai plan et une vraie photo' in code,name+' illustration annoncée')
 else:ok(False,name+' type reconnu')
 if cor:ok(F.G in code,name+' compléments verts')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche complète')
ok('quinze instructions, dont quatre virages' in COURS,'limite programme officiel')
egal(len(EXPECTED['simple'][2]),3,0,'cours exemple trois instructions')
egal(len(EXPECTED['trois'][2]),5,0,'cours exemple cinq instructions')
egal(len(EXPECTED['retour'][2]),8,0,'cours retour huit instructions')
egal(sum(op!='A' for op,n in EXPECTED['retour'][2]),4,0,'cours quatre virages')
egal(sum(op=='A' for op,n in EXPECTED['retour'][2]),4,0,'cours quatre avancées')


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
