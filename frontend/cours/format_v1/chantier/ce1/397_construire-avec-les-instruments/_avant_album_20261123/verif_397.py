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


# ================================================================ contrôles propres à la notion 397
# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json,math
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f397',ICI/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
IDS=[str(i) for i in range(5200,5209)]+['nouveau-1']
ANSWER=[['2 carreaux à droite et 2 vers le haut.','2 carreaux à droite et 2 vers le bas.','En conservant les déplacements et en revenant à A.','Avec l’équerre, à chaque sommet.','Elle possède quatre côtés égaux et quatre angles droits.'],['AB de 5 cm.','AD de 3 cm, avec un angle droit en A.','BC de 3 cm, avec un angle droit en B.','En reliant C à D.','Deux côtés de 5 cm, deux de 3 cm et quatre angles droits.'],['AB et AD.','2 cm.','4 cm.','À 2 cm de B sur la direction de son angle droit.','Quatre angles droits et les longueurs 4 cm et 2 cm.'],['AB de 4 cm.','Sur A.','À 3 cm de A, avec un angle droit en A.','En reliant B à C.','L’angle en A doit être droit.'],['3 cm chacun.','Les quatre angles droits.','A et C.','Deux triangles rectangles.','Ils se superposent par pliage.'],['4 carreaux.','3 carreaux.','4 carreaux à droite de A.','3 carreaux au-dessus de A, puis relier les trois sommets.','En comparant les déplacements et les trois côtés.'],['6 cm, 2 cm, 6 cm et 2 cm.','Quatre angles droits.','Sur A.','2 cm, de A jusqu’à D.','Rectangle contrôlé ; cercle de centre A passant par D.'],['Quatre côtés de même longueur.','Les quatre angles droits.','Une équerre.','Non.','Après avoir vérifié les quatre angles droits.'],['5 cm et 2 cm.','Quatre angles droits.','Tracer AB de 5 cm.','Construire les deux côtés de 2 cm à angle droit, puis fermer le rectangle.','Avec une règle et une équerre, en comparant les mêmes mesures.'],['4 cm.','4 cm.','À 4 cm de B, à angle droit avec BA et du même côté de AB que D.','Les quatre angles droits.','Non, BC doit mesurer 4 cm et non 3 cm.']]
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
 iq=[3,5,5,5,4,4,5,5,5,4][k]
 ok('[IMAGE_2]' in re.split(r'^## Question \d+ : ',et,flags=re.M)[iq],ident+' image utile')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'anciens identifiants conservés')
ok('diagonale' not in TOUT.lower(),'segment intérieur décrit sans vocabulaire exigé au CE2')
ok(not re.findall(r'\$+(.*?)\$+',TOUT,re.S),'aucun calcul symbolique non vérifié dans le texte')
def dist(p,q):return math.hypot(q[0]-p[0],q[1]-p[1])
def dotat(p,a,b):return (a[0]-p[0])*(b[0]-p[0])+(a[1]-p[1])*(b[1]-p[1])
def rightindices(pts):return [i for i,p in enumerate(pts) if abs(dotat(p,pts[i-1],pts[(i+1)%len(pts)]))<1e-8]
EXPECTED={'c_rectangle':(5,3),'f_rectangle':(5,3),'c_partage':(3,3),'c_assemblage':(6,2)}
for k,ab,ad in [(2,5,3),(3,4,2),(4,4,3),(5,3,3),(7,6,2),(9,5,2),(10,4,4)]:
 for suffix in ['en','cor']:EXPECTED[f'ex{k}_{suffix}']=(ab,ad)
