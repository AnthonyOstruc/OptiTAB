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


# ================================================================ contrôles propres à la notion 378
# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f378',ICI/'figures/figures.py')
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
CASES={'5029':(4,6,24),'5030':(4,7,28),'5031':(5,3,15),'5034':(1,8,8),'5035':(6,4,24),'5037':(3,8,24)}
EXPECTED_SPECIAL={
'5032':['Pairs : 124 et 678. Impairs : 305 et 911.','62 paires et aucun objet isolé.','152 paires et 1 objet isolé.','679 est impair.','912 est pair ; on peut former 456 paires.'],
'5033':['768 ; 770 ; 772 ; 774 ; 776 ; 778.','780.','766.','773 est impair.','La liste contient 6 nombres.'],
'5036':['8 paires complètes et 1 cube isolé ; 17 est impair.','9 paires et aucun cube isolé.','8 paires et aucun cube isolé.','9 paires et 1 cube isolé.','Il faut ajouter 1 cube ; on obtient 18, qui est pair.'],
'nouveau-1':['Il y a 16 bracelets : $8\\times2=16$.','On forme 8 paires complètes, sans bracelet isolé.','On obtient 8 paires complètes et 1 bracelet isolé ; 17 est impair.','Le facteur manquant est 8.','Il faut ajouter 1 bracelet : on obtient 18 bracelets, soit 9 paires.']}
relations=trous=0
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=formule.replace(r'\times','*').replace(r'\,','')
 if '=' not in f:continue
 parts=f.split('=')
 if r'\ldots' in f:
  m=re.fullmatch(r'\s*\\ldots\s*\*\s*(\d+)\s*=\s*(\d+)\s*',f)
  ok(m is not None,'trou multiplicatif reconnu')
  size,total=map(int,m.groups())
  ok(size>0 and total%size==0,'nombre entier de groupes')
  count=total//size
  ok((count,size,total) in list(CASES.values())+[(8,2,16)],'données du trou conformes')
  parts=[p.replace(r'\ldots',str(count)) for p in parts];trous+=1
 for left,right in zip(parts,parts[1:]):
  ok(re.fullmatch(r'[\d\s+*()-]+',left) is not None and re.fullmatch(r'[\d\s+*()-]+',right) is not None,'égalité numérique analysée')
  egal(int(S.sympify(left)),int(S.sympify(right)),0,'égalité imprimée '+f);relations+=1
ok(trous==7,'sept produits à trou vérifiés')
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités imprimées recalculées')

for ident,(a,b,total) in CASES.items():
 egal(a*b,total,0,ident+' total indépendant')
 egal(sum([b]*a),total,0,ident+' addition répétée')
 egal(b*a,total,0,ident+' échange des facteurs')
 egal((a+1)*b,total+b,0,ident+' groupe ajouté')
 egal((a-1)*b,total-b,0,ident+' groupe retiré')
for n,pa,isol in [(0,0,0),(17,8,1),(18,9,0),(16,8,0),(19,9,1),(124,62,0),(305,152,1),(912,456,0),(773,386,1)]:
 ok(divmod(n,2)==(pa,isol),'paires indépendantes '+str(n))
 egal(2*pa+isol,n,0,'reconstitution '+str(n))
for n,pair in [(0,True),(124,True),(305,False),(678,True),(911,False),(679,False),(912,True),(773,False),(205,False)]:
 ok((n%2==0)==pair and ((n%10) in [0,2,4,6,8])==pair,'parité '+str(n))
suite=[768,770,772,774,776,778]
ok(suite==list(range(768,779,2)) and len(suite)==6,'suite complète avec bornes incluses')
egal(778+2,780,0,'pair suivant');egal(768-2,766,0,'pair précédent')
for n in [17,18,124,678,911,768,778]:
 ok((n%2)==((n+2)%2),'ajouter deux conserve la parité')
 ok((n%2)!=((n+1)%2),'ajouter un change la parité')

blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok(len(blocks)==10,'dix exercices')
for block in blocks:
 ident=re.search(r'^Id: (\S+)',block,re.M)[1]
 en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 answers=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S)
 sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 ok(len(answers)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(answers==sol,ident+' résultats identiques aux solutions')
 if ident in CASES:
  a,b,total=CASES[ident]
  ok(f'{a}\\times' in answers[0],ident+' produit initial présent')
  ok(f'${b}\\times {a}={total}$' in answers[1],ident+' ordre échangé exact')
  ok(f'${a+1}\\times {b}={total+b}$' in answers[2],ident+' groupe ajouté exact')
  ok(answers[3]==f'Le facteur manquant est {a}.',ident+' facteur manquant exact')
  ok(answers[4]==f'${a-1}\\times {b}={total-b}$.',ident+' groupe retiré exact')
 else:ok(answers==EXPECTED_SPECIAL[ident],ident+' cinq réponses indépendantes exactes')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes par question')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 ok('[IMAGE_1]' in en and '[IMAGE_2]' not in en,ident+' schéma énoncé seul')
 ok('[IMAGE_2]' in et,ident+' schéma corrigé')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(CASES)|{'5032','5033','5036'},'tous les identifiants existants conservés')

GROUPS={'c_groupes':(3,4),'c_rectangle':(4,6),'f_groupes':(3,4),'ex1':(4,6),'ex2':(4,7),'ex3':(5,3),'ex6':(1,8),'ex7':(6,4),'ex9':(3,8),'ex10':(8,2)}
ok(len(F.FIGURES)==26,'vingt-six figures')
for name,data in F.SPECS.items():
 code=F.FIGURES[name];kind=data['kind'];key=name.rsplit('_',1)[0] if name.startswith('ex') else name
 if kind=='groups':
  a,b=GROUPS[key]
  ok((data['a'],data['b'])==(a,b),name+' données du texte')
  ok(len(data['coords'])==a*b and len(set(data['coords']))==a*b,name+' chaque point une seule fois')
  ok(code.count('circle (.085)')==a*b,name+' points réellement dessinés')
  if data['rectangle']:
   ok(len({x for x,y in data['coords']})==b and len({y for x,y in data['coords']})==a,name+' lignes et colonnes exactes')
  else:
   ok(code.count('rectangle')==a,name+' un contour par groupe')
   for j in range(a):
    cx=j%3*2.;cy=-(j//3)*2.
    ok(sum(abs(x-cx)<.65 and abs(y-cy)<.65 for x,y in data['coords'])==b,name+' effectif exact de chaque groupe')
 elif kind=='pairs':
  ok(data['n']==17 and len(data['coords'])==17,name+' dix-sept points')
  ok(code.count('circle (.085)')==17,name+' points réellement dessinés')
  if data['cor']:
   ok(len(data['boxes'])==8,name+' huit paires entourées')
   for x,y in data['boxes']:ok(sum(x-.25<px<x+.85 and y-.3<py<y+.3 for px,py in data['coords'])==2,name+' deux points par paire')
  else:ok('rectangle' not in code,name+' aucune paire dévoilée')
 elif kind=='cards':
  ok(data['nums']==[124,305,678,911],name+' nombres exacts')
  if not data['cor']:ok('impair' not in code,name+' classement masqué')
 elif kind=='sequence':
  ok(data['nums']==suite,name+' suite du texte')
  if not data['cor']:ok(all(str(n) not in code for n in suite[1:-1]),name+' termes intermédiaires masqués')
 elif kind=='empty':ok(data['a']==5 and code.count('rectangle')==5 and 'circle' not in code,name+' cinq boîtes vraiment vides')
 if name.endswith('_en'):ok(F.G not in code,name+' aucune réponse colorée')
 else:ok(data['cor'] and F.G in code,name+' correction complétée')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==5,'cours et cinq figures')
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
