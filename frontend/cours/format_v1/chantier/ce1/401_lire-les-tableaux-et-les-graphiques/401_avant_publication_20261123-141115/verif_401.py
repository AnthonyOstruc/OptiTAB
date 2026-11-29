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


# ================================================================ contrôles propres à la notion 401
# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json,importlib.util
_liens=json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel,_logique in _liens.items():EXOS=re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique,EXOS,flags=re.M)
TOUT=COURS+FICHE+EXOS
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
IDS=['5238','5236','5237','5241','5240','5239','5243','5244','5242','nouveau-1']
ANSWER=[['Mardi, avec 2 élèves de plus.','13 élèves.','17 élèves.','7 élèves.','4 élèves.'],['7 élèves.','13 élèves.','17 élèves.','Mardi, avec 2 élèves de plus.','4 élèves.'],['13 élèves.','7 élèves.','17 élèves.','Mardi, avec 2 élèves de plus.','4 élèves.'],['3 votes.','13 personnes.','Ballon : 6 votes ; Dessin : 3 votes.','4 votes.','15 votes.'],['13 personnes.','Ballon : 6 votes ; Dessin : 3 votes.','3 votes.','4 votes.','15 votes.'],['Ballon : 6 votes ; Dessin : 3 votes.','13 personnes.','3 votes.','4 votes.','15 votes.'],['Il manque les noms des choix sous les barres.','13 personnes.','3 votes.','4 votes.','15 votes.'],['Combien d’élèves viennent à vélo lundi ? 5 élèves.','Combien viennent à pied ou à vélo mardi ? 17 élèves.','17 élèves.','Mardi, avec 2 élèves de plus.','4 élèves.'],['17 élèves.','13 élèves.','7 élèves.','Mardi, avec 2 élèves de plus.','4 élèves.'],['5 élèves.','4 élèves.','7 élèves.','7 élèves.','Équipe B, avec 2 élèves de plus.']]
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'identifiants et ordre pédagogique')
for k,b in enumerate(blocks):
 en=b.split('Énoncé:')[1].split('Étapes:')[0];et=b.split('Étapes:')[1].split('Solution:')[0]
 a=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S);sol=re.findall(r'^\d+\. (.*)',b.split('Solution:')[1],re.M)
 ok(a==ANSWER[k],IDS[k]+' cinq réponses indépendantes');ok(a==sol,IDS[k]+' solutions identiques')
 ok(len(re.findall(r'^\d+\. ',en,re.M))==5,IDS[k]+' cinq questions')
 secs=re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]
 for sec in secs:ok(sec.count('::: etape ')==2 and '::: attention Erreur fréquente' in sec,IDS[k]+' raisonnement complet')
 iq=4 if k==9 else 5 if k in [0,1,2,7,8] else 3
 ok('[IMAGE_2]' in secs[iq-1],IDS[k]+' figure à la question utile')
 if k in [0,1,2,7,8]:
  ok('| À pied | 8 | 10 |' in en and '| À vélo | 5 | 7 |' in en,IDS[k]+' valeurs originales du tableau')
  ok('autres modes éventuels ne sont pas donnés' in en,IDS[k]+' portée du total précisée')
 if k in [3,4,5,6]:ok('Une seule réponse est comptée par personne.' in en and 'vote initial' in en,IDS[k]+' règle vote et ajout distingués')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'anciens identifiants conservés')
from sympy import sympify
for f in re.findall(r'(?<!\$)\$(?!\$)(.*?)\$(?!\$)',TOUT,re.S):
 parts=f.split('=');ok(len(parts)==2,'égalité vérifiable du texte')
 if len(parts)==2:egal(float(sympify(parts[0]))-float(sympify(parts[1])),0,8,'recalcul '+f)
