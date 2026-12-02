# -*- coding: utf-8 -*-
"""Calculs exacts indépendants, fractions, données géométriques et structure."""
from fractions import Fraction as F
from pathlib import Path
import importlib.util,json,re
from sympy import sympify
D=Path(__file__).resolve().parent;N=0
def ok(c,m):
    global N
    assert c,m
    N+=1
def decomposition(a,b,q,r):
    ok(divmod(a,b)==(q,r),f'groupes {a}/{b}')
    ok(F(a,b)==q+F(r,b) and 0<=r<b,f'décomposition {a}/{b}')
for a,b,q,r in [(13,5,2,3),(26,7,3,5),(22,9,2,4),(19,4,4,3),(7,4,1,3),
 (11,4,2,3),(5,4,1,1),(9,4,2,1),(29,6,4,5),(59,12,4,11),
 (29,8,3,5),(37,15,2,7),(18,6,3,0),(23,8,2,7),(119,30,3,29),
 (61,60,1,1),(36,12,3,0),(8,6,1,2),(13,6,2,1),(25,24,1,1),
 (19,8,2,3),(23,6,3,5),(25,6,4,1),(24,6,4,0)]:decomposition(a,b,q,r)
for a,b,lo,hi in [(26,7,3,4),(13,5,2,3),(23,8,2,3),(119,30,3,4),(61,60,1,2),(23,6,3,4)]:
    ok(lo<F(a,b)<hi and hi-lo==1,f'encadrement {a}/{b}')
ok(3<=F(36,12)<4 and 3<=F(21,7)<4,'cas entier avec égalité')
ok(F(5,8)<1 and F(8,8)==1 and F(13,8)>1,'trois positions par rapport à un')
ok(F(0,6)==0 and F(15,5)==3,'fractions entières du cours')
ok(6-5==1 and 4+4+3==11 and 7-4==3,'bandes de découverte')
ok(F(15,10)/F(58,10)!=F(3,5),'parts inégales : trois morceaux ne valent pas trois cinquièmes')
ok(F(29,10)==2*F(29,20) and F(58,10)==4*F(29,20),'unités u et v, même longueur coloriée')
ok(F(1,2)*F(29,10)==F(1,4)*F(58,10),'deux mesures pour le même segment')
ok(2*6+5==17 and 24-17==7 and 25-24==1,'mosaïques')
ok(2*8+3==19 and 2*8+7==23 and F(7,8)!=F(23,8),'promenade et erreur de Léa')
ok(3*6==18 and 23-18==5 and 4*6==24,'atelier de synthèse')

# Toutes les égalités numériques simples des trois documents, y compris calculs intermédiaires.
def expr(tex):
    tex=re.sub(r'\\d?frac\s*(\{\d+\}|\d)\s*(\{\d+\}|\d)',lambda m:'('+m[1].strip('{}')+'/'+m[2].strip('{}')+')',tex)
    for a,b in [(r'\times','*'),(r'\div','/'),(r'\,',''),(r'\leq','<=')]:tex=tex.replace(a,b)
    return tex
for name in ['cours_294.txt','fiche_232.txt','exercices.txt']:
    txt=(D/name).read_text(encoding='utf8')
    for m in re.finditer(r'\$([^$\n]+)\$',txt):
        tex=expr(m[1])
        if not re.fullmatch(r'[\d\s()*/+=<>.\-]+',tex) or not re.search(r'[=<>]',tex):continue
        chunks=re.split('(<=|>=|=|<|>)',tex)
        if any(not s.strip() for s in chunks[::2]):continue
        for i in range(1,len(chunks),2):
            a,b=sympify(chunks[i-1]),sympify(chunks[i+1]);op=chunks[i]
            val={'=':a==b,'<':a<b,'>':a>b,'<=':a<=b,'>=':a>=b}[op]
            ok(bool(val),f'{name} : {m[1]}')

spec=importlib.util.spec_from_file_location('fig293',D/'figures/figures.py')
fig=importlib.util.module_from_spec(spec);spec.loader.exec_module(fig)
for cle,debut,d,n,points in [
 ('cours',0,6,15,{'A':F(8,6),'B':F(13,6)}),('decalee',4,4,4,{'C':F(19,4)}),
 ('fiche',2,5,5,{'P':F(13,5)}),('quarts',0,4,12,{'A':F(5,4),'B':F(9,4),'C':F(11,4)}),
 ('promenade',2,8,8,{'P':F(19,8),'F':F(23,8)}),('synthese',3,6,8,{'L':F(23,6),'M':F(25,6)})]:
    a,b,c,given,answers=fig.DROITES[cle]
    ok((a,b,c)==(debut,d,n),f'échelle droite {cle}')
    for nom,val in points.items():
        ok(debut+F(answers[nom],d)==val,f'coordonnée exacte {cle}/{nom}')
        ok(0<=answers[nom]<=n,f'point visible {cle}/{nom}')
    if cle in ['quarts','promenade','synthese']:
        code=fig.FIGURES[f'293_{cle}_enonce']
        ok('otGreenDark' not in code and r'\dfrac' not in code,f'énoncé sans réponses {cle}')
        ok('otGreenDark' in fig.FIGURES[f'293_{cle}_corrige'],f'corrigé vert {cle}')
