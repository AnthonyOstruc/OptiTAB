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


# ================================================================ contrôles propres à la notion 391
# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f391',ICI/'figures/figures.py')
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
IDS=['5146','5147','5148','5149','5150','5151','5152','5153','5154','nouveau-1']
ANSWER=[['Les masses des deux plateaux sont égales.','500 g, 200 g et 20 g.','700 g.','720 g.','280 g.'],['1 000 g.','Non.','Oui.','10 sachets.','Les dix contenus doivent équilibrer 1 kg, avec les récipients compensés.'],['1 kg.','1 000 g.','80 g.','80 g, puis 500 g, puis 750 g, puis 1 kg.','250 g.'],['20 g.','20 kg représentent une masse beaucoup trop grande.','Une balance.','Le gramme (g).','En retirant la masse du récipient ou en faisant la tare.'],['Elle augmente.','600 g.','650 g.','Oui.','400 g.'],['1 000 g.','200 g.','Oui.','Non.','On doit obtenir l’équilibre.'],['850 g.','750 g.','680 g.','675 g.','On retrouve bien 850 g.'],['Non.','Les soupeser.','Une balance.','L’objet le plus lourd.','Les deux objets ont la même masse.'],['Le nom de l’objet, le nombre et l’unité.','1 000 g.','A, puis B, puis C.','170 g.','En vérifiant le zéro et en pesant à nouveau.'],['400 g.','600 g.','400 g.',r'$600+400=1\,000$ g de graines.','Faire la tare avec le bol vide, puis ajouter les graines.']]
for numbers,total in [([200,100,50],350),([500,200,20],720),([720,280],1000),([750,250],1000),([400,250],650),([800,200],1000),([800,20],820),([175,675],850),([80,170],250),([50,400],450),([400,200,400],1000)]:egal(sum(numbers),total,0,'somme indépendante des masses')
for whole,part,rest in [(1000,720,280),(1000,750,250),(650,250,400),(1000,800,200),(850,100,750),(750,70,680),(680,5,675),(850,175,675),(250,80,170),(450,50,400),(1000,600,400)]:egal(whole-part,rest,0,'retrait ou complément indépendant')
egal(10*100,1000,0,'dix contenus de cent grammes')
ok(sorted([750,1000,80,500])==[80,500,750,1000],'ordre des quatre masses')
ok(100<1000 and 650<1000 and 820<1000,'comparaisons indépendantes')

def algebra(formule):
 f=formule.replace(r'\,','')
 f=re.sub(r'(\d+)\\\s*\\text\{(kg|g)\}',lambda m:'('+m[1]+'*'+str({'g':1,'kg':1000}[m[2]])+')',f)
 return re.sub(r'\s','',f.replace(r'\times','*'))
relations=0
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=algebra(formule);ok(re.fullmatch(r'[\d+*()/=.-]+',f) is not None,'formule reconnue '+f)
 for left,right in zip(f.split('='),f.split('=')[1:]):
  ok(S.simplify(S.sympify(left)-S.sympify(right))==0,'égalité imprimée avec unités '+f);relations+=1
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités imprimées recalculées')
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'ordre et identifiants conservés')
for k,block in enumerate(blocks):
 ident=IDS[k];en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 answers=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S);sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 ok(len(answers)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(answers==ANSWER[k],ident+' réponses contrôlées indépendamment')
 ok(answers==sol,ident+' résultats identiques aux solutions')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 imageq=[4,4,4,5,3,2,4,5,3,1][k]
 ok('[IMAGE_2]' in re.split(r'^## Question \d+ : ',et,flags=re.M)[imageq],ident+' image à la bonne question')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'neuf identifiants existants conservés')
ok('sans les emballages' in blocks[1] and 'récipients compensés' in blocks[1],'masse nette et vérification des dix contenus')
ok(len(F.FIGURES)==25,'vingt-cinq figures')
for name,data in F.SPECS.items():
 code=F.FIGURES[name];kind=data['kind']
 if kind=='balance':
  expected=[500,200,20] if name.startswith('ex1_') else [200,100,50]
  ok(data['weights']==expected,name+' masses marquées du texte')
  egal(sum(data['weights']),data['total'],0,name+' total sur balance')
  ok(data['arms']==[2.4,2.4] and data['levels'][0]==data['levels'][1],name+' bras égaux et équilibre horizontal')
  if not data['cor']:ok('Boîte : ? g' in code and f"{data['total']} g" not in code,name+' masse cherchée masquée')
 elif kind=='kg':
  egal(data['kg']*1000,data['grams'],0,name+' relation kg g')
 elif kind=='groups':
  ok((data['count'],data['unit'],data['total'])==(10,100,1000),name+' données des sachets')
  egal(data['count']*data['unit'],data['total'],0,name+' reconstitution kilogramme')
  ok(code.count('{100 g}')==10,name+' dix contenus dessinés')
  if not data['cor']:ok('10 ×' not in code,name+' réponse non écrite')
 elif kind=='rank':
  expected=[80,250,1000] if name.startswith('ex9_') else [750,1000,80,500]
  ok(data['values']==expected,name+' relevé du texte')
  ok([data['values'][i] for i in data['order']]==sorted(expected),name+' ordre croissant calculé')
  if not data['cor']:ok('Ordre à rechercher' in code and 'Du plus léger' not in code,name+' ordre masqué')
 elif kind=='parts':
  expected=(400,250,'add') if name.startswith('ex5_') else (850,175,'subtract')
  ok((data['a'],data['b'],data['action'])==expected,name+' données des parties')
  egal(data['first']+data['second'],data['total'],0,name+' reconstitution masse totale')
  egal(data['X']-data['W']*data['first']/data['total'],0,8,name+' proportions des masses')
  if not data['cor']:ok(('Total : ? g' if data['action']=='add' else '? g') in code,name+' réponse masquée')
 elif kind=='complement':
  ok((data['have'],data['target'],data['missing'])==(800,1000,200),name+' données du complément')
  egal(data['have']+data['missing'],data['target'],0,name+' total un kilogramme')
  egal(data['X']-data['W']*.8,0,8,name+' proportion huit cents sur mille')
  if not data['cor']:ok('? g' in code and '200 g' not in code,name+' complément masqué')
 elif kind=='tare':
  ok(data['initial']==0,name+' tare à zéro avant gomme')
  if not data['cor']:ok('Tare avant' not in code,name+' préparation recherchée')
 elif kind=='sizes':
  ok(data['mass_known']==False and 'masses non données' in code,name+' aucune pesée inventée')
 elif kind=='bowl':
  ok((data['empty'],data['full'],data['content'])==(50,450,400),name+' données du bol')
  egal(data['full']-data['empty'],data['content'],0,name+' masse nette')
  if not data['cor']:ok('Graines seules : ? g' in code and '400 g' not in code,name+' contenu masqué')
 else:ok(False,name+' type inconnu')
 if data['cor']:ok(F.G in code,name+' correction en vert')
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
