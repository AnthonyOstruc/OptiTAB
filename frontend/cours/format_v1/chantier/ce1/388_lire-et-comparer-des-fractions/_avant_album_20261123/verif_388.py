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


# ================================================================ contrôles propres à la notion 388
# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f388',ICI/'figures/figures.py')
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
IDS=[str(x) for x in range(5119,5128)]+['nouveau-1']
EXPECTED=[([(3,8,6.4)],'read'),([(3,4,6.4)],'construct'),([(2,6,6.4),(5,6,6.4),(4,8,6.4),(3,8,6.4)],'compare'),([(1,3,6.4),(1,6,6.4)],'compare'),([(1,5,6.4),(1,10,6.4),(1,8,6.4),(1,4,6.4)],'compare'),([(5,5,6.4),(4,5,6.4)],'whole'),([(7,10,6.4),(4,10,6.4)],'compare'),([(1,2,4.0),(1,2,6.4)],'different'),([(2,4,6.4),(1,2,6.4)],'compare'),([(2,5,6.4),(4,5,6.4),(1,4,6.4),(1,8,6.4)],'compare')]
ANSWER={
 '5119':[r'$\frac{3}{8}$.','Numérateur : 3, nombre de parts choisies.','Dénominateur : 8, nombre de parts égales du tout.',r'Oui : $\frac{3}{8}<1$.','5 parts.'],
 '5120':[r'$\frac{3}{4}$.','Numérateur : 3, nombre de parts choisies.','Dénominateur : 4, nombre de parts égales du tout.',r'Oui : $\frac{3}{4}<1$.','1 part.'],
 '5124':[r'$\frac{5}{5}=1$.','5 parts égales.','5 parts choisies.',r'$\frac{4}{5}<1$ : il manque une part.',r'$\frac{8}{8}=1$.'],
 '5126':['Non : les touts sont de tailles différentes.',r'$\frac{1}{2}$ de sa propre bande.','Non : il faut aussi connaître les touts.','Prendre deux bandes identiques.',r'Oui : $\frac{1}{2}=\frac{1}{2}$.'],
 '5127':[r'Oui : $\frac{2}{4}=\frac{1}{2}$.','4 quarts.','2 moitiés.',r'$\frac{1}{4}<\frac{1}{2}$.','Les bandes entières doivent être identiques.'],
 'nouveau-1':['Numérateur : 2 parts choisies ; dénominateur : 5 parts égales du tout.',r'$\frac{2}{5}<\frac{4}{5}$.',r'$\frac{1}{4}>\frac{1}{8}$.',r'$\frac{5}{5}=1$.','Pour garder le même tout de référence et comparer les quantités représentées.']}
def algebra(formule):
 f=re.sub(r'\\frac\{(\d+)\}\{(\d+)\}',r'(\1/\2)',formule)
 return re.sub(r'\s','',f.replace(r'\times','*'))
relations=0
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=algebra(formule)
 ok(re.fullmatch(r'[\d+*()/=<>.-]+',f) is not None,'formule reconnue '+f)
 parts=re.split(r'([=<>])',f)
 for j in range(1,len(parts),2):
  left=S.sympify(parts[j-1]);right=S.sympify(parts[j+1]);op=parts[j]
  ok(bool(left==right if op=='=' else left<right if op=='<' else left>right),'relation imprimée '+f);relations+=1
ok(relations==sum(re.sub(r'^===.*$','',TOUT,flags=re.M).count(x) for x in ['=','<','>'])-2*TOUT.count('<!-- optitab:1 -->'),'toutes relations imprimées recalculées')
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'ordre et identifiants conservés')
for k,block in enumerate(blocks):
 ident=IDS[k];en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 answers=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S);sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 ok(len(answers)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(answers==sol,ident+' solutions identiques aux résultats')
 if ident in ANSWER:ok(answers==ANSWER[ident],ident+' cinq réponses indépendantes')
 else:
  same=ident in ['5121','5125'];rows=EXPECTED[k][0]
  a,b,_=rows[0];c,d,_=rows[1];small=(a,b) if a*d<c*b else (c,d)
  ok(answers[1]=='Le même tout, ou deux touts identiques.',ident+' même référence')
  ok(answers[2]==('Oui : même dénominateur.' if same else 'Non : les dénominateurs sont différents.'),ident+' taille des parts')
  ok(answers[3]==rf'$\frac{{{small[0]}}}{{{small[1]}}}$.',ident+' plus petite fraction recalculée')
  ok('Pour un même tout et deux fractions de numérateur 1' in answers[4],ident+' règle limitée à une part')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 imageq=2 if k==7 else 3 if k==9 else 1
 ok('[IMAGE_2]' in re.split(r'^## Question \d+ : ',et,flags=re.M)[imageq],ident+' image utile à la bonne question')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'neuf anciens exercices conservés')
course={'c_trois':EXPECTED[0],'c_sixieme':([(2,6,6.4),(5,6,6.4)],'compare'),'c_unitaire':EXPECTED[3],'c_egalite':EXPECTED[8],'f_sixieme':([(2,6,6.4),(5,6,6.4)],'compare')}
ok(len(F.FIGURES)==25,'vingt-cinq figures')
for name,data in F.SPECS.items():
 expected=EXPECTED[int(re.match(r'ex(\d+)',name)[1])-1] if name.startswith('ex') else course[name]
 ok((data['rows'],data['kind'])==expected,name+' données du texte')
 for row,g in zip(data['rows'],data['geometry']):
  num,den,width=row
  ok(0<num<=den and den in [2,3,4,5,6,8,10],name+' fraction du programme inférieure ou égale au tout')
  chosen=0 if data['kind']=='construct' and not data['cor'] else num
  egal(g['chosen'],chosen,0,name+' nombre de parts effectivement coloriées')
  egal(g['coloredwidth']-width*chosen/den,0,8,name+' couleur proportionnelle')
  egal(g['boundaries'][0],0,0,name+' premier bord')
  egal(g['boundaries'][-1],width,8,name+' dernier bord')
  for left,right in zip(g['boundaries'],g['boundaries'][1:]):egal(right-left-width/den,0,8,name+' parts de largeur égale')
 for a,b,op,c,d in data['relations']:
  ok((a*d<c*b if op=='<' else a*d>c*b if op=='>' else a*d==c*b),name+' signe de comparaison indépendant')
 if data['kind']=='different':
  ok(data['rows'][0][2]<data['rows'][1][2],name+' tailles des touts différentes')
 else:ok(len({w for a,b,w in data['rows']})==1,name+' mêmes dimensions des touts')
 if data['cor']:
  ok(F.G in F.FIGURES[name],name+' correction en vert')
  ok(r'\dfrac' in F.FIGURES[name],name+' fractions agrandies et lisibles')
 else:
  ok(not data['relations'] and F.G not in F.FIGURES[name],name+' aucune comparaison réponse')
  if data['kind'] in ['construct','read']:ok(re.search(r'\\d?frac',F.FIGURES[name]) is None,name+' écriture fraction réponse absente')
egal(8-3,5,0,'cinq parts manquantes')
egal(4-3,1,0,'une part manquante')
egal(5-4,1,0,'un cinquième manque au tout')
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
