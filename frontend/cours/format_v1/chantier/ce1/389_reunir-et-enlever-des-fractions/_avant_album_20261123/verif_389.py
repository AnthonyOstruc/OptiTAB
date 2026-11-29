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


# ================================================================ contrôles propres à la notion 389
# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f389',ICI/'figures/figures.py')
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
IDS=[str(x) for x in range(5128,5137)]+['nouveau-1']
EXPECTED=[([(1,3,6,'+')],'operation'),([(2,3,8,'+'),(4,2,10,'+')],'operation'),([(5,2,6,'-'),(3,1,5,'-')],'operation'),([(2,3,5,'+'),(3,5,8,'+')],'complement'),([(3,1,4,'+')],'operation'),([(4,3,10,'+')],'colors'),([(10,3,10,'-')],'red'),([(1,2,4,'+')],'operation'),([(1,3,6,'+'),(2,2,6,'+')],'target'),([(7,2,8,'-')],'operation')]
def fraction(a,b):return rf'\frac{{{a}}}{{{b}}}'
def algebra(formule):
 if r'\ldots' in formule:
  match=re.fullmatch(r'\\frac\{(\d+)\}\{(\d+)\}\+\\ldots=1',formule)
  ok(match is not None,'complément inconnu reconnu')
  aa,dd=map(int,match.groups());ok(0<=aa<=dd,'fraction initiale du complément')
  formule=formule.replace(r'\ldots',fraction(dd-aa,dd))
 return re.sub(r'\s','',re.sub(r'\\frac\{(\d+)\}\{(\d+)\}',r'(\1/\2)',formule).replace(r'\times','*'))
relations=0
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=algebra(formule);ok(re.fullmatch(r'[\d+*()/=.-]+',f) is not None,'formule numérique reconnue '+f)
 for left,right in zip(f.split('='),f.split('=')[1:]):
  ok(S.simplify(S.sympify(left)-S.sympify(right))==0,'égalité imprimée '+f);relations+=1
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités recalculées')
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'ordre et identifiants conservés')
for k,block in enumerate(blocks):
 ident=IDS[k];cases,kind=EXPECTED[k]
 en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 answers=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S);sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 ok(len(answers)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(answers==sol,ident+' solutions identiques aux résultats')
 if kind=='complement':
  expected=['5 cinquièmes.',r'$\frac{3}{5}$.',r'$\frac{5}{8}$.',r'$\frac{2}{5}+\frac{3}{5}=1$.',r'$\frac{3}{8}+\frac{5}{8}=1$.']
 elif kind=='target':
  expected=[r'$\frac{1}{6}+\frac{3}{6}=\frac{4}{6}$.',r'$\frac{2}{6}+\frac{2}{6}=\frac{4}{6}$.','Les parts restent des sixièmes.',r'$\frac{2}{6}$.',r'$\frac{4}{6}+\frac{2}{6}=1$.']
 else:
  a,b,den,op=cases[0];num=a+b if op=='+' else a-b;missing=den-num
  res=[fraction(aa+bb if oo=='+' else aa-bb,dd) for aa,bb,dd,oo in cases]
  q3=(' ; '.join('$'+z+'$' for z in res)+'.') if ident=='5129' else ' ; '.join('$'+fraction(aa,dd)+oo+fraction(bb,dd)+'='+z+'$' for (aa,bb,dd,oo),z in zip(cases,res))+'.'
  expected=[f'Le dénominateur est {den} : le tout est partagé en {den} parts égales.',f'{num} parts.',q3,'$'+fraction(missing,den)+'$ : '+(f'{missing} parts.' if missing>1 else '1 part.' if missing==1 else 'aucune part.'),'$'+fraction(num,den)+'+'+fraction(missing,den)+'=1$.']
 ok(answers==expected,ident+' cinq réponses indépendantes recalculées')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 ok('[IMAGE_2]' in re.split(r'^## Question \d+ : ',et,flags=re.M)[3],ident+' schéma au calcul')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'neuf anciens exercices conservés')
course={'c_addition':EXPECTED[0],'c_retrait':([(5,2,6,'-')],'operation'),'c_complement':([(2,3,5,'+')],'complement'),'c_quarts':EXPECTED[7],'f_addition':EXPECTED[0]}
ok(len(F.FIGURES)==25,'vingt-cinq figures')
for name,data in F.SPECS.items():
 expected=EXPECTED[int(re.match(r'ex(\d+)',name)[1])-1] if name.startswith('ex') else course[name]
 ok((data['cases'],data['kind'])==expected,name+' données du texte')
 for first,second in zip(data['geometry'],data['geometry'][1:]):
  egal(first['y']-second['y'],5 if data['cor'] else 3.5,1,name+' espacement des deux calculs')
  if data['cor']:ok(first['y']-1.8-(second['y']+1.4)>=1,name+' légendes des calculs séparées')
 for case,g in zip(data['cases'],data['geometry']):
  a,b,den,op=case;num=a+b if op=='+' else a-b
  ok(0<=num<=den,name+' résultat dans le tout')
  if data['kind']=='complement':
   egal(a+b,den,0,name+' complément indépendant')
   result=b;missing=a
  else:result=num;missing=den-num
  egal(g['result'],result,0,name+' résultat figuré')
  egal(g['missing'],missing,0,name+' complément figuré')
  if data['kind']=='target':
   egal(g['initial'],a if data['cor'] else num,0,name+' premier groupe ou objectif masqué')
   egal(g['second'],b if data['cor'] else 0,0,name+' deuxième groupe masqué puis complété')
   egal(g['initial']+g['second'],num,0,name+' objectif reconstitué')
  elif data['kind']=='complement':egal(g['second'],b if data['cor'] else 0,0,name+' complément masqué dans énoncé')
  elif data['kind']=='red':
   egal(g['initial'],b,0,name+' trois dixièmes bleus')
   egal(g['second'],num if data['cor'] else 0,0,name+' sept dixièmes rouges masqués puis complétés')
  elif data['cor']:
   egal(g['initial'],num,0,name+' choix final colorié')
   egal(g['second'],0,0,name+' choix retiré absent du résultat')
  else:
   egal(g['initial'],a,0,name+' choix de départ')
   egal(g['second'],b,0,name+' quantité ajoutée ou retirée')
  for left,right in zip(g['boundaries'],g['boundaries'][1:]):egal(right-left-g['W']/den,0,8,name+' parts égales et proportionnelles')
  egal(g['boundaries'][-1],g['W'],8,name+' tout conservé')
 if data['cor']:ok('Résultat :' in F.FIGURES[name] or 'Complément :' in F.FIGURES[name],name+' légende du corrigé')
 else:ok('Résultat :' not in F.FIGURES[name] and 'Complément :' not in F.FIGURES[name],name+' réponse écrite masquée')
ok('otGreenDark!20' in F.FIGURES['ex6_en'] and 'otNavy!18' in F.FIGURES['ex6_en'],'quatre bleues et trois vertes du texte')
ok('red!20' in F.FIGURES['ex7_cor'] and 'otNavy!18' in F.FIGURES['ex7_cor'],'bleu et rouge respectés')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet quatre figures')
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
