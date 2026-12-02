# -*- coding: utf-8 -*-
"""Contrôles exacts indépendants : 25 questions, exemples, figures et portée CM2."""
from pathlib import Path
import re,json,importlib.util
from sympy import Rational as R,sympify,ilcm
D=Path(__file__).resolve().parent
N=0
def ok(c,m):
    global N
    assert c,m
    N+=1
def egal(a,b,m):ok(a==b,m)

# Cours et fiche : changements de partage et exemples.
for a,b,c,d in [(2,3,4,6),(3,4,9,12),(10,15,2,3),(2,3,8,12),(3,4,9,12),(1,4,2,8),(6,8,3,4)]:egal(R(a,b),R(c,d),f'cours égalité {a}/{b}={c}/{d}')
ok(R(4,10)<R(7,10) and R(3,4)>R(3,6),'comparaisons directes cours')
ok(R(7,8)<1<R(9,8),'repère1 cours')
ok(R(2,3)<R(3,4),'comparaison douzièmes cours')
egal(R(2,10)+R(3,10),R(5,10),'somme cours')
egal(R(9,10)-R(4,10),R(5,10),'différence cours')
egal(R(1,4)+R(3,8),R(5,8),'somme après conversion cours')
egal(R(7,8)-R(1,4),R(5,8),'différence après conversion cours')

# 3909 : même quantité, case dénominateur et erreur réfutée.
egal(R(3,4),R(6,8),'3909 Q1')
ok(4*2==8 and 3*2==6,'3909 nombre de nouvelles parts')
egal(R(15,20),R(3,4),'3909 Q2 case20')
ok(3*5==15 and 4*5==20,'3909 Q2 découpage5')
ok(R(3,4)<1<R(6,4) and R(6,4)==2*R(3,4),'3909 Q3 erreur doublement')

# 3906 et3907 : mêmes parts / même nombre de parts ; interprétation.
ok(R(3,8)<R(5,8),'3906 Q1')
egal(R(5,8)-R(3,8),R(2,8),'3906 Q2 différence')
egal(R(2,8),R(1,4),'3906 Q2 regroupement')
ok(R(1,5)>R(1,8) and R(3,5)>R(3,8),'3907 Q1')
ok(R(1,6)==2*R(1,12) and R(7,6)>1>R(7,12),'3907 Q2')

# 3910 : partages communs20 et60, toutes les transformations.
for a,b,c,d in [(7,4,35,20),(17,10,34,20),(13,15,52,60),(17,20,51,60)]:egal(R(a,b),R(c,d),f'3910 transformation {a}/{b}')
ok(4*5==20 and 7*5==35 and 10*2==20 and 17*2==34,'3910 Q1 tables')
ok(R(7,4)>R(17,10) and 35>34,'3910 Q1 résultat')
ok(15*4==60 and 13*4==52 and 20*3==60 and 17*3==51,'3910 Q2 tables')
ok(R(13,15)>R(17,20) and 52>51,'3910 Q2 résultat')

# 3912 : somme, différence et erreur de dénominateur.
egal(R(3,8)+R(2,8),R(5,8),'3912 Q1')
egal(R(11,8)-R(7,8),R(4,8),'3912 Q2')
egal(R(4,8),R(1,2),'3912 Q2 moitié')
egal(R(1,4)+R(1,4),R(2,4),'3912 Q3 correction')
ok(R(2,4)==R(1,2) and R(2,4)!=R(2,8),'3912 erreur réfutée')

# 3919 : opérations compatibles, y compris fraction>1 et quarantièmes.
egal(R(3,2),R(12,8),'3919 Q1 changement')
egal(R(3,2)+R(7,8),R(19,8),'3919 Q1 somme')
egal(R(19,8),2+R(3,8),'3919 Q1 entier et reste')
egal(R(5,6),R(10,12),'3919 Q2 changement')
egal(R(5,6)-R(1,12),R(9,12),'3919 Q2 différence')
egal(R(9,12),R(3,4),'3919 Q2 regroupement')
egal(R(1,8),R(5,40),'3919 Q3 changement')
egal(R(11,40)-R(1,8),R(6,40),'3919 Q3 différence')

# 3921 : interpréter deux coupes successives et contrôler la conservation.
egal(R(7,8)-R(1,4),R(5,8),'3921 Q1 reste')
ok(R(5,8)>R(1,2),'3921 Q2 coupe possible')
egal(R(5,8)-R(1,2),R(1,8),'3921 Q2 nouveau reste')
egal(R(1,4)+R(1,2)+R(1,8),R(7,8),'3921 contrôle total')

