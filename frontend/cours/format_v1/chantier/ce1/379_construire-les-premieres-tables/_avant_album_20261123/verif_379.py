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


# ================================================================ contrôles propres à la notion 379
# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f379',ICI/'figures/figures.py')
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
CASES={'5038':(5,4,20),'5039':(2,8,16),'5040':(5,9,45),'5042':(5,3,15),'5043':(4,9,36),'5041':(4,6,24),'5044':(8,5,40),'5045':(3,10,30)}
TABLE3=[0,3,6,9,12,15,18,21,24,27,30]
TABLES={2:[0,2,4,6,8,10,12,14,16,18,20],3:TABLE3,4:[0,4,8,12,16,20,24,28,32,36,40],5:[0,5,10,15,20,25,30,35,40,45,50],10:[0,10,20,30,40,50,60,70,80,90,100]}
for size,vals in TABLES.items():
 for a,total in enumerate(vals):egal(a*size,total,0,'table indépendante')
 for before,after in zip(vals,vals[1:]):egal(after-before,size,0,'pas de la table')
for a,b,total in CASES.values():
 egal(a*b,total,0,'produit initial indépendant')
 egal(b*a,total,0,'ordre des facteurs')
 egal((a+1)*b,total+b,0,'un groupe supplémentaire')
 egal((a-1)*b,total-b,0,'un groupe retiré')
for n,doub,quad in [(7,14,28),(9,18,36)]:
 egal(2*n,doub,0,'premier double');egal(2*doub,quad,0,'second double')
for n,double,trip in [(6,12,18),(8,16,24),(7,14,21)]:
 egal(n+n,double,0,'deux groupes');egal(double+n,trip,0,'troisième groupe')
egal(10*9,90,0,'dix groupes de neuf');egal(45+45,90,0,'moitié du total');egal(5*9,45,0,'cinq groupes de neuf')

relations=trous=0
UNKNOWN={'4*X=24':6,'X*5=35':7,'18=3*X':6,'X*4=20':5,'X*8=16':2,'X*9=45':5,'X*3=15':5,'X*9=36':4,'X*6=24':4,'X*5=40':8,'X*10=30':3,'X*3=18':6,'3*X=18':6}
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=formule.replace(r'\times','*').replace(r'\,','')
 if '=' not in f:continue
 f=re.sub(r'\s','',f);parts=f.split('=')
 if r'\ldots' in f:
  clean=f.replace(r'\ldots','X');ok(clean in UNKNOWN,'produit à trou attendu')
  answer=UNKNOWN[clean]
  parts=[p.replace(r'\ldots',str(answer)) for p in parts];trous+=1
 for left,right in zip(parts,parts[1:]):
  ok(re.fullmatch(r'[\d+*()-]+',left) is not None and re.fullmatch(r'[\d+*()-]+',right) is not None,'égalité numérique analysée')
  egal(int(S.sympify(left)),int(S.sympify(right)),0,'égalité imprimée '+f);relations+=1
ok(trous==13,'treize produits à trou contrôlés')
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités imprimées recalculées')

blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok(len(blocks)==10,'dix exercices')
for block in blocks:
 ident=re.search(r'^Id: (\S+)',block,re.M)[1]
 en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 answers=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S)
 sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 ok(len(answers)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(answers==sol,ident+' résultats et solutions identiques')
 if ident in CASES:
  a,b,total=CASES[ident]
  if ident=='5042':ok([int(s) for s in re.findall(r'\d+',answers[0])]==TABLE3,'onze réponses de la table de trois')
  elif ident=='5041':ok([int(s) for s in re.findall(r'\d+',answers[0])]==[6,7,6],'trois facteurs manquants')
  elif ident=='5045':ok(answers[0]=='Chaque paquet contient 10 cartes.','contenu des trois paquets')
  else:ok(str(total) in answers[0],ident+' total initial imprimé')
  if ident=='5039':ok(all(str(n) in answers[0] for n in [16,18,28]),'trois produits reliés exacts')
  if ident=='5040':ok(all(str(n) in answers[0] for n in [45,60,30]),'cinq et dix groupes exacts')
  ok(f'${b}\\times {a}={total}$' in answers[1],ident+' produit échangé')
  ok(f'${a+1}\\times {b}={total+b}$' in answers[2],ident+' groupe ajouté')
  ok(answers[3]==f'Le facteur manquant est {a}.',ident+' facteur manquant')
  ok(answers[4]==f'${a-1}\\times {b}={total-b}$.',ident+' groupe retiré')
 elif ident=='5046':
  for ans,(a,b,total) in zip(answers,[(4,7,28),(3,8,24),(5,9,45),(4,9,36),(3,7,21)]):
   egal(a*b,total,0,'carte mémoire')
   ok(str(total) in ans,'résultat de carte correct')
 else:
  ok(ident=='nouveau-1','seul ajout')
  ok(answers==['Il y a 18 verres : $6\\times3=18$.','On ajoute un groupe de 3 : $15+3=18$.','Le facteur manquant est 6.','Il reste 15 verres : $5\\times3=15$.','Il y a 6 verres par rangée : $3\\times6=18$.'],'cinq réponses indépendantes des plateaux')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes par question')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 ok('[IMAGE_1]' in en and '[IMAGE_2]' not in en,ident+' schéma énoncé sans correction')
 ok('[IMAGE_2]' in et,ident+' schéma corrigé')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(CASES)|{'5046'},'identifiants existants conservés')

GROUPS={'c_cinq':(5,9),'ex1':(5,4),'ex2':(2,8),'ex3':(5,9),'ex6':(4,6),'ex7':(8,5),'ex10':(6,3)}
ok(len(F.FIGURES)==25,'vingt-cinq figures')
for name,data in F.SPECS.items():
 code=F.FIGURES[name];kind=data['kind'];key=name.rsplit('_',1)[0] if name.startswith('ex') else name
 if kind=='groups':
  a,b=GROUPS[key]
  ok((data['a'],data['b'])==(a,b),name+' données du texte')
  ok(len(data['coords'])==len(set(data['coords']))==a*b,name+' points distincts')
  ok(code.count('circle (.085)')==a*b,name+' comptage réel des points dessinés')
  if data['rectangle']:ok(len({x for x,y in data['coords']})==b and len({y for x,y in data['coords']})==a,name+' lignes et colonnes')
  else:
   ok(code.count('rectangle')==a,name+' nombre de groupes')
   for j in range(a):
    x=j%3*2.;y=-(j//3)*2.
    ok(sum(abs(px-x)<.65 and abs(py-y)<.65 for px,py in data['coords'])==b,name+' chaque groupe complet')
 elif kind=='table':
  ok(data['n']==3 and data['values']==TABLE3,name+' onze produits indépendants')
  if not data['cor']:ok(code.count('?')==11 and ' = 0' not in code,name+' réponses cachées')
 elif kind=='doubles':
  ok(data['n']==9 and data['values']==[9,18,36],name+' doubles du texte')
  if not data['cor']:ok(code.count('?')==2 and '18' not in code and '36' not in code,name+' deux doubles cachés')
 elif kind=='memo':
  ok(data['inputs']==[(4,7),(3,8),(5,9),(4,9),(3,7)],name+' cinq produits demandés')
  if not data['cor']:ok(code.count('?')==5,name+' verso non dévoilé')
 elif kind=='sharing':
  ok((data['total'],data['count'],data['size'])==(30,3,10),name+' répartition exacte')
  if not data['cor']:ok('10' not in code and code.count('rectangle')==3,name+' trois paquets sans réponse')
  else:ok(code.count('circle (.085)')==30,name+' trente cartes représentées')
 if name.endswith('_en'):ok(F.G not in code,name+' aucune réponse colorée')
 else:ok(data['cor'] and F.G in code,name+' correction complétée')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet et quatre figures')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche conforme')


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
