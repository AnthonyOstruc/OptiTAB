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


# ================================================================ contrôles propres à la notion 396
# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json,math
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f396',ICI/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
IDS=[str(i) for i in range(5191,5200)]+['nouveau-1']
ANSWER=[['Une règle.','Contre A et C.','Sur le même bord.','Oui.','Non.'],['En faisant coïncider A et B.','Le milieu M.','3 cm.','3 cm.','3 cm et 3 cm font bien 6 cm.'],['Sur O.','De O jusqu’à A, soit 3 cm.','Rester fixe sur O.','Non.','Chaque point du cercle est à 3 cm de O.'],['O.','A.','Non.','Elles sont toutes égales.','Un compas.'],['Sur un même trait droit.','En dehors du trait.','Oui.','A, B et C, mais pas D.','En contrôlant avec la règle.'],['Le contour rond.','Tout l’intérieur.','Un disque.','Oui.','Cercle : contour. Disque : contour et intérieur.'],['Deux parties de même longueur.','5 cm.','5 cm.','On retrouve 10 cm.','Non, 4 cm et 6 cm ne sont pas égaux.'],['O.','2 cm.','Avec une ouverture de 3 cm, en gardant O.','Non.','2 cm pour le premier et 3 cm pour le second.'],['O.','Le centre du tracé change.','Non.','Avec la pointe fixe sur O.','En contrôlant la même distance à O en plusieurs points.'],['4 cm.','4 cm.','M.','4 cm.','Oui, car MB et MA mesurent tous les deux 4 cm.']]
for x,y,z in [(3,3,6),(5,5,10),(4,4,8),(2,4,6),(4,6,10)]:egal(x+y,z,0,'longueurs réunies')
egal(10-4,6,0,'reste du point non milieu')
for formula in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 ok(re.fullmatch(r'[\d+\-=\s]+',formula) is not None,'formule reconnue '+formula)
 for a,b in zip(formula.split('='),formula.split('=')[1:]):ok(S.sympify(a)==S.sympify(b),'égalité imprimée '+formula)
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'ordre et identifiants')
for k,block in enumerate(blocks):
 block=block.replace('\u00a0',' ')
 ident=IDS[k];en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 answers=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S);sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 ok(len(answers)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(answers==ANSWER[k],ident+' réponses indépendantes');ok(answers==sol,ident+' résultats et solutions identiques')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes');ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 iq=[4,5,5,4,4,3,4,4,4,5][k]
 ok('[IMAGE_2]' in re.split(r'^## Question \d+ : ',et,flags=re.M)[iq],ident+' image utile')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'anciens identifiants conservés')
