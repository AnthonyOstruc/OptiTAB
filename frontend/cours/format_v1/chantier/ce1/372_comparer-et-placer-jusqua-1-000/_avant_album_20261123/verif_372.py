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


# ================================================================ contrôles propres à la notion 372
# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('fig372',ICI/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)

# Chaque relation imprimée, y compris les suites, est contrôlée terme par terme.
relations=0
for name,t in [('cours',COURS),('fiche',FICHE),('exercices',EXOS)]:
 for m in re.finditer(r'\$\$(.*?)\$\$|\$([^$\n]+)\$',t,re.S):
  f=(m[1] if m[1] is not None else m[2]).replace(r'\,','').replace(r'\times','*')
  f=re.sub(r'(?<=\d)[ \u00a0\u202f](?=\d{3}(?!\d))','',f).strip()
  if f in ['<','>','=']:continue
  parts=re.split(r'([<>=])',f)
  if len(parts)<3:continue
  ok(len(parts)%2==1,name+' relation lisible')
  for j in range(1,len(parts),2):
   a=S.sympify(parts[j-1]);b=S.sympify(parts[j+1]);op=parts[j]
   ok(bool(a<b if op=='<' else a>b if op=='>' else a==b),name+' '+f);relations+=1
ok(relations>=50,'comparaisons et calculs couverts')

# Données et réponses vérifiées indépendamment des textes de rédaction.
EXPECTED={
'4975':[[420,450,480],[10],[440],[500],[480,450,420]],
'4976':[[306,360,721,719,500,500],[306],[306,360,500],[710,719,720],[720,721]],
'4977':[[324,342,400,423,432],[432],[400],[300,342,400],[342,400,423,430,432]],
'4978':[[500,568,600],[560,568,570],[8],[2],[568,570]],
'4979':[[800,801],[800],[801],[2],[800,801,810]],
'4980':[[600],[500],[800],[4],[]],
'4981':[[403,398],[398,400],[2],[3],[5]],
'4982':[[1],[242,4,246],[238],[240,246,250],[8]],
'4983':[[490,509],[500,509,600],[490,500,509],[10],[19]],
'nouveau-1':[[10],[970],[900,970,1000],[907,970,907],[3,30]]}
blocs=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
for b in blocs:
 ident=re.search(r'^Id: (\S+)',b,re.M)[1]
 en=b.split('Énoncé:')[1].split('Étapes:')[0]
 et=b.split('Étapes:')[1].split('Solution:')[0]
 results=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S)
 sol=re.findall(r'^\d+\. (.*)',b.split('Solution:')[1],re.M)
 ok(len(results)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(results==sol,ident+' réponses identiques mot pour mot')
 for j,(res,att) in enumerate(zip(results,EXPECTED[ident]),1):
  res=res.replace(r'\,','');res=re.sub(r'(?<=\d)[ \u00a0\u202f](?=\d{3}(?!\d))','',res)
  ok(list(map(int,re.findall(r'\d+',res)))==att,f'{ident} Q{j} valeurs exactes')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' ordre résultat et erreur')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(x['id']) for x in meta['exercices']}==set(EXPECTED)-{'nouveau-1'},'aucun identifiant perdu')
ok(sorted([423,342,432,324,400])==[324,342,400,423,432],'tri des cinq cartes')
ok(sorted([423,342,432,400,430])==[342,400,423,430,432],'retrait de 324 puis insertion de 430, cinq cartes')
ok(sorted([215,251,205,312,250])==[205,215,250,251,312],'cours : cartes en ordre croissant')
ok(sorted([215,251,205,312,250],reverse=True)==[312,251,250,215,205],'cours : cartes en ordre décroissant')
ok(sorted([215,250,251,312,240])==[215,240,250,251,312],'cours : retrait de 205 puis insertion de 240, cinq cartes')
ok(list(range(357,360))==[357,358,359],'cours : entiers strictement entre 356 et 360')
ok(list(range(320,361,10))==[320,330,340,350,360],'cours : pas de dix')
ok(list(range(320,324))==[320,321,322,323],'cours : pas de un')
ok(list(range(800,802))==[800,801],'entiers strictement compris entre 799 et 802')
for a,b,dist in [(568,560,8),(570,568,2),(400,398,2),(403,400,3),(403,398,5),(500,490,10),(509,490,19),(246,238,8),(1000,970,30)]:
 egal(a-b,dist,0,'écart entier')
for n,lower,upper,step in [(342,300,400,100),(719,710,720,10),(568,500,600,100),(568,560,570,10),(801,800,810,10),(509,500,600,100),(246,240,250,10),(970,900,1000,100)]:
 ok(lower<n<upper and upper-lower==step and lower%step==0,f'{n} encadrement consécutif')
for a,k,step,b in [(400,2,10,420),(400,5,10,450),(400,8,10,480),(480,2,10,500),(0,6,100,600),(600,2,100,800),(242,4,1,246),(242,-4,1,238),(940,3,10,970)]:
 egal(a+k*step,b,0,'déplacement sur la graduation')

# Géométrie et échelles relues dans les mêmes données que les figures.
ok(len(F.FIGURES)==25,'25 figures calculées')
for name,recs in F.SPECS.items():
 for item in recs:
  if item['kind']=='axis':
   a,b,s=item['start'],item['end'],item['step']
   ok(0<=a<b<=1000 and (b-a)%s==0,name+' intervalle régulier')
   ticks=list(range(a,b+1,s))
   for n in item['known']:ok(n in ticks,name+' étiquette sur un trait')
   for label,n in item['points']:
    ok(a<=n<=b,name+' point dans le domaine')
    x=item['width']*(n-a)/(b-a)
    ok(0<=x<=item['width'],name+' abscisse calculée')
    ok(f'{x:.5f}' in F.FIGURES[name],name+' position réellement dessinée')
  elif item['kind']=='distances':
   a,m,b=item['values'];ok(item['distances']==[m-a,b-m],name+' cotes exactes')
  elif item['kind']=='cards' and item['cor']:
   ok(item['values']==sorted(item['values']),name+' cartes rangées')
  elif item['kind']=='bounds':
   for a,b in item['pairs']:ok(a<item['value']<b,name+' bornes')
for k in range(1,11):
 ok('otGreenDark' not in F.FIGURES[f'ex{k}_en'],f'ex{k} sans réponses vertes')
 ok('otGreenDark' in F.FIGURES[f'ex{k}_cor'],f'ex{k} corrigé en vert')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours développé et illustré')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche complète')
ok('306719' not in TOUT,'comparaisons corrompues lors de la conversion remplacées')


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