ok(fig.MESURES['cours']==(4,[('AB',7)]),'segment du cours et unité')
ok(fig.MESURES['rubans']==(6,[('AB',8),('CD',13)]),'mesures des deux rubans')
for d,n in [(4,7),(6,8),(6,13)]:ok(F(n,d)*d==n,f'reports et longueur {n}/{d}')
for n,k in [(8,5),(6,5),(4,11),(4,7),(5,13),(6,23)]:
    code=fig.bandes(n,k,True)
    ok(code.count(r'\fill[')==k,f'nombre exact de parts coloriées {k}/{n}')
    ok(code.count('une unité')==(k+n-1)//n,f'unités identiques {k}/{n}')
for k in [0,17,25]:ok(fig.mosaique(k,True).count(r'\fill[')==k,f'carreaux mosaïque {k}')

text=(D/'exercices.txt').read_text(encoding='utf8')
ids=set(map(int,re.findall(r'^Id: (\d+)$',text,re.M)))
removed=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)))
meta=json.loads((D/'sauvegardes/293_source_initiale/source_en_ligne/meta.json').read_text(encoding='utf8'))
ok(len(ids)==10 and len(removed)==11 and not ids&removed,'dix gardés et onze retirés')
ok(ids|removed=={e['id'] for e in meta['exercices']},'tous les identifiants documentés')
ok(len(re.findall('^=== Découverte',text,re.M))==3,'trois découvertes')
ok(len(re.findall('^=== Entraînement',text,re.M))==3,'trois entraînements')
ok(len(re.findall('^=== Problème',text,re.M))==3,'trois problèmes')
ok(len(re.findall('^=== Synthèse',text,re.M))==1,'une synthèse')
ok(len(re.findall('^::: attention',text,re.M))>=20 and len(re.findall('^::: retenir',text,re.M))==10,'erreurs fréquentes et « À retenir » dans chaque exercice')
# Ajouts de la refonte du 16/11
ok(F(5,8)+F(3,8)==1 and 8-5==3,'3885 Q4')
ok(F(11,4)+F(1,4)==3 and 3*4-11==1,'3886 Q4')
ok(F(8,4)==2 and F(7,4)==1+F(3,4),'3889 Q4')
ok(F(7,12)+F(5,12)==1,'3892 Q4')
ok(F(30,6)==5 and 5+F(1,6)==F(31,6),'3893 Q4')
ok(F(61,60)<F(23,8)<F(119,30) and 1<F(61,60)<2 and 2<F(23,8)<3 and 3<F(119,30)<4,'3895 Q4')
ok(3-F(13,6)==F(5,6),'3891 Q4')
ok(F(17,24)+F(7,24)==1,'3899 Q4')
ok(F(7,8)-F(3,8)==F(4,8)==F(1,2) and 1000//8==125 and 4*125==500,'3903 Q4')
ok(F(24,6)==4 and F(23,6)+F(1,6)==4,'3901 Malo')
ok(F(17,3)==5+F(2,3) and F(38,9)>4 and F(38,9)<5 and F(9,4)==2+F(1,4) and F(3,2)==1+F(1,2),'cours : nouveaux exemples')
ok(F(11,4)<F(10,3) and F(1,6)<F(1,3) and F(1,10)<F(1,2) and F(3,8)<F(5,8),'cours : comparaisons')
ok(F(7,4)/2==F(7,8) and 2+F(2,3)==F(8,3) and 2+F(3,5)==F(13,5),'cours : mesures')
fig2=fig.FIGURES
for cle in ['293_cours_comparer','293_cours_entier','293_reste_corrige','293_ranger_corrige']:
    ok(cle in fig2,'figure ajoutée '+cle)
for block in re.split(r'^===\s*$',text,flags=re.M):
    if 'Id:' not in block:continue
    eno,steps=block.split('Étapes:\n');steps,sol=steps.split('Solution:\n')
    c=len(re.findall(r'^\d+\.',eno,re.M))
    ok(c==len(re.findall('^## Question',steps,re.M))==len(re.findall('^::: methode',steps,re.M))==len(re.findall('^::: resultat',steps,re.M)),f'toutes les questions corrigées : {c}')
for p in [D/'cours_294.txt',D/'fiche_232.txt',D/'exercices.txt']:
    ok(not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f\ufffd]',p.read_text(encoding='utf8')),f'texte intact {p.name}')
for p in (D/'source_en_ligne').iterdir():
    if p.is_file():ok((D/'sauvegardes/293_source_initiale/source_en_ligne'/p.name).exists(),f'source initiale préservée : {p.name}')
print(f'verif_293 : {N} contrôles exacts réussis ; contenus, fractions, mesures, figures et structure.')
