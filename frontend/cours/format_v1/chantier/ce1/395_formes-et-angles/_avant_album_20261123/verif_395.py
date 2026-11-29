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


# ================================================================ contrôles propres à la notion 395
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
