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


# ================================================================ contrôles propres à la notion 382
# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f382',ICI/'figures/figures.py')
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
CASES={'5066':('double',12,24),'5065':('half',560,280),'5067':('half',26,13),'5068':('double',150,300),'5069':('half',300,150),'5070':('groups',25,50),'5071':('double',135,270),'5072':('half',486,243),'5073':('half',738,369),'nouveau-1':('half',470,235)}
for n,z in [(12,24),(15,30),(25,50),(45,90),(150,300),(250,500),(300,600),(500,1000),(135,270),(22,44),(160,320),(145,290),(13,26),(35,70),(280,560),(281,562),(279,558),(14,28),(12,24),(151,302),(149,298),(243,486),(244,488),(242,484),(369,738),(370,740),(368,736),(235,470),(236,472),(234,468)]:egal(2*n,z,0,'double et moitié indépendants')
for parts,total,half in [([400,70],470,235),([500,60],560,280),([20,6],26,13),([200,100],300,150),([400,80,6],486,243),([600,120,18],738,369)]:
 egal(sum(parts),total,0,'décomposition du total')
 ok(all(p%2==0 for p in parts),'parties paires')
 egal(sum(p//2 for p in parts),half,0,'réunion des moitiés')
 egal(half*2,total,0,'contrôle par double')
for k,z in [(1,25),(2,50),(3,75),(4,100)]:egal(k*25,z,0,'groupes de vingt-cinq')
relations=trous=0
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=re.sub(r'\s','',formule.replace(r'\times','*').replace(r'\,',''))
 if '=' not in f:continue
 if r'\ldots' in f:
  ok(f==r'\ldots*25=50','seul produit à trou prévu')
  f=f.replace(r'\ldots','2');trous+=1
 parts=f.split('=')
 for left,right in zip(parts,parts[1:]):
  ok(re.fullmatch(r'[\d+*()-]+',left) is not None and re.fullmatch(r'[\d+*()-]+',right) is not None,'égalité numérique reconnue')
  egal(int(S.sympify(left)),int(S.sympify(right)),0,'égalité imprimée '+f);relations+=1
ok(trous==1,'un produit à trou vérifié')
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités recalculées')
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok(len(blocks)==10,'dix exercices')
for block in blocks:
 ident=re.search(r'^Id: (\S+)',block,re.M)[1];kind,n,z=CASES[ident]
 en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 answers=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S)
 sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 ok(len(answers)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(answers==sol,ident+' résultat identique à solution')
 ok(str(z) in answers[0],ident+' réponse initiale exacte')
 compact=[s.replace(' ','') for s in answers]
 if kind=='double':
  ok(answers[1]==f'La moitié de {z} est {n}.',ident+' retour au départ')
  ok(compact[2]==f'$2\\times{n+10}={z+20}$.',ident+' nouveau double')
  ok(answers[3]==f'La moitié de {z+20} est {n+10}.',ident+' nouvelle moitié')
  ok(answers[4]==f'Le double de {n} est {z}.',ident+' correction proposition')
 elif kind=='half':
  ok(compact[1]==f'$2\\times{z}={n}$.',ident+' double contrôle')
  ok(answers[2]==f'La moitié de {n+2} est {z+1}.',ident+' total plus deux')
  ok(answers[3]==f'La moitié de {n-2} est {z-1}.',ident+' total moins deux')
  ok(answers[4]==f'La moitié correcte de {n} est {z}.',ident+' correction proposition')
 else:
  ok(re.findall(r'=(\d+)',answers[0])==['50','75','100'],'trois produits vingt-cinq')
  ok(compact[1]==r'$25\times2=50$.','échange des facteurs')
  ok(compact[2]==r'$3\times25=75$.','groupe supplémentaire')
  ok(answers[3]=='Le facteur manquant est 2.','facteur manquant')
  ok(compact[4]==r'$1\times25=25$.','groupe retiré')
 if ident=='5066':ok(re.findall(r'=(\d+)',answers[0])==['24','30','50','90'],'quatre petits doubles')
 if ident=='5068':ok(re.findall(r'=(\d+)',answers[0])==['300','500','600','1000'],'quatre grands doubles')
 if ident=='5067':ok(re.findall(r'est (\d+)',answers[0])==['13','25','35','45'],'quatre petites moitiés')
 if ident=='5069':ok(re.findall(r'est (\d+)',answers[0])==['150','250','300','500'],'quatre grandes moitiés')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 ok('[IMAGE_1]' in en and '[IMAGE_2]' not in en,ident+' image énoncé')
 ok('[IMAGE_2]' in et,ident+' image corrigé')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(CASES)-{'nouveau-1'},'identifiants existants conservés')
EXPECTED={'c_double':('double',25,[20,5]),'c_moitie':('half',26,[20,6]),'c_decomposer':('half',470,[400,70]),'f_decomposer':('half',470,[400,70])}
PARTS=[[10,2],[500,60],[20,6],[100,50],[200,100],[],[100,30,5],[400,80,6],[600,120,18],[400,70]]
for k,((kind,n,z),parts) in enumerate(zip(CASES.values(),PARTS),1):EXPECTED[f'ex{k}']=(kind,n,parts)
ok(len(F.FIGURES)==25,'vingt-cinq figures')
for name,data in F.SPECS.items():
 code=F.FIGURES[name];key=name.rsplit('_',1)[0] if name.startswith('ex') else name
 if data['kind']=='groups':
  ok(key in ['c_vingtcinq','ex6'],name+' figure des vingt-cinq')
  ok((data['size'],data['groups'],data['totals'])==(25,4,[25,50,75,100]),name+' données exactes')
  ok(code.count('rectangle')==4,name+' quatre groupes dessinés')
  if not data['cor']:ok('{50}' not in code and '{75}' not in code and '{100}' not in code,name+' totaux masqués')
 else:
  kind,n,parts=EXPECTED[key]
  ok((data['kind'],data['n'],data['parts'])==(kind,n,parts),name+' données du texte')
  total=2*n if kind=='double' else n;h=total//2
  egal(data['total'],total,0,name+' total');egal(data['h'],h,0,name+' une part')
  egal(sum(parts),n,0,name+' décomposition')
  if kind=='half':ok(all(p%2==0 for p in parts),name+' parties paires')
  whole=data['whole'];halves=data['halves'];areas=[(x2-x1)*(y2-y1) for x1,y1,x2,y2 in halves]
  egal(areas[0],areas[1],6,name+' parts de même aire')
  egal(sum(areas),(whole[2]-whole[0])*(whole[3]-whole[1]),6,name+' parts redonnent le tout')
  ok(halves[0][2]==halves[1][0],name+' parts jointives sans recouvrement')
  ok(code.count('rectangle')==3,name+' tout et deux parts dessinés')
  if data['cor']:ok(f'{h} + {h} = {total}' in code,name+' contrôle imprimé exact')
  elif kind=='half':ok(code.count('?')==2 and '{'+str(h)+'};' not in code,name+' moitiés masquées')
  else:ok(code.count('?')==1 and 'Total : ?' in code,name+' double masqué')
 if name.endswith('_en'):ok(F.G not in code,name+' aucune réponse en vert')
 else:ok(data['cor'] and F.G in code,name+' correction complétée')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet et quatre figures')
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
