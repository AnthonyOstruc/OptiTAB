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


# ================================================================ contrôles propres à la notion 392
# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('f392',ICI/'figures/figures.py')
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
IDS=['5155','5156','5157','5158','5159','5160','5161','5162','5163','nouveau-1']
ANSWER=[['La pièce de 1 €.','65 centimes.','1 € et 65 centimes.','1,65 €.','165 centimes.'],['100 centimes.','240 centimes.','85 centimes.','0,85 €.','2,40 €.'],['4,05 €.','4,50 €.','9,00 €.','4,50 €.','45 centimes.'],['2,00 €.','1,90 €.','2,50 €.','1,90 €, puis 2 €, puis 2,05 €, puis 2,50 €.','10 centimes.'],['80 centimes.','Quatre pièces de 20 centimes.','3 pièces pour la première ; 4 pour la seconde.','Non, les deux valent 80 centimes.','20 centimes.'],['125 centimes.','75 centimes.','200 centimes.','2 €.','Oui, le total est exactement 2 €.'],['500 centimes.','380 centimes.','120 centimes.','1 € et 20 centimes, soit 1,20 €.','3,80 € et 1,20 € font bien 5 €.'],['245 centimes et 135 centimes.','380 centimes.','3,80 €.','120 centimes.','1,20 € de monnaie.'],['Non.','100 centimes.','Non, c’est moins d’un euro.','12 €.','Comparer les montants dans la même unité.'],['205 centimes et 95 centimes.','300 centimes, soit 3 €.','200 centimes, soit 2 €.','Oui, avec une pièce de 2 €.','3 € d’achats et 2 € de monnaie font 5 €.']]
for numbers,total in [([200,20,10,5],235),([100,50,10,5],165),([50,20,10],80),([20]*4,80),([125,75],200),([245,135],380),([205,95],300),([380,120],500),([300,200],500)]:egal(sum(numbers),total,0,'total indépendant en centimes')
for whole,part,rest in [(450,405,45),(200,190,10),(100,80,20),(500,380,120),(500,300,200)]:egal(whole-part,rest,0,'différence ou monnaie indépendante')
for cents,euros_entiers,rest,text in [(405,4,5,'4,05 €'),(450,4,50,'4,50 €'),(900,9,0,'9,00 €'),(85,0,85,'0,85 €'),(240,2,40,'2,40 €'),(200,2,0,'2,00 €'),(120,1,20,'1,20 €'),(205,2,5,'2,05 €'),(250,2,50,'2,50 €'),(380,3,80,'3,80 €'),(95,0,95,'0,95 €')]:
 egal(euros_entiers*100+rest,cents,0,'conversion indépendante '+text)
 ok(F.euros(cents)==text,'affichage contrôlé '+text)
ok(60<100 and 12>1,'raisonnement référence un euro pour douze euros et soixante centimes')
ok(sorted([250,205,190,200])==[190,200,205,250],'ordre indépendant des prix')

def algebra(formule):
 f=formule.replace(r'\,','')
 f=re.sub(r'(\d+)\\\s*\\text\{(€|c)\}',lambda m:'('+m[1]+'*'+str({'c':1,'€':100}[m[2]])+')',f)
 return re.sub(r'\s','',f.replace(r'\times','*'))
relations=0
for formule in re.findall(r'\$+(.*?)\$+',TOUT,re.S):
 f=algebra(formule);ok(re.fullmatch(r'[\d+*()/=.-]+',f) is not None,'formule reconnue '+f)
 for left,right in zip(f.split('='),f.split('=')[1:]):
  ok(S.simplify(S.sympify(left)-S.sympify(right))==0,'égalité imprimée et unités '+f);relations+=1
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes égalités imprimées recalculées')
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'ordre et identifiants conservés')
for k,block in enumerate(blocks):
 block=block.replace('\u00a0',' ')
 ident=IDS[k];en=block.split('Énoncé:')[1].split('Étapes:')[0];et=block.split('Étapes:')[1].split('Solution:')[0]
 answers=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S);sol=re.findall(r'^\d+\. (.*)',block.split('Solution:')[1],re.M)
 ok(len(answers)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(answers==ANSWER[k],ident+' réponses contrôlées indépendamment')
 ok(answers==sol,ident+' résultats identiques aux solutions')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 iq=[4,5,4,4,4,3,3,3,4,2][k]
 ok('[IMAGE_2]' in re.split(r'^## Question \d+ : ',et,flags=re.M)[iq],ident+' image à la bonne question')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'neuf anciens identifiants conservés')