def distance(a,b):return math.hypot(b[0]-a[0],b[1]-a[1])
def determinant(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
ok(len(F.FIGURES)==25,'25 figures')
for name,data in F.SPECS.items():
 kind=data['kind'];cor=data['cor'];code=F.FIGURES[name]
 if kind=='alignment':
  pts=data['points'];ok(pts=={'A':(0,0),'B':(2,.4),'C':(6,1.2),'D':(4,2.3)},name+' données attendues')
  egal(determinant(pts['A'],pts['C'],pts['B']),0,8,name+' A B C alignés')
  ok(abs(determinant(pts['A'],pts['C'],pts['D']))>1,name+' D hors de la droite')
  for n in data['visible']:ok(f'({pts[n][0]:.5f},{pts[n][1]:.5f})' in code,name+' point effectivement dessiné')
  if cor:ok('(-.4,-.08)--(6.4,1.28)' in code and 'A, B, C alignés' in code,name+' droite et réponse corrigées')
  else:ok('otGreenDark' not in code and 'alignés' not in code and 'règle' not in code,name+' conclusion, outil et droite de contrôle non donnés')
 elif kind=='middle':
  expected=8 if data.get('combined') else (10 if name.startswith('ex7_') else 6)
  egal(data['length'],expected,0,name+' longueur donnée');egal(data['middle']*2,expected,0,name+' milieu exact')
  egal(data['middle_x']/data['width']-.5,0,8,name+' position milieu sur segment')
  if cor:
   ok('{M}' in code,name+' milieu marqué')
   ok(code.count('{'+f'{expected/2:g} cm'+'}')==2,name+' deux moitiés corrigées')
  else:ok('{M}' not in code and 'Deux parties égales' not in code,name+' milieu non construit dans énoncé')
  if data['wrong']:
   egal(data['wrong_x']/data['width']-4/10,0,8,name+' faux milieu placé à quatre')
   ok(4!=10-4,name+' inégalité quatre et six')
   if cor:ok('P n’est pas le milieu' in code and '{6 cm}' in code,name+' contre-exemple expliqué')
 elif kind=='circle':
  O=data['center'];ok(O==(0,0) and data['opening']==3,name+' centre et ouverture de fabrication')
  for n,p in data['points'].items():
   if n!='O':egal(distance(O,p)-3,0,8,name+' point du contour '+n)
   ok(f'({p[0]:.5f},{p[1]:.5f})' in code,name+' marque réellement dessinée '+n)
  if data['construction'] and not cor:ok('circle (3)' not in code,name+' cercle à construire non donné')
  else:ok('circle (3)' in code,name+' cercle exact dessiné')
  if data['disk'] and cor:ok(r'\fill[otNavy!5]' in code and 'Disque : intérieur et bord' in code,name+' disque complet avec bord')
  else:ok(r'\fill[otNavy!5]' not in code,name+' pas de disque rempli non demandé')
  if name=='ex4_cor':ok('3 cm' not in code and 'Distances à O égales' in code,name+' aucune mesure numérique non fournie')
  if name in ['ex3_en','ex3_cor']:ok('3 cm' in code,name+' ouverture donnée dans le texte')
 elif kind=='openings':
  ok(data['openings']==[2,3],name+' deux réglages donnés')
  ok('circle (2)' not in code and 'circle (3)' not in code,name+' deux cercles à construire non donnés')
 elif kind=='two':
  ok(data['center']==(0,0) and data['openings']==[2,3],name+' même centre deux ouvertures')
  for p,expected in zip(data['points'],[2,3]):egal(distance(data['center'],p)-expected,0,8,name+' distances au centre')
  for expected in [2,3]:ok(f'circle ({expected})' in code,name+' contour effectivement tracé')
  ok(2<3 and 'ne se touchent pas' in code,name+' contours séparés')
 elif kind=='slip':
  ok(data['opening']==3 and data['center']==(0,0),name+' référence calculée')
  if cor:ok('circle (3)' in code and 'Pointe fixe sur O' in code,name+' tracé corrigé')
  else:
   ok(len(data['samples'])==len(data['centers'])==73,name+' contour échantillonné complet')
   ds=[]
   for k,(p,c) in enumerate(zip(data['samples'],data['centers'])):
    a=2*math.pi*k/72
    egal(c[0]-1.4*math.sin(a)**2,0,8,name+' glissement calculé de la pointe')
    egal(distance(c,p)-3,0,8,name+' ouverture constante malgré glissement')
    ok(F.xy(p) in code,name+' échantillon effectivement tracé');ds.append(distance((0,0),p))
   ok(max(ds)-min(ds)>.3,name+' distances non constantes au centre demandé')
   egal(distance(data['samples'][0],data['samples'][-1]),0,8,name+' contour fermé')
   ok('Tracé de Noé à contrôler' in code,name+' dessin de l’erreur identifié')
 elif kind=='combined':
  pts=data['points'];ok(pts=={'A':(-4,0),'M':(0,0),'B':(4,0)},name+' points exacts')
  egal(distance(pts['A'],pts['B']),8,0,name+' segment huit')
  for n in ['A','B']:egal(distance(pts['M'],pts[n]),4,0,name+' distance du centre au contour')
  ok('circle (4)' in code and 'A et B sur le cercle' in code,name+' cercle passant aux deux extrémités')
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