# 3922 : choix gourde1litre ; manque et excédent, sans changer le tout.
ok(R(11,12)<1<R(7,6),'3922 Q1 choixA')
egal(1-R(11,12),R(1,12),'3922 Q2 manque')
egal(R(7,6)-1,R(1,6),'3922 Q3 excédent')

# 3924 : classement et admissibilité au seuil2/3.
for a,b,c,d in [(3,5,12,20),(7,10,14,20),(3,4,15,20),(3,5,18,30),(2,3,20,30),(7,10,21,30),(3,4,9,12),(2,3,8,12)]:egal(R(a,b),R(c,d),f'3924 changement {a}/{b}->{c}/{d}')
ok(R(3,5)<R(7,10)<R(3,4),'3924 Q1 classement')
ok(R(3,5)<R(2,3)<R(7,10) and R(3,4)>R(2,3),'3924 Q2 candidats')
ok([nom for nom,v in [('Ana',R(3,5)),('Bilal',R(7,10)),('Chloé',R(3,4))] if v>=R(2,3)]==['Bilal','Chloé'],'3924 Q2 interprétation seuil')

# 3926 : longueurs exprimées en km, total et comparaison finale.
egal(R(1,2),R(4,8),'3926 Q1 transformation')
egal(R(3,8)+R(1,2),R(7,8),'3926 Q1 parcouru')
egal(R(5,4),R(10,8),'3926 Q2 transformation')
egal(R(5,4)-R(7,8),R(3,8),'3926 Q2 reste')
egal(R(7,8)+R(3,8),R(5,4),'3926 Q2 vérification')
egal(R(7,8),R(21,24),'3926 Q3 transformation1')
egal(R(11,12),R(22,24),'3926 Q3 transformation2')
ok(R(7,8)<R(11,12),'3926 Q3 seconde classe devant')