ok(len(F.FIGURES)==25,'25 figures')
for name,data in F.SPECS.items():
 kind=data['kind'];cor=data['cor'];code=F.FIGURES[name]
 if kind=='construction':
  a,b=EXPECTED[name];ok((data['a'],data['b'])==(a,b),name+' mesures du texte')
  tri=name.startswith('ex4_');diag=name=='c_partage' or name.startswith('ex5_');circle=name=='c_assemblage' or name.startswith('ex7_')
  ok((data['triangle'],data['diagonal'],data['circle'])==(tri,diag,circle),name+' construction exacte demandée')
  expected=[(0,0),(a,0),(0,b)] if tri else [(0,0),(a,0),(a,b),(0,b)]
  ok(data['points']==expected,name+' coordonnées indépendantes')
  ri=rightindices(expected);ok(ri==([0] if tri else [0,1,2,3]),name+' angles droits au bon endroit')
  egal(dist(expected[0],expected[1]),a,0,name+' première longueur')
  egal(dist(expected[0],expected[2] if tri else expected[3]),b,0,name+' deuxième longueur')
  if not tri:
   egal(dist(expected[1],expected[2]),b,0,name+' côté opposé BC')
   egal(dist(expected[2],expected[3]),a,0,name+' côté opposé CD')
   ok(expected[2][1]>0 and expected[3][1]>0,name+' C et D du même côté de AB')
  if cor:
   for p in expected:ok(F.coord(p) in code,name+' sommet effectivement tracé')
   for i in ri:ok(F.rightcode(expected,i) in code,name+' code exact après contrôle')
   ok('--cycle' in code,name+' contour fermé')
  else:
   ok('--cycle' not in code,name+' figure non complétée dans énoncé')
   ok('otGreenDark' not in code,name+' pas de corrigé dans énoncé')
   expected_visible=[0,1,3] if name.startswith(('ex3_','ex10_')) else [0]
   ok(data['visible']==expected_visible,name+' seulement les éléments donnés')
  if diag and cor:
   ok(F.coord(expected[0])+'--'+F.coord(expected[2]) in code,name+' segment AC exact')
   triangles=[[expected[i] for i in [0,1,2]],[expected[i] for i in [0,2,3]]]
   sets=[sorted(dist(p,t[(i+1)%3]) for i,p in enumerate(t)) for t in triangles]
   for v,w in zip(*sets):egal(v-w,0,8,name+' triangles superposables')
   # Le pli AC correspond ici à l’échange des coordonnées dans le carré.
   ok((expected[1][1],expected[1][0])==expected[3],name+' B superposé à D par pliage AC')
  if circle and cor:
   egal(dist(expected[0],expected[3]),2,0,name+' ouverture du compas AD')
   ok('circle (2)' in code and 'Centre A ; ouverture 2 cm' in code,name+' cercle de centre A passant D')
 elif kind=='grid':
  square=data['shape']=='square'
  raw=[(1,3),(3,5),(5,3),(3,1)] if square else [(1,1),(5,1),(1,4)]
  ok(data['raw']==raw,name+' modèle attendu')
  if square:
   moves=[(raw[(i+1)%4][0]-p[0],raw[(i+1)%4][1]-p[1]) for i,p in enumerate(raw)]
   ok(moves==[(2,2),(2,-2),(-2,-2),(-2,2)],name+' quatre déplacements contrôlés')
   for i,p in enumerate(raw):egal(dist(p,raw[(i+1)%4])**2,8,8,name+' côtés égaux')
   ok(len(rightindices(raw))==4,name+' quatre angles droits du carré oblique')
  else:
   egal(raw[1][0]-raw[0][0],4,0,name+' quatre carreaux horizontaux')
   egal(raw[2][1]-raw[0][1],3,0,name+' trois carreaux verticaux');ok(rightindices(raw)==[0],name+' triangle rectangle')
  for panel in data['panels']:
   pts=panel['points'];cy=panel['cy']
   for p,q in zip(pts,raw):
    egal(p[0]-(q[0]-3),0,8,name+' abscisse copiée');egal(p[1]-(q[1]-3+cy),0,8,name+' ordonnée copiée')
   if panel['complete']:
    for p in pts:ok(F.coord(p) in code,name+' sommet du modèle ou de la copie tracé')
    if cor:
     for i in rightindices(pts):ok(F.rightcode(pts,i) in code,name+' code corrigé')
  ok(len(data['panels'])==(1 if cor else 2),name+' modèle et quadrillage vide avant correction')
  if not cor:ok(data['panels'][0]['complete'] and not data['panels'][1]['complete'],name+' cible inachevée')
 elif kind=='candidates':
  for k,row in enumerate(data['rows']):
   pts=row['points'];ri=rightindices(pts)
   for i,p in enumerate(pts):egal(dist(p,pts[(i+1)%4])-3,0,8,name+' quatre côtés égaux dans chaque possibilité')
   ok(ri==([0,1,2,3] if k==0 else []),name+' deux possibilités d’angles')
   if cor:
    for i in ri:ok(F.rightcode(pts,i) in code,name+' codes seulement sur angles droits')
   else:ok('Angles non droits' not in code and '4 angles droits' not in code,name+' conclusions non écrites')
 else:ok(False,name+' type inconnu')
 if cor:ok(F.G in code,name+' compléments verts')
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
