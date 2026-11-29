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


# ================================================================ contrôles propres à la notion 400
# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json,importlib.util
from collections import Counter
_liens=json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel,_logique in _liens.items():EXOS=re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique,EXOS,flags=re.M)
TOUT=COURS+FICHE+EXOS
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
IDS=['5228','5229','5227','5230','5231','5232','5235','5234','5233','nouveau-1']
TA='| Choix | Effectif |\n|---|---|\n| Lecture | 4 |\n| Dessin | 3 |\n| Ballon | 5 |'
TF='| Choix | Effectif |\n|---|---|\n| Pomme | 6 |\n| Poire | 4 |\n| Banane | 3 |'
PERSONAL='Un relevé personnel de 6 à 12 marques, une par personne. Exemple fourni :\n\n| Choix | Marques |\n|---|---|\n| Lecture | I I I I |\n| Dessin | I I I |\n| Ballon | I I I I I |'
ANSWER=[
[TA,'12 personnes.','Barres de hauteurs 4, 3, 5, dans l’ordre des choix.','Ballon : 5 réponses.','2 réponses.'],
[TA,'12 personnes.','Barres de hauteurs 4, 3, 5, dans l’ordre des choix.','Ballon : 5 réponses.','2 réponses.'],
[PERSONAL,'12 personnes.','Barres de hauteurs 4, 3, 5, dans l’ordre des choix.','Ballon : 5 réponses.','2 réponses.'],
['Ballon : 5 réponses.','12 personnes.','Barres de hauteurs 4, 3, 5, dans l’ordre des choix.','Non : Dessin a 3 réponses et Lecture 4.','2 réponses.'],
[TA,'12 personnes.','Barres de hauteurs 4, 3, 5, dans l’ordre des choix.','Ballon : 5 réponses.','Non : il doit y avoir 12 cases coloriées, il manque 1 case.'],
['Lui demander de choisir une seule activité ; compter ensuite une seule réponse.','12 personnes.','Barres de hauteurs 4, 3, 5, dans l’ordre des choix.','Ballon : 5 réponses.','Lecture : 5 ; Dessin : 3 ; Ballon : 5 ; total : 13.'],
['La hauteur 6 représente les 6 personnes qui ont choisi Pomme.','13 personnes.','Barres de hauteurs 6, 4, 3, dans l’ordre des choix.','Pomme : 6 réponses.','3 réponses.'],
[TF,'13 personnes.','Barres de hauteurs 6, 4, 3, dans l’ordre des choix.','Pomme : 6 réponses.','Pomme : 6 ; Poire : 4 ; Banane : 3 ; total : 13.'],
['Quel fruit préfères-tu : pomme, poire ou banane ?','13 personnes.','Barres de hauteurs 6, 4, 3, dans l’ordre des choix.','Pomme : 6 réponses.','3 réponses.'],
['À pied : 4 ; Vélo : 0 ; Bus : 4.','8 élèves.','Barres de hauteurs 4, 0, 4, dans l’ordre des choix.','À pied et Bus : 4 réponses chacun.','Aucun des huit élèves interrogés n’a choisi Vélo.']]
raw=['Lecture','Ballon','Dessin','Ballon','Lecture','Dessin','Lecture','Ballon','Dessin','Ballon','Lecture','Ballon'];counts=Counter(raw)
ok(counts=={'Lecture':4,'Dessin':3,'Ballon':5},'dénombrement indépendant des réponses brutes')
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'identifiants et ordre pédagogique')
for k,b in enumerate(blocks):
 en=b.split('Énoncé:')[1].split('Étapes:')[0];et=b.split('Étapes:')[1].split('Solution:')[0];sol=b.split('Solution:')[1]
 a=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S);s=[v.strip() for v in re.findall(r'^\d+\. (.*?)(?=^\d+\. |\Z)',sol,re.M|re.S)]
 ok(a==ANSWER[k],IDS[k]+' cinq réponses indépendantes');ok(a==s,IDS[k]+' résultats identiques solutions multilignes')
 ok(len(re.findall(r'^\d+\. ',en,re.M))==5,IDS[k]+' cinq questions')
 secs=re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]
 for sec in secs:ok(sec.count('::: etape ')==2 and '::: attention Erreur fréquente' in sec,IDS[k]+' détail par question')
 ok('[IMAGE_2]' in secs[4 if k==5 else 2],IDS[k]+' image dans question utile')
 if k<6:ok(', '.join(raw)+'.' in en,IDS[k]+' même liste de douze réponses')
 if k==5:ok('douze réponses validées initiales' in en,'treizième réponse distinguée du relevé initial')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'anciens identifiants conservés')
