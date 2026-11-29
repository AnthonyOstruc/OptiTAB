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


# ================================================================ contrôles propres à la notion 374
# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('fig374',ICI/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
ok(not any(c in TOUT for c in ['\t','\b','\f']),'aucun antislash LaTeX corrompu')
relations=0;trous=0;x=S.Symbol('x')
complements={4994:60,4995:9,4993:19,4998:29,4996:2,4997:132,4999:80,5001:29,5000:19}
def calcule(texte,ident=None):
 global relations,trous
 for m in re.finditer(r'\$\$(.*?)\$\$|\$([^$\n]+)\$',texte,re.S):
  f=(m[1] if m[1] is not None else m[2]).replace(r'\times','*');parts=f.split('=')
  if len(parts)<2:continue
  if r'\ldots' in f:
   ok(ident in complements,'trou dans un exercice connu')
   match=re.fullmatch(r'\s*(\d+)\s*\+\s*\\ldots\s*=\s*(\d+)\s*',f)
   ok(match is not None,'forme du complément à recalculer')
   a,z=map(int,match.groups());answer=25 if (a,z)==(275,300) else complements[ident]
   egal(z-a,answer,0,'complément imprimé '+f)
   parts=[p.replace(r'\ldots',str(answer)) for p in parts];trous+=1
  for a,b in zip(parts,parts[1:]):
   egal(int(S.sympify(a)),int(S.sympify(b)),0,'égalité imprimée '+f);relations+=1
calcule(COURS);calcule(FICHE)
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok(len(blocks)==10,'dix exercices')
expected={
'4994':[294,294,295,60,304], '4995':[177,178,177,9,187],
'4993':[194,195,194,19,204], '4998':[89,90,89,29,99],
'4996':[2,78,70,2,80], '4997':[378,386,378,132,388],
'4999':[367,367,368,80,377], '5001':[356,357,356,29,366],
'5000':[475,476,475,19,485], 'nouveau-1':[285,295,267,62,267]}
results={}
for b in blocks:
 ident=re.search(r'^Id: (\S+)',b,re.M)[1];calcule(b,int(ident) if ident.isdigit() else None)
 en=b.split('Énoncé:')[1].split('Étapes:')[0];et=b.split('Étapes:')[1].split('Solution:')[0]
 res=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S);results[ident]=res
 sol=re.findall(r'^\d+\. (.*)',b.split('Solution:')[1],re.M)
 ok(len(res)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(res==sol,ident+' solution identique aux résultats')
 for j,(txt,att) in enumerate(zip(res,expected[ident]),1):ok(str(att) in re.findall(r'\d+',txt),f'{ident} Q{j} réponse attendue')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités, y compris les trous, contrôlées')
ok(trous==11,'onze additions à trou vérifiées')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(expected)-{'nouveau-1'},'identifiants existants conservés')

# Recalcul indépendant des réponses, sans lire les résultats du générateur.
cases=[(4994,234,60),(4995,168,9),(4993,175,19),(4998,60,29),(4996,68,2),(4997,246,132),(4999,287,80),(5001,327,29),(5000,456,19)]
for ident,a,b in cases:
 ans=expected[str(ident)]
 if ident==4996:egal(70-a,ans[0],0,'4996 premier complément')
 else:egal(a+b,ans[0],0,str(ident)+' somme première')
 egal((a+b)-a,ans[3],0,str(ident)+' complément')
 egal(a+b+10,ans[4],0,str(ident)+' dix de plus')
for ident,extras in [('4994',[(407,200,607),(650,70,720)]),('4995',[(472,19,491),(351,29,380)]),('4998',[(401,9,410)]),('4997',[(378,45,423)])]:
 for a,b,c in extras:
  egal(a+b,c,0,ident+' autre calcul Q1');ok(str(c) in results[ident][0],ident+' résultat secondaire imprimé')
ok('25' in results['4996'][0],'second complément imprimé')
egal(300-275,25,0,'second complément à trois cents')
for a,b,c in [(238,47,285),(238,57,295),(238,29,267),(238,62,300),(30,1,31),(327,31,358),(327,29,356)]:egal(a+b,c,0,'sommes et erreur de compensation')

# Figure : données mathématiques et géométrie recalculées.
ok(len(F.FIGURES)==25,'vingt-cinq figures')
expected_figs={
'c_decomposition':(246,[100,30,2]),'c_detour':(246,[20,-1]),'f_detour':(246,[20,-1]),
'ex1':(234,[60]),'ex2':(168,[10,-1]),'ex3':(175,[20,-1]),'ex4':(60,[30,-1]),
'ex6':(246,[100,30,2]),'ex8':(327,[30,-1]),'ex10':(238,[40,7])}
for name,d in F.SPECS.items():
 code=F.FIGURES[name];kind=d['kind']
 if kind=='flow':
  key=name.rsplit('_',1)[0] if name.startswith('ex') else name
  a,steps=expected_figs[key];ok((d['start'],d['steps'])==(a,steps),name+' données du texte')
  v=[a]
  for n in steps:v.append(v[-1]+n)
  ok(v==d['values'],name+' totaux successifs')
  if name.endswith('_en'):ok(code.count('?')==len(steps) and F.G not in code,name+' résultats inconnus non révélés')
 elif kind=='parts':
  a,b=(287,80) if name.startswith('ex7') else (456,19)
  ok((d['a'],d['b'])==(a,b),name+' parties du texte')
  egal(d['total'],a+b,0,name+' somme')
  egal(d['cut']/7,r(a/(a+b),9),9,name+' longueur à l’échelle')
  if name.endswith('_en'):ok('Total : ?' in code and F.G not in code,name+' total masqué')
 elif kind=='complement':
  ok(d['values']==[275,280,300],name+' trajet du texte')
  egal((d['mid']-d['start'])*d['scale'],1.4,8,name+' point intermédiaire à l’échelle')
  egal(d['end']-d['start'],25,0,name+' complément')
  if name.endswith('_en'):ok(code.count('?')==3 and F.G not in code,name+' trois ajouts masqués')
 elif kind=='table':
  for row,v in zip(d['rows'],[234,294]):egal(sum(n*p for n,p in zip(row,[100,10,1])),v,0,'table C D U')
  egal(d['start']+d['add'],d['total'],0,'table ajout de dizaines')
 if name.endswith('_cor'):ok(F.G in code,name+' correction complétée en vert')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours long et quatre figures')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche avec figure et erreurs')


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
