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


# ================================================================ contrôles propres à la notion 383
# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f383',ICI/'figures/figures.py')
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
EXPECTED=[(360,145,215,2),(412,238,174,0),(500,367,133,2),(243,186,57,0),(302,254,48,1),(125,89,36,2),(363,278,85,0),(510,384,126,0),(165,140,25,0),(340,305,35,1)]
IDS=['5074','5075','5076','5077','5078','5079','5080','5081','5082','nouveau-1']
for total,left,right,unknown in EXPECTED:
 egal(left+right,total,0,'tout indépendant')
 egal(total-left,right,0,'partie droite')
 egal(total-right,left,0,'partie gauche')
for a,b,z in [(215,-10,205),(238,8,246),(246,174,420),(133,-20,113),(367,20,387),(387,113,500),(243,-50,193),(254,50,304),(89,-10,79),(36,10,46),(46,79,125),(363,-350,13),(350,13,363),(510,-100,410),(165,-30,135),(305,40,345)]:egal(a+b,z,0,'variante indépendante')
relations=0
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=re.sub(r'\s','',formule.replace(r'\times','*').replace(r'\,',''))
 if '=' not in f:continue
 parts=f.split('=')
 for left,right in zip(parts,parts[1:]):
  ok(re.fullmatch(r'[\d+*()-]+',left) is not None and re.fullmatch(r'[\d+*()-]+',right) is not None,'égalité numérique reconnue')
  egal(int(S.sympify(left)),int(S.sympify(right)),0,'égalité imprimée '+f);relations+=1
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités recalculées')
FIRSTCALC={'5074':r'$360-145$.','5075':r'$238+174$.','5076':r'$500-367$.','5077':r'$186+57$.','5078':r'$302-48$.','5079':r'$125-89$.','5081':r'$384+126$.','nouveau-1':r'$340-35$.'}
LASTVALUES={'5074':205,'5075':420,'5076':113,'5077':193,'5078':304,'5079':79,'5081':410,'5082':135,'nouveau-1':345}
INITIAL={'5074':215,'5075':412,'5076':133,'5077':243,'5078':254,'5079':36,'5080':363,'5081':510,'5082':165,'nouveau-1':305}
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok(len(blocks)==10,'dix exercices')
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'ordre des exercices')
for block in blocks:
 ident=re.search(r'^Id: (\S+)',block,re.M)[1]
 en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 answers=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S)
 sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 ok(len(answers)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(answers==sol,ident+' résultats identiques aux solutions')
 # Les dollars entourant les entiers sont conservés pour les réponses existantes.
 clean=[s.replace('$','') for s in answers]
 if ident=='5080':
  ok(answers[0]=='Il faut comparer 350 au total des deux collections.','toutes les photos à comparer')
  ok(str(INITIAL[ident]) in clean[1],'total des photos')
  ok(answers[2]=='Non, l’album ne suffit pas.','capacité insuffisante')
  ok(clean[3]=='13 places.','places manquantes')
  ok(answers[4]=='13 places supplémentaires permettent de ranger les 363 photos.','contrôle capacité')
 elif ident=='5082':
  ok(answers[0]=='140 représente le nombre d’objets qui restent.','rôle du reste')
  ok(answers[1]=='J’ai donné 25 cartes et il m’en reste 140. Combien en avais-je au départ ?','histoire cohérente')
  ok(str(INITIAL[ident]) in clean[2],'départ reconstitué')
  ok('165' in clean[3],'départ vérifié')
 else:
  ok(answers[1].replace(' ','')==FIRSTCALC[ident].replace(' ',''),ident+' opération choisie')
  ok(str(INITIAL[ident]) in clean[2],ident+' quantité cherchée calculée')
  total,left,right,unknown=EXPECTED[IDS.index(ident)]
  expectedcalc=(f'{total}-{right}={left}' if unknown==0 else (f'{left}+{right}={total}' if unknown==1 else f'{right}+{left}={total}'))
  ok(expectedcalc in clean[3].replace(' ',''),ident+' contrôle inverse')
  direction='plus grande' if unknown==0 else 'plus petite'
  ok(direction in answers[0],ident+' taille relative de la quantité cherchée')
 if ident in LASTVALUES:ok(str(LASTVALUES[ident]) in clean[4],ident+' variante exacte')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 ok('[IMAGE_1]' in en and '[IMAGE_2]' not in en,ident+' image énoncé')
 sec3=re.split(r'^## Question \d+ : ',et,flags=re.M)[3]
 ok('[IMAGE_2]' in sec3,ident+' schéma à la question de calcul')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'tous les identifiants existants conservés')
course={'c_partie':EXPECTED[0],'c_total':EXPECTED[1],'c_don':EXPECTED[3],'c_recu':EXPECTED[4],'f_partie':EXPECTED[0]}
ok(len(F.FIGURES)==25,'vingt-cinq figures')
for name,data in F.SPECS.items():
 code=F.FIGURES[name]
 expected=EXPECTED[int(re.match(r'ex(\d+)',name)[1])-1] if name.startswith('ex') else course[name]
 total,left,right,unknown=expected
 ok((data['total'],data['left'],data['right'],data['unknown'])==expected,name+' données du texte')
 egal(left+right,total,0,name+' tout et parties')
 W=data['width'];cut=data['cut'];rects=data['rectangles']
 egal(cut/W-left/total,0,6,name+' partie gauche proportionnelle')
 egal((W-cut)/W-right/total,0,6,name+' partie droite proportionnelle')
 ok(rects[0][2]==rects[1][0] and rects[0][0]==0 and rects[1][2]==W,name+' réunion sans recouvrement')
 ok(code.count('rectangle')==3,name+' tout et deux parties dessinés')
 if data['cor']:
  ok(f'{left} + {right} = {total}' in code,name+' vérification imprimée')
  ok(F.G in code,name+' réponse en vert')
 else:
  ok(code.count('?')==1,name+' une inconnue masquée')
  ok(F.G not in code,name+' pas de réponse en vert')
  sought=[total,left,right][unknown]
  ok('{'+str(sought)+'};' not in code,name+' réponse absente des étiquettes')
 if name.startswith('ex7_'):
  ok(data['capacity']==350,name+' capacité album')
  if data['cor']:ok('363 − 350 = 13 places' in code,name+' manque exact')
 else:ok(data['capacity'] is None,name+' pas de capacité ajoutée')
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
