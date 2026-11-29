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


# ================================================================ contrôles propres à la notion 371
# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
spec=importlib.util.spec_from_file_location('fig371',ICI/'figures/figures.py')
FM=importlib.util.module_from_spec(spec);spec.loader.exec_module(FM)
def val(c,d,u):return 100*c+10*d+u
def dec(n):return [n//100,n//10%10,n%10]

# Les données initiales ne sont pas déduites des réponses rédigées.
INPUTS=[('4966',[4,1,6],416),('4967',[5,12,7],627),('4968',[0,28,0],280),
('4969',[3,0,5],305),('4970',[2,9,14],304),('4971',[5,8,3],583),
('4972',[2,3,6],236),('4973',[4,8,17],497),('4974',[4,7,0],470),('nouveau-1',[1,24,15],355)]
for got,(ident,rep,total) in zip(FM.DATA,INPUTS):
 ok(got['id']==ident and got['rep']==rep,ident+' données des figures = énoncé')
 egal(val(*rep),total,0,ident+' total initial')

# Toutes les décompositions correctes utilisées dans les explications.
REPS={352:[[3,5,2],[2,15,2],[0,35,2],[3,4,12]],438:[[4,3,8]],306:[[3,0,6],[0,30,6]],
17:[[0,0,17],[0,1,7]],26:[[0,0,26],[0,2,6]],46:[[0,3,16],[0,4,6]],
130:[[0,13,0],[1,3,0]],330:[[2,13,0],[3,3,0]],304:[[2,9,14],[2,10,4],[3,0,4]],
416:[[4,1,6],[3,11,6],[0,41,6]],627:[[5,12,7],[6,2,7],[0,62,7]],
280:[[0,28,0],[2,8,0],[0,27,10]],305:[[3,0,5],[0,30,5],[2,10,5],[0,29,15]],
583:[[5,8,3],[0,58,3],[5,0,83],[4,18,3]],236:[[2,3,6],[1,13,6],[0,23,6],[2,2,16]],
497:[[4,8,17],[4,9,7],[0,49,7],[4,0,97]],407:[[4,0,7],[0,40,7],[3,10,7]],
355:[[1,24,15],[1,25,5],[3,5,5],[2,15,5],[0,35,5]]}
for total,reps in REPS.items():
 for rep in reps:egal(val(*rep),total,0,f'{total} et {rep}')
 for rep in reps:
  # Chaque nombre peut être rangé canoniquement en répétant les échanges.
  c,d,u=rep
  d+=u//10;u%=10;c+=d//10;d%=10
  ok([c,d,u]==dec(total),f'{rep} échanges successifs vers {total}')

# Les propositions fausses sont reconnues comme telles, et corrigées.
for rep,wrong,target in [([3,1,16],326,416),([0,3,5],35,305),([4,7,0],470,407),([0,35,15],365,355),([2,5,12],262,352)]:
 egal(val(*rep),wrong,0,'valeur réelle de la proposition erronée')
 ok(wrong!=target,'proposition rejetée pour le bon motif')

# Chaque égalité réellement imprimée est refaite, sans recopier sa valeur attendue.
equations=0
for name,t in [('cours',COURS),('fiche',FICHE),('exercices',EXOS)]:
 t=t.replace(r'\,','').replace(r'\times','*').replace('×','*')
 t=re.sub(r'(?<=\d)[ \u00a0\u202f](?=\d{3}(?!\d))','',t)
 for m in re.finditer(r'(?<!\d)(\d+(?:\s*[+*\-]\s*\d+)+)\s*=\s*(\d+)',t):
  egal(int(S.sympify(m[1])),int(m[2]),0,name+' '+m[0]);equations+=1
 for m in re.finditer(r'(?<!\d)(\d+)\s*=\s*(\d+(?:\s*[+*\-]\s*\d+)+)',t):
  egal(int(m[1]),int(S.sympify(m[2])),0,name+' '+m[0]);equations+=1
egalites_imprimees=re.sub(r'^===.*$','',TOUT,flags=re.M).count('=')
ok(equations==egalites_imprimees and equations>0,f'toutes les égalités du chapitre : {equations}')

EXPECTED={
'4966':[[416],[416,4,1,6],[3,11,6],[41,6],[326,416]],
'4967':[[120],[6,2,7],[627],[62,7],[10,1,100]],
'4968':[[280],[2,8],[280,8],[270],[27,10,280]],
'4969':[[305,3,0,5],[30,5],[2,10,5],[29,15,305],[3,5,35,305]],
'4970':[[14,1,4],[10],[3,0,4],[304],[10,1]],
'4971':[[583,8],[58,3],[5,83],[18,4,3],[8,80,58,3,583]],
'4972':[[2,3,6],[1,13,6],[23,6],[2,2,16],[236]],
'4973':[[9,7,4],[9,10],[497],[49,7],[4,97,497]],
'4974':[[470],[7,7],[4,0,7],[40,7],[3,10,7]],
'nouveau-1':[[24,240],[355],[3,5,5],[2,15,5],[35,5,355]]}
blocs=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok(len(blocs)==10,'dix exercices')
for b in blocs:
 ident=re.search(r'^Id: (\S+)',b,re.M)[1]
 enonce=b.split('Énoncé:')[1].split('Étapes:')[0]
 etapes=b.split('Étapes:')[1].split('Solution:')[0]
 resultats=re.findall(r'::: resultat\n(.*?)\n:::',etapes,re.S)
 sols=re.findall(r'^\d+\. (.*)',b.split('Solution:')[1],re.M)
 ok(resultats==sols,ident+' solutions identiques mot pour mot')
 ok(len(resultats)==len(re.findall(r'^\d+\. ',enonce,re.M))==5,ident+' cinq questions')
 for j,(res,att) in enumerate(zip(resultats,EXPECTED[ident]),1):
  ok(list(map(int,re.findall(r'\d+',res)))==att,f'{ident} Q{j} valeurs exactes')
 for sec in re.split(r'^## Question \d+ : ',etapes,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes distinctes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' ordre corrigé')
 ok(len(etapes)>=3000,ident+' corrigé développé')
 ok('::: retenir' in etapes.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(EXPECTED)-{'nouveau-1'},'tous les identifiants en ligne conservés')

# Les pièces dessinées partagent une unité d'aire ; aucune quantité n'est placée à vue.
ok(len(FM.FIGURES)==25,'25 figures')
for name,rep in {'ex1_cor':[3,11,6],'ex4_cor':[2,10,5],'ex7_cor':[0,23,6]}.items():
 ok(any(r_['kind']=='collection' and r_['rep']==rep for r_ in FM.SPECS[name]),name+' décomposition demandée à la question de son insertion')
ok(any(r_['kind']=='table' and r_['reps']==[[5,0,83]] for r_ in FM.SPECS['ex6_cor']),'ex6_cor centaines complètes et reste')
for name,records in FM.SPECS.items():
 pieces=[]
 for item in records:
  if item['kind']=='piece':
   pieces.append(item)
   egal(item['w']*item['h']/item['unit']**2,item['value'],6,name+' valeur de la pièce dessinée')
  elif item['kind']=='collection':
   ok(sum(p['value'] for p in pieces)==item['value'],name+' total des pièces')
   ok([sum(p['value']==v for p in pieces) for v in [100,10,1]]==item['rep'],name+' comptage par rang')
   ok(len({p['unit'] for p in pieces})<=1,name+' unité graphique commune')
   pieces=[]
  elif item['kind']=='exchange':
   ok(val(*item['start'])==val(*item['end']),name+' conservation de la quantité')
  elif item['kind']=='table':
   for rep in item['reps']:egal(val(*rep),item['value'],0,name+' rangs de la figure')
 if name.startswith('en'):ok('otGreenDark' not in FM.FIGURES[name],name+' sans réponse verte')
 if name.startswith('ex'):ok('otGreenDark' in FM.FIGURES[name],name+' corrigé complété')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')>=3,'cours développé et illustré')
ok('::: prerequis' in COURS,'prérequis')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche complète')
ok(not BLOCS_PYTHON,'pas de programmation ajoutée au CE1')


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