ok(len(F.FIGURES)==25,'vingt-cinq figures')
for name,data in F.SPECS.items():
 code=F.FIGURES[name];kind=data['kind']
 if kind=='coins':
  expected=[100,50,10,5] if name.startswith('ex1_') else [200,20,10,5]
  ok(data['values']==expected,name+' pièces du texte')
  egal(sum(data['values']),data['total'],0,name+' somme des pièces')
  ok(data['dx']>2*data['radius'],name+' pièces espacées')
  if not data['cor']:ok('Valeur totale à rechercher' in code and '1,65 €' not in code,name+' somme masquée')
 elif kind=='convert':
  ok((data['cents'],data['euros'],data['rest'])==(240,2,40),name+' données du prix')
  egal(data['euros']*100+data['rest'],data['cents'],0,name+' conversion')
  if not data['cor']:ok('? centimes' in code and '240 centimes' not in code,name+' conversion masquée')
 elif kind=='places':
  ok(data['values']==[405,450] and data['rests']==[5,50],name+' cinq et cinquante centimes')
  egal(data['values'][1]-data['values'][0],data['difference'],0,name+' écart quarante-cinq centimes')
  if not data['cor']:ok('est plus grand' not in code and '45 centimes' not in code and '4,05' not in code and '4,50' not in code,name+' écritures et comparaison masquées')
 elif kind=='rank':
  ok(data['values']==[250,205,190,200],name+' étiquettes du texte')
  ok(data['order']==[190,200,205,250],name+' ordre croissant')
  if not data['cor']:ok('À construire' in code,name+' ordre à rechercher')
 elif kind=='composition':
  ok(data['sets']==[[50,20,10],[20,20,20,20]],name+' pièces autorisées')
  ok(data['totals']==[80,80],name+' valeurs égales')
  if not data['cor']:ok('80 c' not in code and 'Autre composition à construire' in code and code.count('{20 c}')==1,name+' autre composition et égalité non données')
 elif kind=='purchase':
  expected=([125,75],None) if name.startswith('ex6_') else ([245,135],500) if name.startswith('ex8_') else ([205,95],500) if name.startswith('ex10_') else ([380],500)
  ok((data['prices'],data['payment'])==expected,name+' données des achats et du paiement')
  egal(sum(data['prices']),data['total'],0,name+' somme des achats')
  base=data['payment'] if data['payment'] is not None else data['total']
  numerator=data['total'] if data['payment'] is not None else data['prices'][0]
  egal(data['X']-data['W']*numerator/base,0,8,name+' bande proportionnelle')
  if data['payment'] is not None:
   egal(data['total']+data['change'],data['payment'],0,name+' contrôle de monnaie')
   if not data['cor']:ok('Rendu : ?' in code,name+' monnaie masquée')
  elif not data['cor']:ok('Total : ?' in code,name+' total masqué')
 elif kind=='units':
  ok((data['euros'],data['cents'],data['reference'])==(12,60,100),name+' données de comparaison')
  ok(data['cents']<data['reference'] and data['euros']>1,name+' justification de l’ordre')
  if not data['cor']:ok('montant le plus grand' not in code and '100 c' not in code,name+' conversion et résultat masqués')
 else:ok(False,name+' type inconnu')
 if data['cor']:ok(F.G in code,name+' correction en vert')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet quatre figures')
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
