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


# ================================================================ contrôles propres à la notion 373
# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('fig373',ICI/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
ok(not any(c in TOUT for c in ['\t','\b','\f']),'aucun antislash LaTeX corrompu')
relations=0
for m in re.finditer(r'\$\$(.*?)\$\$|\$([^$\n]+)\$',TOUT,re.S):
 f=(m[1] if m[1] is not None else m[2]).replace(r'\times','*')
 parts=f.split('=')
 if len(parts)<2:continue
 for a,b in zip(parts,parts[1:]):
  egal(int(S.sympify(a)),int(S.sympify(b)),0,'égalité imprimée '+f);relations+=1
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités imprimées sont recalculées')

EXPECTED={
'4984':[[2],[],[],[],[]],
'4985':[[62],[62],[64],[70],[7]],
'4986':[[100],[98],[99],[5],[101]],
'4987':[[3],[],[],[],[]],
'4988':[[155,165],[125,135,145,155],[175],[5],[175,165]],
'4989':[[32,64],[2,4,8,16],[128],[6],[128,64]],
'4990':[[23],[1,3,5,7],[25],[12],[25,23]],
'4991':[[16,22],[1,2,4,7],[29],[7],[29,22]],
'4992':[[63],[36],[100],[36],[64]],
'nouveau-1':[[3],[30],[31],[10,30],[21,31]]}
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b];results={}
ok(len(blocks)==10,'dix exercices')
for b in blocks:
 ident=re.search(r'^Id: (\S+)',b,re.M)[1]
 en=b.split('Énoncé:')[1].split('Étapes:')[0]
 et=b.split('Étapes:')[1].split('Solution:')[0]
 res=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S);results[ident]=res
 sol=re.findall(r'^\d+\. (.*)',b.split('Solution:')[1],re.M)
 ok(len(res)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(res==sol,ident+' solutions identiques mot pour mot')
 for j,(text,att) in enumerate(zip(res,EXPECTED[ident]),1):ok(list(map(int,re.findall(r'\d+',text)))==att,f'{ident} Q{j} nombres exacts')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' résultat avant erreur')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(EXPECTED)-{'nouveau-1'},'tous les identifiants en ligne conservés')

def lettre(p,rang):return p[(rang-1)%len(p)]
for ident,p,rangs,att in [('4984','AB',[39,38,40,41],list('ABBA')),('4987','ABC',[60,59,61,63],list('CBAC'))]:
 ok([lettre(p,r) for r in rangs]==att,ident+' lettres recalculées')
 ok([s.removeprefix('La lettre ').rstrip('.') for s in results[ident][1:]]==att,ident+' lettres écrites')
ok('A B : 2 lettres.'==results['4984'][0] and 'A B C : 3 lettres.'==results['4987'][0],'longueur des motifs')
ok(lettre('AAB',30)=='B' and lettre('AAB',31)=='A','fanions : rangs 30 et 31')
ok(results['nouveau-1'][1]=='Au rang 30, on trouve B.' and results['nouveau-1'][2]=='Au rang 31, on trouve A.','fanions : lettres écrites')
fanions=''.join(lettre('AAB',r) for r in range(1,32))
egal(fanions[:30].count('B'),10,0,'dix B dans les trente premières places')
egal(fanions.count('A'),21,0,'vingt et un A dans les trente et une places')

# Règles des suites, sans formule hors du niveau CE1 dans les textes.
seq10=[125+10*j for j in range(6)];ok(seq10==[125,135,145,155,165,175],'pas de dix')
double=[2]
for _ in range(6):double.append(double[-1]*2)
ok(double==[2,4,8,16,32,64,128],'double à chaque rang')
odd=[1+2*j for j in range(13)];ok(odd==[1,3,5,7,9,11,13,15,17,19,21,23,25],'pas de deux')
grow=[1]
for step in range(1,8):grow.append(grow[-1]+step)
ok(grow==[1,2,4,7,11,16,22,29],'pas successifs de un à sept')
for total,rank,before,after in [(70,63,62,7),(105,100,99,5),(100,37,36,63),(100,36,35,64),(30,24,23,6),(30,23,22,7)]:
 egal(rank-1,before,0,'personnes devant');egal(total-rank,after,0,'personnes derrière');egal(before+1+after,total,0,'file entière')
ok([lettre('RST',r) for r in [23,24,25,26]]==list('STRS'),'cours et fiche : voisinage du rang 25')
ok([2,3,5,8,12,17,23]==[2]+[2+sum(range(1,j+1)) for j in range(1,7)],'cours : pas croissants depuis deux')
ok([3*2**j for j in range(5)]==[3,6,12,24,48],'cours : doubles depuis trois')
ok([210+10*j for j in range(5)]==[210,220,230,240,250],'cours : pas de dix depuis 210')

# Figures : rangs et lettres sont liés par le motif, comptes liés au total réel.
ok(len(F.FIGURES)==25,'25 figures')
for name,recs in F.SPECS.items():
 for item in recs:
  kind=item['kind']
  if kind=='motif':
   p=item['pattern'];indices=item['indices']
   ok(item['letters']==[lettre(p,r) for r in indices],name+' lettres calculées par rang')
   ok(all(b-a==1 for a,b in zip(indices,indices[1:])),name+' rangs consécutifs')
  elif kind=='file':
   ok(item['before']==item['rank']-1,name+' devant')
   ok(item['before']+1+item['after']==item['total'],name+' trois parties distinctes')
  elif kind=='seq':
   values=item['values'];ok(all(0<=v<=1000 for v in values),name+' valeurs CE1')
   if item['steps'] is not None:ok([b-a for a,b in zip(values,values[1:])]==item['steps'],name+' pas dessinés')
   if not item['cor']:ok(F.FIGURES[name].count('{?}')==len(values)-len(item['known']),name+' cases inconnues sans réponse')
  elif kind=='rank':ok(item['count']==8 and item['target']==5,name+' rang de X')
for k in range(1,11):
 ok('otGreenDark' not in F.FIGURES[f'ex{k}_en'],f'ex{k} aucune réponse verte dans l’énoncé')
 ok('otGreenDark' in F.FIGURES[f'ex{k}_cor'],f'ex{k} corrigé complété en vert')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours développé et illustré')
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
