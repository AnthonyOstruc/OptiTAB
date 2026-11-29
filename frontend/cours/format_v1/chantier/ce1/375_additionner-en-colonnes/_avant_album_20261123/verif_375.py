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


# ================================================================ contrôles propres à la notion 375
# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util,json
import sympy as S
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
sp=importlib.util.spec_from_file_location('fig375',ICI/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
ok(not any(c in TOUT for c in ['\t','\b','\f']),'aucun antislash LaTeX corrompu')
# Réponses attendues saisies séparément du générateur.
CASES={
'5002':([234,125],359,(9,0),(5,0),125,369),
'5004':([405,78],483,(3,1),(8,0),78,493),
'5003':([368,247],615,(5,1),(1,1),247,625),
'5007':([642,358],1000,(0,1),(0,1),358,990),
'5006':([579,321],900,(0,1),(0,1),321,910),
'5005':([186,47,238],471,(1,2),(7,1),285,481),
'5010':([234,7],241,(1,1),(4,0),7,251),
'5008':([278,146],424,(4,1),(2,1),146,434),
'5009':([185,76,239],500,(0,2),(0,2),315,510),
'nouveau-1':([307,286],593,(3,1),(9,0),286,603)}
relations=0;trous=0
def arith(texte,ident=None):
 global relations,trous
 for m in re.finditer(r'\$\$(.*?)\$\$|\$([^$\n]+)\$',texte,re.S):
  f=(m[1] if m[1] is not None else m[2]).replace(r'\times','*')
  parts=f.split('=')
  if len(parts)<2:continue
  if r'\ldots' in f:
   ok(ident in CASES,'addition à trou connue')
   match=re.fullmatch(r'\s*(\d+)\s*\+\s*\\ldots\s*=\s*(\d+)\s*',f)
   ok(match is not None,'syntaxe de l’addition à trou')
   a,z=map(int,match.groups());answer=CASES[ident][4]
   egal(z-a,answer,0,'complément imprimé '+ident)
   parts=[p.replace(r'\ldots',str(answer)) for p in parts];trous+=1
  for a,b in zip(parts,parts[1:]):
   egal(int(S.sympify(a)),int(S.sympify(b)),0,'égalité imprimée '+f);relations+=1
arith(COURS);arith(FICHE)
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok(len(blocks)==10,'dix exercices')
for b in blocks:
 ident=re.search(r'^Id: (\S+)',b,re.M)[1];arith(b,ident)
 nums,total,u,d,missing,near=CASES[ident]
 en=b.split('Énoncé:')[1].split('Étapes:')[0];et=b.split('Étapes:')[1].split('Solution:')[0]
 res=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S)
 sol=re.findall(r'^\d+\. (.*)',b.split('Solution:')[1],re.M)
 ok(len(res)==len(re.findall(r'^\d+\. ',en,re.M))==5,ident+' cinq questions')
 ok(res==sol,ident+' résultat et solution identiques')
 eq='+'.join(map(str,nums))+'='+str(total)
 ok('$'+eq+'$' in res[0],ident+' somme première imprimée')
 ok(tuple(map(int,re.findall(r'\d+',res[1])))==u,ident+' unités et report imprimés')
 ok(tuple(map(int,re.findall(r'\d+',res[2])))==d,ident+' dizaines et report imprimés')
 ok(res[3]==f'Le nombre manquant est {missing}.',ident+' complément imprimé')
 change=-10 if ident=='5007' else 10
 ok(res[4]==f'${nums[0]}+{missing+change}={near}$.',ident+' somme voisine imprimée')
 egal(sum(nums),total,0,ident+' somme recalculée')
 egal(sum(nums[1:]),missing,0,ident+' complément recalculé')
 egal(sum(nums)+change,near,0,ident+' effet de dix de plus ou de moins')
 us=sum(n%10 for n in nums);ds=sum(n//10%10 for n in nums)+us//10
 ok(divmod(us,10)==(u[1],u[0]),ident+' échange des unités')
 ok(divmod(ds,10)==(d[1],d[0]),ident+' échange des dizaines')
 for sec in re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]:
  ok(sec.count('::: etape ')==2,ident+' deux étapes')
  ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),ident+' erreur après résultat')
 ok('::: retenir' in et.rsplit('::: attention Erreur fréquente',1)[-1],ident+' retenir final')
ok(trous==10,'dix additions à trou vérifiées')
ok(relations==re.sub(r'^===.*$','',TOUT,flags=re.M).count('='),'toutes les égalités imprimées sont recalculées')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(CASES)-{'nouveau-1'},'tous les identifiants existants conservés')

# Figures : contrôler les chiffres à leur position et la valeur des reports.
ok(len(F.FIGURES)==26,'vingt-six figures')
course={'c_alignement':[405,78],'c_sans_retenue':[234,125],'c_deux_retenues':[386,257],'c_trois_nombres':[186,47,238],'c_mille':[642,358],'f_retenues':[386,257]}
order=list(CASES)
for name,data in F.SPECS.items():
 nums=CASES[order[int(re.search(r'ex(\d+)',name)[1])-1]][0] if name.startswith('ex') else course[name]
 ok(data['nums']==nums,name+' nombres du texte')
 egal(data['total'],sum(nums),0,name+' résultat')
 carry=0;out={}
 for row,p in zip(data['rows'],[1,10,100]):
  ds=[n//p%10 for n in nums];subtotal=sum(ds)+carry
  ok(row['power']==p and row['digits']==ds,name+' bons chiffres au bon rang')
  egal(row['incoming'],carry,0,name+' report entrant')
  egal(row['total'],subtotal,0,name+' total de colonne')
  egal(row['digit'],subtotal%10,0,name+' chiffre restant')
  carry=subtotal//10
  egal(row['outgoing'],carry,0,name+' report sortant')
  if carry:out[p*10]=carry
 ok(data['carries']==out,name+' reports placés dans les colonnes d’arrivée')
 code=F.FIGURES[name]
 if name.endswith('_en'):
  ok(not data['cor'] and F.G not in code and 'Somme à calculer' in code,name+' énoncé sans réponse')
 if name.endswith('_cor'):
  ok(data['cor'] and F.G in code,name+' corrigé complété')
 # Les coordonnées horizontales sont un multiple de 1,3 cm pour chaque rang.
 for k,n in enumerate(nums):
  for j,p in enumerate([1000,100,10,1]):
   if n>=p:ok(f'({j*1.3:.5f},{-k*.8:.5f})' in code,name+' chiffre aligné')
ok(F.SPECS['c_mille']['carries'][1000]==1,'dix centaines reportées en un millier')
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
