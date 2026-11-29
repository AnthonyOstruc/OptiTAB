# -*- coding: utf-8 -*-
"""Vérification indépendante exacte de tous les nombres et supports de 295."""
from fractions import Fraction as F
from pathlib import Path
from sympy import sympify
import json,re,importlib.util
D=Path(__file__).resolve().parent;N=0
def ok(c,m):
    global N
    assert c,m
    N+=1
def part(total,num,den,attendu):
    ok(F(total*num,den)==attendu,f'{num}/{den} de {total}')
    ok(total//den*num==attendu and total%den==0,f'partage entier {total}/{den}')

# Cours : partie d'un tout, répétition, cas >1 et égal à1, moitiés, reconstitution.
for t,n,d,a in [(40,3,5,24),(60,3,4,45),(20,5,4,25),(12,1,2,6),(30,1,2,15),
 (80,1,2,40),(80,1,4,20),(80,3,4,60),(35,4,5,28),(63,2,7,18),
 (48,1,4,12),(36,1,3,12),(24,2,3,16),(100,3,4,75),(60,3,4,45),
 (60,1,6,10),(18,1,2,9),(36,1,3,12),(24,3,4,18),(32,3,4,24),
 (600,1,2,300),(600,1,4,150),(600,3,4,450),(45,3,5,27),(28,1,4,7),
 (72,7,12,42),(72,5,12,30),(80,3,8,30),(50,2,5,20),(120,3,5,72),(60,3,4,45)]:part(t,n,d,a)
for entier,num,den,total,q,r in [(3,2,5,6,1,1),(2,7,4,14,3,2),(3,5,4,15,3,3),(4,2,3,8,2,2),(7,3,4,21,5,1)]:
    ok(entier*F(num,den)==F(total,den),f'répétition {entier} fois {num}/{den}')
    ok(total==entier*num and divmod(total,den)==(q,r),f'groupes de parts {total}/{den}')
ok(F(2,4)==F(1,2) and F(3,4)==F(1,2)+F(1,4) and F(3,6)==F(1,2),'relations usuelles')
for n in range(1,16,2):
    q=(n-1)//2
    ok(F(n,2)==q+F(1,2),f'moitié de {n}')
    ok(2*q+1==n and 2*(q+F(1,2))==n,f'réunion des moitiés de {n}')
for a,b,result in [(24,16,8),(35,28,7),(48,12,36),(36,12,24),(72,42,30),(80,30,50),(50,20,30),(120,72,48),(72,68,4),(120,68,52)]:
    ok(a-b==result and b+result==a,f'complément de {b} dans {a}')
for known,num,den,total in [(18,2,7,63),(27,3,5,45),(7,1,4,28),(45,3,4,60)]:
    ok(known%num==0 and known//num*den==total,f'reconstitution {known} connu sur {num}/{den}')
    ok(F(total*num,den)==known,f'contrôle de reconstitution {total}')
ok(12>9,'le tiers de 36 dépasse la moitié de18')
ok(18!=24,'trois quarts de24 et de32 différents')
ok(30//6==5 and 5*6+42==72,'arrosoirs et capacité')
ok(30+20+30==80 and 80//5*2==32 and 32!=20,'livraisons et mauvais tout')
ok(6*4==24 and 21<24 and 24-21==3 and F(21,4)+F(3,4)==6,'sept rubans et ficelle')
ok(68<72 and 72-68==4 and 120-68==52 and 48+4==52,'réserve distincte de consommation')

# Tous les calculs intermédiaires et égalités numériques des fichiers finaux.
def expr(tex):
    tex=re.sub(r'\\d?frac\s*(\{\d+\}|\d)\s*(\{\d+\}|\d)',lambda m:'('+m[1].strip('{}')+'/'+m[2].strip('{}')+')',tex)
    for a,b in [(r'\times','*'),(r'\div','/'),(r'\,',''),(r'\leq','<=')]:tex=tex.replace(a,b)
    return tex
for name in ['cours_296.txt','fiche_234.txt','exercices.txt']:
    txt=(D/name).read_text(encoding='utf8')
    for m in re.finditer(r'\$([^$\n]+)\$',txt):
        tex=expr(m[1])
        if not re.fullmatch(r'[\d\s()*/+=<>.\-]+',tex) or not re.search('[=<>]',tex):continue
        chunks=re.split('(<=|>=|=|<|>)',tex)
        if any(not x.strip() for x in chunks[::2]):continue
        for i in range(1,len(chunks),2):
            a,b=sympify(chunks[i-1]),sympify(chunks[i+1]);op=chunks[i]
            ok(bool({'=':a==b,'<':a<b,'>':a>b,'<=':a<=b,'>=':a>=b}[op]),f'{name} : {m[1]}')

spec=importlib.util.spec_from_file_location('fig295',D/'figures/figures.py')
fig=importlib.util.module_from_spec(spec);spec.loader.exec_module(fig)
ok(fig.collection24().count(r'\filldraw[')==24,'24 jetons de l’énoncé')
ok(fig.collection24(True).count(r'\filldraw[')==24,'24 jetons du corrigé')
ok(fig.collection24(True).count('fill=otGreenDark!22')==16,'16 jetons choisis en vert')
ok(fig.collection24(True).count('fill=otNavy!22')==8,'8 jetons restants')
for cle,attendu in [('cours',(3,2,5)),('bandes',(3,5,4)),('rubans',(7,3,4))]:
    ok(fig.REPETITIONS[cle]==attendu,f'données de répétition {cle}')
    nb,num,den=attendu
    code=fig.repetition(cle)
    ok(code.count(r'\fill[')==nb*num,f'parts dessinées répétition {cle}')
    if cle!='rubans':ok(fig.repetition(cle,True).count(r'\fill[')==nb*num,f'parts du total {cle}')
for n in [9,15]:
    ok(fig.demi(n,True).count(r'\fill[')==n,f'demi-unités dans la moitié de {n}')
    ok('otGreenDark' not in fig.demi(n),f'pas de moitié résolue dans énoncé {n}')
ok(fig.RECONSTITUTIONS=={'cours':(7,2,18,'L'),'cartes':(5,3,27,'cartes')},'parts connues et touts reconstitués')
for cle in ['cours','cartes']:
    n,k,known,u=fig.RECONSTITUTIONS[cle]
    ok(fig.retrouver(cle).count(r'\fill[')==k,f'parts connues dans {cle}')
    ok(f'${known//k*n}$' in fig.retrouver(cle,True),f'total reconstitué en figure {cle}')
ok(fig.cuve().count(r'\fill[')==7,'7 douzièmes présents dans la cuve')
ok(fig.quantite(5,3,40,corrige=True).count(r'\fill[')==3,'trois groupes parmi cinq dans le cours')
ok(fig.touts(True).count('{$9$}')==2 and fig.touts(True).count('{$12$}')==3,'parts du schéma des deux touts')
ok(fig.ficelle().count(r'\fill[')==21,'21 quarts sur la ficelle')
ok(F(48,52)==F(48,10)/F(52,10) and F(4,52)==F(4,10)/F(52,10),'barre du stock final : proportions48/4')
for nom in fig.FIGURES:
    if nom.endswith('_enonce'):
        ok('otGreenDark' not in fig.FIGURES[nom],f'aucune réponse verte dans {nom}')
    if nom.endswith('_corrige'):
        ok('otGreenDark' in fig.FIGURES[nom],f'réponses vertes dans {nom}')

txt=(D/'exercices.txt').read_text(encoding='utf8')
ids=set(map(int,re.findall(r'^Id: (\d+)$',txt,re.M)))
removed=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)))
meta=json.loads((D/'sauvegardes/295_source_initiale/source_en_ligne/meta.json').read_text(encoding='utf8'))
ok(len(ids)==10 and len(removed)==11 and not ids&removed,'dix gardés et onze retirés')
ok(ids|removed=={e['id'] for e in meta['exercices']},'identifiants source tous documentés')
for typ,num in [('Découverte',3),('Entraînement',3),('Problème',3),('Synthèse',1)]:ok(len(re.findall('^=== '+typ,txt,re.M))==num,f'répartition {typ}')
ok(len(re.findall('^::: attention',txt,re.M))>=20 and len(re.findall('^::: retenir',txt,re.M))==10,'erreurs fréquentes et « À retenir » par exercice')
ok(24//4*3==18 and 2000//5*2==800 and 5*5>24>4*5 and 36//2==18 and 16//2*3==24 and 72-72//3==48 and 8*3==24,'questions ajoutées le 16/11')
ok(90//3*2==60 and (90-60)//2==15 and 12//6*5==10 and 35//5*2==14 and 1000//8*3==375 and 27//3*2==18 and 120//2==60 and 120//4*3==90 and 120//3*2==80,'exemples ajoutés au cours')
qcount=0
for block in re.split(r'^===\s*$',txt,flags=re.M):
    if 'Id:' not in block:continue
    eno,steps=block.split('Étapes:\n');steps,sol=steps.split('Solution:\n')
    c=len(re.findall(r'^\d+\.',eno,re.M));qcount+=c
    ok(c==len(re.findall('^## Question',steps,re.M))==len(re.findall('^::: methode',steps,re.M))==len(re.findall('^::: resultat',steps,re.M)),f'chaque question corrigée : {c}')
ok(qcount==40,'40 questions')
for name in ['cours_296.txt','fiche_234.txt','exercices.txt']:
    s=(D/name).read_text(encoding='utf8')
    ok(not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f\ufffd]',s),f'UTF8 intact {name}')
    ok(not re.search(r'\$\d+\+\\dfrac(?:\{\d+\}|\d)(?:\{\d+\}|\d)\$ m',s),f'mesures mixtes parenthésées {name}')
for p in (D/'source_en_ligne').iterdir():
    if p.is_file():ok((D/'sauvegardes/295_source_initiale/source_en_ligne'/p.name).exists(),f'source inchangée {p.name}')
print(f'verif_295 : {N} contrôles exacts réussis (nombres, parts, longueurs, collections, structure et sources).')