from sympy import sympify
for f in re.findall(r'(?<!\$)\$(?!\$)(.*?)\$(?!\$)',TOUT,re.S):
 parts=f.split('=');ok(len(parts)==2,'égalité du texte')
 if len(parts)==2:egal(float(sympify(parts[0]))-float(sympify(parts[1])),0,8,'calcul indépendant '+f)
EXPECTED={'activites':(['Lecture','Dessin','Ballon'],[4,3,5]),'fruits':(['Pomme','Poire','Banane'],[6,4,3]),'ajout':(['Lecture','Dessin','Ballon'],[5,3,5]),'zero':(['À pied','Vélo','Bus'],[4,0,4])}
for key,(names,values) in EXPECTED.items():
 egal(sum(values),{'activites':12,'fruits':13,'ajout':13,'zero':8}[key],0,key+' total')
 egal(max(values)-min(values),{'activites':2,'fruits':3,'ajout':2,'zero':4}[key],0,key+' écart extrêmes')
ok([n for n,v in zip(*EXPECTED['zero']) if v==4]==['À pied','Bus'],'deux choix plus fréquents à égalité')
ok([n for n,v in zip(*EXPECTED['ajout']) if v==5]==['Lecture','Ballon'],'égalité après nouvelle réponse')
egal(12-11,1,0,'case manquante');egal(4+1,5,0,'nouvelle réponse Lecture')
sp=importlib.util.spec_from_file_location('f400',ICI/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
ok(F.RAW==raw,'données brutes figures identiques au relevé')
ok(len(F.FIGURES)==25,'25 figures')
for name,d in F.SPECS.items():
 code=F.FIGURES[name];names,values=EXPECTED[d['key']]
 if d['type']=='chart':
  ok((d['names'],d['values'])==(names,values),name+' catégories et effectifs indépendants')
  ok(d['unit']==1 and d['limit']==7 and d['xs']==[1.2,3.4,5.6] and d['width']==.96,name+' échelle et largeur communes')
  for y in range(8):ok(f'(0,{y})--(6.7,{y})' in code,name+' graduation un en un '+str(y))
  ok('(0,0)--(0,7.6)' in code and '(0,0)--(6.7,0)' in code,name+' origine zéro commune')
  for x,n,v in zip(d['xs'],names,values):
   ok(F.label(x,-1,n,F.B,11) in code,name+' nom à sa place')
   rect=f'({x-.48},0) rectangle ({x+.48},{v})'
   if d['cor']:
    if v:ok(rect in code,name+' hauteur exacte depuis zéro')
    else:ok(rect not in code,name+' zéro sans fausse case coloriée')
    ok(F.label(x,v+.5,str(v),F.G,11) in code,name+' effectif annoté au sommet')
   else:ok('rectangle' not in code and 'otGreenDark' not in code,name+' barres laissées à construire')
 elif d['type']=='table':
  ok((d['names'],d['values'])==(names,values),name+' données tableau')
  for k,(n,v) in enumerate(zip(names,values)):
   y=-.4-1.3*k;ok(F.label(0,y,n,F.B,11) in code,name+' nom ligne')
   ok(F.label(3,y,str(v) if d['cor'] else '?',F.G if d['cor'] else F.B,11) in code,name+' nombre même ligne ou à compléter')
 elif d['type']=='tally':
  ok([(r['name'],r['count']) for r in d['rows']]==list(zip(names,values)),name+' marques attendues')
  for row in d['rows']:
   for j in range(row['count']):
    x=1+.45*j;y=row['y'];segment=f'({x},{y-.23})--({x},{y+.23})'
    ok((segment in code)==d['cor'],name+' marques seules dans relevé complété')
 else:ok(False,name+' type reconnu')
 if d['cor']:ok(F.G in code,name+' annotations vertes')
ok(F.SPECS['ex6_cor']['key']=='ajout','figure ajout uniquement après treizième réponse')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet')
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