# Toutes les paires de dénominateurs utilisées dans les opérations et comparaisons.
for a,b in [(8,8),(4,4),(2,8),(6,12),(40,8),(8,4),(8,2),(12,1),(6,1),(4,8)]:
    ok(max(a,b)%min(a,b)==0 and (min(a,b)==1 or max(a,b)//min(a,b)<=10),f'opération CM2 relation tables ou unité entière {a}/{b}')
for a,b in [(4,10),(15,20),(5,10),(5,4),(10,4),(5,3),(10,3),(4,3),(8,12)]:
    ok(ilcm(a,b)<=60,f'comparaison partage commun≤60 {a}/{b}')

# Relecture exacte des égalités et inégalités numériques réellement écrites.
fraction=re.compile(r'\\frac(?:\{(\d+)\}|(\d))(?:\{(\d+)\}|(\d))')
def formule(t,source):
    t=fraction.sub(lambda m:'('+str(m[1] or m[2])+'/'+str(m[3] or m[4])+')',t)
    t=t.strip().replace(r'\times','*').replace(r'\div','/').replace(r'\,','').replace('&','')
    if not re.fullmatch(r'[\d\s+*/()=<>.\-]+',t) or not re.search('[=<>]',t):return
    parts=re.split(r'([=<>])',t)
    if any(not x.strip() for x in parts[::2]):return
    for i in range(1,len(parts),2):
        a,b=sympify(parts[i-1]),sympify(parts[i+1]);op=parts[i]
        ok(bool({'=':a==b,'<':a<b,'>':a>b}[op]),f'{source} {t}')
for name in ['cours_295.txt','fiche_233.txt','exercices.txt']:
    txt=(D/name).read_text(encoding='utf-8')
    if name=='exercices.txt':txt='\n'.join(b.split('Étapes:\n',1)[1] for b in re.split(r'^===\s*$',txt,flags=re.M) if 'Étapes:\n' in b)
    for mat in re.finditer(r'\$\$(.*?)\$\$|(?<!\$)\$(?!\$)(.*?)(?<!\$)\$(?!\$)',txt,re.S):formule(next(v for v in mat.groups() if v is not None),name)

# Figures : valeurs indépendantes, quantités dessinées, unité, absence de réponses.
spec=importlib.util.spec_from_file_location('fig294',D/'figures/figures.py');fig=importlib.util.module_from_spec(spec);spec.loader.exec_module(fig)
attendus={
'cours_egalite':(1,[(2,3),(4,6)]),'cours_numerateur':(1,[(3,4),(3,6)]),'cours_commun':(1,[(8,12),(9,12)]),'cours_somme':(1,[(2,8),(3,8),(5,8)]),
'egalite_enonce':(1,[(3,4),(None,8)]),'egalite_corrige':(1,[(3,4),(6,8)]),
'huitiemes_enonce':(1,[(None,8),(None,8)]),'huitiemes_corrige':(1,[(3,8),(5,8)]),
'numerateur_enonce':(1,[(None,5),(None,8)]),'numerateur_corrige':(1,[(3,5),(3,8)]),
'quarts_enonce':(1,[(None,4)]),'quarts_corrige':(1,[(2,4)]),
'depasse_enonce':(3,[(None,8)]),'depasse_corrige':(3,[(19,8)]),
'ruban_enonce':(1,[(7,8)]),'ruban_corrige':(1,[(7,8),(2,8),(5,8)]),
'gourde_enonce':(2,[(None,12),(None,6)]),'gourde_corrige':(2,[(11,12),(7,6)]),
'lecture_enonce':(1,[(None,5),(None,10),(None,4)]),'lecture_corrige':(1,[(12,20),(14,20),(15,20)]),
'promenade_enonce':(2,[(None,8)]),'promenade_corrige':(2,[(10,8),(7,8),(3,8)])}
# 01/12 : les figures de la transition texte → images (sans préfixe 294_) sont contrôlées par verif_transition_294.py.
ok(len([k for k in fig.FIGURES if k.startswith('294_')])==len(attendus)+2+10==34,'34 figures attendues (24 + 10 de la reprise des schémas)')
from fractions import Fraction as _F
nouv={'cours_bouteille':(1,[(6,8),(1,8),(5,8)]),'q4_3909':(1,[(3,4),(9,12),(30,40)]),'q4_3906':(1,[(1,8),(3,8),(5,8),(8,8)]),
 'q4_3907':(1,[(15,20),(12,20)]),'q4_3912':(1,[(8,8),(3,8),(5,8)]),'q4_3919':(2,[(1,3),(2,6),(7,6)]),'q4_3921':(1,[(7,8),(6,8),(1,8)]),
 'q4_gourde_3922':(2,[(14,12),(1,12),(13,12)]),'q4_3924':(1,[(16,20),(15,20)]),'q4_promenade_3926':(2,[(15,12),(11,12),(4,12)])}
ok(_F(6,8)-_F(1,8)==_F(5,8) and _F(9,12)==_F(30,40)==_F(3,4) and _F(1)-_F(3,8)==_F(5,8) and _F(2,6)+_F(5,6)==_F(7,6),'calculs des nouvelles figures (1)')
ok(_F(7,8)-_F(6,8)==_F(1,8) and _F(14,12)-_F(1,12)==_F(13,12) and _F(16,20)>_F(15,20) and _F(15,12)-_F(11,12)==_F(4,12)==_F(1,3),'calculs des nouvelles figures (2)')
ok(_F(15,20)==_F(3,4) and _F(12,20)==_F(3,5) and _F(8,10)==_F(16,20),'calculs des nouvelles figures (3)')
for k,(u,lig) in nouv.items():
    s=fig.NOUVELLES['294_'+k]
    ok(s[0]==u and [(n,d) for n,d,_ in s[1]]==lig,f'données de la figure {k}')
    code=fig.FIGURES['294_'+k]
    for r,(n,d) in enumerate(lig):
        ok(n<=u*d,f'quantité dans la fenêtre {k}/{r}')
from fractions import Fraction as Q
ok('294_cours_droite' in fig.FIGURES and '294_partage_corrige' in fig.FIGURES,'deux demi-droites ajoutées')
ok(fig.REPERES['294_lecture_corrige'][0][0]==Q(2,3),'seuil deux tiers dessiné')
# Ajouts de la refonte du 16/11
ok(Q(3,4)==Q(9,12)==Q(30,40),'3909 Q4')
ok(1-Q(5,8)==Q(3,8) and sorted([Q(3,8),Q(5,8),Q(1,8),Q(8,8)])==[Q(1,8),Q(3,8),Q(5,8),1],'3906 Q3 Q4')
ok(Q(2,9)<Q(2,5)<Q(2,3) and 1-Q(3,4)<1-Q(3,5) and Q(1,4)==Q(5,20) and Q(2,5)==Q(8,20),'3907 Q3 Q4')
ok(Q(5,6)==Q(15,18) and Q(7,9)==Q(14,18) and Q(5,6)>Q(7,9),'3910 Q3')
ok(Q(17,10)<Q(7,4)<2 and Q(13,15)==Q(52,60) and Q(17,20)==Q(51,60),'3910 Q4 et soixantièmes')
ok(1-Q(3,8)==Q(5,8) and Q(3,8)+Q(5,8)==1,'3912 Q4')
ok(Q(1,3)+Q(5,6)==Q(7,6)==1+Q(1,6) and Q(11,40)-Q(1,8)==Q(6,40),'3919 Q4')
ok(Q(7,8)/Q(1,8)==7 and Q(7,8)-Q(3,4)==Q(1,8) and Q(5,8)-Q(1,2)==Q(1,8),'3921 Q3 Q4')
ok(Q(7,6)-(1-Q(11,12))==Q(13,12) and Q(7,6)-1==Q(1,6),'3922 Q4')
ok(1-Q(3,5)==Q(2,5)==Q(8,20) and Q(7,10)+Q(1,10)==Q(16,20)>Q(3,4),'3924 Q3 Q4')
ok(Q(3,5)<Q(2,3)<Q(7,10) and Q(2,3)<Q(3,4),'3924 seuil')
ok(Q(5,4)-Q(11,12)==Q(4,12)==Q(1,3) and Q(7,8)==Q(21,24) and Q(11,12)==Q(22,24),'3926 Q4')
ok(Q(3,4)-Q(1,8)==Q(5,8) and Q(2,3)<Q(5,6) and Q(1,4)+Q(1,2)==Q(3,4),'cours : problèmes')
ok(Q(1,6)+Q(2,3)==Q(5,6) and Q(9,10)-Q(2,5)==Q(1,2) and Q(6,8)==Q(3,4) and Q(10,15)==Q(2,3),'cours : calculs ajoutés')
ok(Q(3,4)==Q(15,20) and Q(12,18)==Q(2,3) and Q(3,8)<Q(1,2)<Q(4,7) and Q(4,5)>Q(4,7) and Q(6,7)<1<Q(9,8),'cours : comparaisons ajoutées')
for key,(u,rows) in attendus.items():
    nom='294_'+key;units,lignes,corr=fig.SPECS[nom];code=fig.FIGURES[nom]
    ok(units==u and [(n,d) for n,d,t in lignes]==rows,f'données de {nom}')
    ok(code.count(r'\fill[')==sum(d*u for n,d in rows),f'nombre de cellules de {nom}')
    ok(code.count(r'\node[anchor=north,text=otMuted]')==len(rows)*(u+1)+1,f'graduation unités {nom}')
    for n,d in rows:ok(n is None or 0<=n<=d*u,f'fraction dans la fenêtre {nom}')
    couleur='otGreen!35' if corr else 'otNavy!22'
    ok(code.count(r'\fill['+couleur+']')==sum(n or 0 for n,d in rows),f'quantités coloriées {nom}')
    if key.endswith('_enonce'):
        ok('otGreenDark' not in code,'aucune réponse verte énoncé')
        if key not in ['egalite_enonce','ruban_enonce']:ok(all(n is None for n,d in rows),'support vierge ne donne pas le résultat')
    if key.endswith('_corrige'):ok('otGreenDark' in code,'corrigé vert')

# Structure et traçabilité des anciens identifiants.
txt=(D/'exercices.txt').read_text(encoding='utf-8');blocks=[b for b in re.split(r'^===\s*$',txt,flags=re.M) if 'Id:' in b]
ids=set(map(int,re.findall(r'^Id: (\d+)$',txt,re.M)));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf-8'),re.M)))
meta=json.loads((D/'sauvegardes/294_source_initiale/meta.json').read_text(encoding='utf-8'))
ok(len(ids)==len(blocks)==10 and not ids&ret,'10 identifiants uniques, sans conflit')
ok(ids|ret=={e['id'] for e in meta['exercices']},'21 anciens identifiants documentés')
total=0
for b in blocks:
    eno,cor=b.split('Étapes:\n');nq=len(re.findall(r'^\d+\.',eno,re.M));total+=nq
    ok(nq==len(re.findall(r'^## Question ',cor,re.M)),'chaque question corrigée')
    ok(nq==len(re.findall(r'^::: methode',cor,re.M))==len(re.findall(r'^::: resultat',cor,re.M)),'méthode et résultat par question')
    ok('::: attention' in cor and '::: retenir' in cor,'erreur fréquente et « À retenir » par exercice')
ok(total==40,'40 questions')
for name in ['cours_295.txt','fiche_233.txt','exercices.txt']:
    txt=(D/name).read_text(encoding='utf-8')
    ok(txt.count('**')%2==0,f'gras fermés {name}')
    ok(not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f\ufffd]',txt),f'UTF8 propre {name}')
for p in (D/'source_en_ligne').iterdir():
    if p.is_file():ok((D/'sauvegardes/294_source_initiale'/p.name).exists(),f'source intacte {p.name}')
print(f'verif_294 : {N} contrôles exacts réussis ; 40 questions, 24 figures.')