transport=[[8,10],[5,7]];books=[[3,5],[4,2]];votes=[4,3,6];updated=[4,5,6]
egal(transport[1][1],7,0,'vélo mardi');egal(sum(row[0] for row in transport),13,0,'total lundi');egal(sum(row[1] for row in transport),17,0,'total mardi')
egal(transport[1][1]-transport[1][0],2,0,'écart vélo');egal(sum(row[1]-row[0] for row in transport),4,0,'écart des totaux')
egal(sum(votes),13,0,'nombre de votants');egal(votes[2]-votes[1],3,0,'écart des jeux');egal(votes[0],4,0,'Lecture')
egal(sum(updated),15,0,'nouveau total');ok(updated==[votes[0],votes[1]+2,votes[2]],'seule catégorie Dessin changée')
ok(max(votes)==votes[2]==6 and max(updated)==updated[2]==6,'Ballon reste plus fréquent')
egal(books[0][1],5,0,'BD B');egal(books[1][0],4,0,'Albums A')
for j in range(2):egal(sum(row[j] for row in books),7,0,'effectif équipe '+str(j))
egal(sum(map(sum,books)),14,0,'quatorze élèves distincts');egal(books[0][1]-books[0][0],2,0,'écart BD')
sp=importlib.util.spec_from_file_location('f401',ICI/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
ok(len(F.FIGURES)==25,'25 figures')
for name,d in F.SPECS.items():
 code=F.FIGURES[name];cor=d['cor']
 if d['type']=='chart':
  expected=updated if d['key']=='ajout' else votes
  ok(d['names']==['Lecture','Dessin','Ballon'] and d['values']==expected,name+' valeurs indépendantes')
  ok(d['unit']==1 and d['limit']==7 and d['xs']==[1.2,3.4,5.6] and d['width']==.96,name+' échelle et largeur communes')
  for y in range(8):ok(f'(0,{y})--(6.7,{y})' in code,name+' graduations un en un')
  ok('(0,0)--(0,7.6)' in code and '(0,0)--(6.7,0)' in code,name+' zéro commun')
  for x,n,v in zip(d['xs'],d['names'],expected):
   ok(f'({x-.48},0) rectangle ({x+.48},{v})' in code,name+' barre de donnée réellement tracée')
   ok(F.label(x,-1,n,F.B,11) in code,name+' bon nom sous bonne barre')
   annotation=F.label(x,v+.5,str(v),F.G,11)
   ok((annotation in code)==cor,name+' valeurs annotées seulement au corrigé')
  if not cor:ok('otGreenDark' not in code,name+' données seules sans réponse annotée')
 elif d['type']=='double':
  book=d['key']=='livres';expected=books if book else transport;rows=['BD','Albums'] if book else ['À pied','À vélo'];cols=['Équipe A','Équipe B'] if book else ['Lundi','Mardi'];target=(0,1) if book else (1,1)
  ok(d['values']==expected and d['rows']==rows and d['columns']==cols,name+' double entrée exacte')
  ok(d['xs']==[0,2.5] and d['ys']==[1,-.5] and d['target']==target,name+' positions et cible indépendantes')
  for j,col in enumerate(cols):ok(F.label([0,2.5][j],2.5,col,F.B,11) in code,name+' en-tête colonne')
  for i,row in enumerate(rows):
   y=[1,-.5][i];ok(F.label(-2.5,y,row,F.B,11) in code,name+' en-tête ligne')
   for j,v in enumerate(expected[i]):
    colour=F.G if cor and (i,j)==target else F.B
    ok(F.label([0,2.5][j],y,str(v),colour,11) in code,name+' bonne valeur dans vraie case')
  if cor:
   i,j=target;x=[0,2.5][j];y=[1,-.5][i]
   ok(f'({x-1.25},{y-.75}) rectangle ({x+1.25},{y+.75})' in code,name+' mise en évidence exacte sans déplacer les nombres')
  else:ok('otGreenDark' not in code and 'Écart des totaux' not in code,name+' données seules sans résultat')
 else:ok(False,name+' type reconnu')
 if cor:ok(F.G in code,name+' correction verte')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche complète')
ok('pas connaître le nombre d’élèves différents' in COURS,'ne pas additionner deux jours comme personnes distinctes')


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
