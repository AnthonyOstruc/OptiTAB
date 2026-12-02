# -*- coding: utf-8 -*-
"""Calculs exacts indépendants : toutes réponses, rangs, suites, arrondis et figures."""
from pathlib import Path
import re,json,importlib.util
from sympy import Rational as R,sympify,floor
D=Path(__file__).resolve().parent
N=0
def ok(c,m):
    global N
    assert c,m
    N+=1
def eq(a,b,m):ok(a==b,m)
def arrondi(v):return floor(v+R(1,2))

# Cours : les échanges, les quatre écritures et les neuf faits numériques.
eq(3+R(47,1000),R('3.047'),'mesure introductive')
for a,b,c,d in [(1,1,10,10),(1,1,100,100),(1,1,1000,1000),(1,10,10,100),(1,10,100,1000),(1,100,10,1000)]:eq(R(a,b),R(c,d),'échange de rangs')
faits=[(1,2,'0.5'),(1,4,'0.25'),(3,4,'0.75'),(3,2,'1.5'),(4,2,'2'),(5,2,'2.5'),(1,10,'0.1'),(1,100,'0.01'),(1,1000,'0.001')]
for a,b,c in faits:eq(R(a,b),R(c),f'fait numérique {a}/{b}')
for n,entier,reste,den in [('3.047',3,47,1000),('2.37',2,37,100),('0.608',0,608,1000),('6.045',6,45,1000),('4.207',4,207,1000)]:
    eq(R(n),entier+R(reste,den),f'entier et parts {n}')
    eq(R(n),R(entier*den+reste,den),f'fraction décimale {n}')
eq(R('3.047'),3+R(4,100)+R(7,1000),'décomposition cours')
eq(R('2.37'),2+R(3,10)+R(7,100),'décomposition centièmes')
eq(R('6.045'),6+R(4,100)+R(5,1000),'décomposition millièmes')
ok(R('5.4')==R('5.40')==R('5.400') and R('5.04')!=R('5.4'),'zéros finaux/position')
ok(R('3.047')!=R('3.47') and R('6.045')!=R('6.45'),'zéros intérieurs')
ok(R('4.8')>R('4.75'),'comparaison cours')
for pas,bas,haut in [('1','6','7'),('.1','6.2','6.3'),('.01','6.23','6.24')]:
    ok(R(bas)<R('6.238')<R(haut) and R(haut)-R(bas)==R(pas),f'encadrement cours {pas}')
ok(R('1.99')<R('1.995')<2,'intercalation cours')

# 3948 : représentation en centièmes, échanges et fractions usuelles.
ok(10*10==100 and R(1,10)==R(10,100) and R(1,100)==R(10,1000),'3948 Q1')
ok(143==100+43 and 43==4*10+3,'3948 Q2 cases')
eq(R(143,100),1+R(43,100),'3948 Q2 regroupement')
eq(R(143,100),R('1.43'),'3948 Q2 décimal')
for a,b,c in faits[:6]:eq(R(a,b),R(c),'3948 Q3 écritures usuelles')
eq(R(3,2),1+R(1,2),'3948 trois demis');eq(R(5,2),2+R(1,2),'3948 cinq demis')

# 3949 : les conversions dans tous les sens et les lectures par rangs.
ok(237==2*100+37 and 37==3*10+7,'3949 Q1 centièmes')
ok(6045==6*1000+45 and 45==4*10+5,'3949 Q2 millièmes')
ok(4207==4*1000+207 and 207==2*100+7,'3949 Q3 millièmes et rangs')
eq(R('4.207'),4+R(2,10)+R(7,1000),'3949 deuxième lecture')

# 3950 : chiffres de rangs et nombres de parts complètes, vérifiés par divisions.
n=12305
ok([n//1000%10,n//100%10,n//10%10,n%10]==[2,3,0,5],'3950 Q2 chiffres')
ok([n//1000,n//100,n//10,n]==[12,123,1230,12305],'3950 Q3 groupes complets')
ok(divmod(n,100)==(123,5),'3950 reste cinq millièmes')

# 3958 : cinq écritures mixtes, deux ordres, erreur de comparaison.
valeurs=[R('4.305'),R(43,10),R(4309,1000),R('4.35'),R('4.03')]
att=[R('4.03'),R('4.3'),R('4.305'),R('4.309'),R('4.35')]
ok(sorted(valeurs)==att and sorted(valeurs,reverse=True)==att[::-1],'3958 rangements')
ok(R('4.35')>R('4.305') and 35<305,'3958 contre-exemple Nino')
ok([30,300,305,309,350]==sorted([305,300,309,350,30]),'3958 comparaison des millièmes')

# 3954 : trois suites, avec franchissement d'une unité.
for depart,pas,att in [('2.9','.1',['3','3.1','3.2']),('.99','.01',['1','1.01','1.02']),('.999','.001',['1','1.001','1.002'])]:
    ok([R(depart)+i*R(pas) for i in [1,2,3]]==list(map(R,att)),f'3954 suite {pas}')
ok(R('.999')+R('.001')==1 and R('.1000')!=1,'3954 erreur du passage à1')

# 3960 : pas, lectures et placement D distinct du cours.
for debut,pas,k,val in [(600,100,2,800),(2300,10,7,2370),(4230,1,4,4234),(4230,1,8,4238)]:ok(debut+pas*k==val,'3960 point exact')
eq(R(800,1000),R(8,10),'3960 fraction A');eq(R(2370,1000),R(237,100),'3960 fraction B')
eq(R(4234,1000),R('4.234'),'3960 fraction C')
ok(8-4==4,'3960 quatre pas de CàD')

# 3965 : podium et sélection au-dessus du record.
performances={'Aya':R('3.205'),'Lou':R('3.25'),'Mia':R('3.209')}
ok(sorted(performances,key=performances.get,reverse=True)==['Lou','Mia','Aya'],'3965 podium')
ok([nom for nom,v in performances.items() if v>R('3.210')]==['Lou'],'3965 record')
ok({floor(v) for v in performances.values()}=={3},'3965 mêmes parties entières')

# 3966 : bornes consécutives et recherche exhaustive sous contraintes.
for bas,haut,pas in [('1','2','1'),('1.9','2','.1'),('1.99','2','.01')]:
    ok(R(bas)<R('1.996')<R(haut) and R(haut)-R(bas)==R(pas),f'3966 encadrement {pas}')
ok([n for n in range(1991,2000) if n%10%2==0]==[1992,1994,1996,1998],'3966 toutes masses admissibles')
ok(not list(range(1997,1997)),'3966 aucun millième intermédiaire')
ok(R('1.990')==R('1.99'),'3966 zéro ne change pas borne')

# 3968 : partie entière, arrondi et cas exactement à mi-chemin.
ok(floor(R('3.8'))==3 and arrondi(R('3.8'))==4,'3968 Q1')
for val,att in [('3.5',4),('9.499',9),('9.500',10),('9.501',10)]:eq(arrondi(R(val)),att,f'3968 arrondi de {val}')
ok(R('9.5')-9==10-R('9.5'),'milieu exact neuf et demi')
ok(R('9.500')<R('9.501') and arrondi(R('9.500'))==arrondi(R('9.501')),'3968 deux exacts pour un arrondi')
ok(R('9.501')!=10,'égalité intentionnellement refusée dans attention')

# 3967 : zooms, fraction, encadrement, partie entière, arrondi et intercalations.
eq(R('33.916'),R(33916,1000),'3967 fraction décimale')
eq(R('33.916'),33+R(916,1000),'3967 entier et fraction')
ok(R('33.91')<R('33.916')<R('33.92'),'3967 encadrement centième')
ok(floor(R('33.916'))==33 and arrondi(R('33.916'))==34,'3967 partie entière et arrondi')
ok(list(range(33917,33920))==[33917,33918,33919],'3967 tous millièmes intermédiaires')
ok(33910+8==33918 and 8-6==2,'3967 placement R')

# Contrôle de toutes les égalités/inégalités numériques des textes de réponse.
fraction=re.compile(r'\\frac(?:\{(\d+)\}|(\d))(?:\{(\d+)\}|(\d))')
def formule(t,source):
    t=t.replace(r'\,','').replace('{,}','.')
    t=fraction.sub(lambda m:'('+str(m[1] or m[2])+'/'+str(m[3] or m[4])+')',t)
    t=t.strip().replace(r'\times','*').replace(r'\div','/').replace('&','')
    if t=='9.501=10':return # citation explicitement réfutée, vérifiée ci-dessus
    if not re.fullmatch(r'[\d\s+*/()=<>.\-]+',t) or not re.search('[=<>]',t):return
    t=re.sub(r'(?<![\d.])0+(\d+)(?![\d.])',r'\1',t)
    parts=re.split(r'([=<>])',t)
    if any(not x.strip() for x in parts[::2]):return
    for i in range(1,len(parts),2):
        a,b=sympify(parts[i-1],rational=True),sympify(parts[i+1],rational=True);op=parts[i]
        ok(bool({'=':a==b,'<':a<b,'>':a>b}[op]),f'{source} {t}')
for name in ['cours_297.txt','fiche_235.txt','exercices.txt']:
    txt=(D/name).read_text(encoding='utf-8')
    if name=='exercices.txt':txt='\n'.join(b.split('Étapes:\n',1)[1] for b in re.split(r'^===\s*$',txt,flags=re.M) if 'Étapes:\n' in b)
    for mat in re.finditer(r'\$\$(.*?)\$\$|(?<!\$)\$(?!\$)(.*?)(?<!\$)\$(?!\$)',txt,re.S):formule(next(v for v in mat.groups() if v is not None),name)

# Figures : données indépendantes, chaque point, fenêtres, cellules et tableaux.
spec=importlib.util.spec_from_file_location('fig296',D/'figures/figures.py');fig=importlib.util.module_from_spec(spec);spec.loader.exec_module(fig)
# 01/12 : les figures de la transition texte → images (sans préfixe 296_) sont contrôlées par verif_transition_296.py.
ok(len([k for k in fig.FIGURES if k.startswith('296_')])==32,'32 figures (21 + 11 de la reprise des schémas)')
# Reprise des schémas : valeurs dessinées recalculées indépendamment.
for nom,v in [('296_q4_3949',5308),('296_q4_3950',7029)]:
    code=fig.FIGURES[nom];ch=f'{v:05d}'
    ok(all(f'{{${c}$}}' in code for c in ch[1:]),f'chiffres de {nom}')
for nom,attendus in [('296_q4_3958',['4{,}305','4{,}309','4{,}300']),('296_q4_3960',['4{,}235']),('296_q4_3967',['33{,}916','33{,}918','33{,}92']),
                     ('296_q4_3966',['1{,}996']),('296_q4_3968',['6{,}8','6{,}5']),('296_q4_3954',['1{,}998','1{,}999','2{,}000','2{,}001']),
                     ('296_q4_3965',['3{,}200<3{,}205']),('296_cours_zeros',['5{,}04','5{,}400','neq5{,}4'])]:
    for s in attendus:ok(s in fig.FIGURES[nom],f'{s} dans {nom}')
ok(4300<4305<4309 and 4300+5==4305 and 4230+5==4235 and 33916<33918<33920 and 1996//1000==1 and round(1996/1000)==2,'valeurs des nouvelles graduations')
ok(fig.FIGURES['296_q4_3948'].count('fill=otGreen!35')==77,'7 + 70 cases coloriées')
ok(all(k in fig.FIGURES for k in ['296_cours_comparer','296_ranger_corrige','296_podium_corrige','296_suite_corrige']),'figures ajoutées')
from fractions import Fraction as Q
ok(Q(7,10)>Q(7,100) and 5+Q(3,10)+Q(8,1000)==Q(5308,1000) and 7+Q(2,100)+Q(9,1000)==Q(7029,1000),'questions 4 : 3948 3949 3950')
ok(Q(4305,1000)<Q(4307,1000)<Q(4309,1000) and min(x for x in [Q(4030,1000),Q(43,10),Q(4305,1000),Q(4309,1000),Q(435,100)] if x>Q(43,10))==Q(4305,1000),'3958 Q3 Q4')
ok(Q(2001,1000)-Q(1,1000)==2 and 2-Q(1,1000)==Q(1999,1000) and Q(4230,1000)+5*Q(1,1000)==Q(4235,1000),'3954 Q4 et 3960 Q4')
ok(sorted([3205,3250,3209,3200],reverse=True)==[3250,3209,3205,3200],'3965 Q3 Q4')
ok(int(Q(1996,1000))==1 and round(Q(1996,1000))==2 and int(Q(68,10))==6 and round(Q(68,10))==7 and Q(33916,1000)<Q(33918,1000)<Q(3392,100),'3966 3968 3967 Q4')
ok(int(Q(4736,1000))==4 and Q(47,10)<Q(4736,1000)<Q(48,10) and Q(473,100)<Q(4736,1000)<Q(474,100) and Q(56,10)<Q(568,100)<Q(57,10),'exemples ajoutés au cours')
attendus={'cours':[(4230,1,10,{'A':4235})],
 'trois':[(600,100,4,{'A':800}),(2300,10,10,{'B':2370}),(4230,1,10,{'C':4234,'D':4238})],
 'etiquettes':[(1990,1,10,{'A':1992,'B':1994,'C':1996,'D':1998})],
 'parcours':[(33000,100,10,{}),(33900,10,10,{}),(33910,1,10,{'P':33916,'R':33918})]}
for cle,lignes in attendus.items():
    for (debut,pas,nb,points),(a,b,c,donnes,reponses) in zip(lignes,fig.DROITES[cle]):
        ok((a,b,c)==(debut,pas,nb),f'échelle {cle}')
        for lettre,valeur in points.items():
            ok(a+b*reponses[lettre]==valeur,f'point {cle}/{lettre}')
            ok(0<=reponses[lettre]<=c,f'point dans la fenêtre {cle}/{lettre}')
        for lettre,k in donnes.items():ok(lettre in reponses and reponses[lettre]==k,'donnée non déplacée au corrigé')
ok(fig.FIGURES['296_grille_enonce'].count('rectangle')==200,'deux unités de cent cases')
ok(fig.FIGURES['296_grille_enonce'].count('fill=otGreen!35')==0,'grille énoncé vierge')
ok(fig.FIGURES['296_grille_corrige'].count('fill=otGreen!35')==143,'143cases vertes')
ok(fig.FIGURES['296_cours_parts'].count('rectangle')==30,'trois zooms de dixcases')
for n in [3047,6045,12305]:
    code=fig.tableau(fig.F(n,1000));chiffres=f'{n:05d}'
    for i,ch in enumerate(chiffres):
        if i==0 and ch=='0':continue
        ok(rf'{{${ch}$}}' in code,f'chiffre dans tableau {n}/{i}')
for nom,code in fig.FIGURES.items():
    if nom.endswith('_enonce'):ok('otGreenDark' not in code and 'otGreen!35' not in code,f'énoncé sans réponses vertes {nom}')
    if nom.endswith('_corrige'):ok('otGreenDark' in code or 'otGreen!35' in code,f'corrigé vert {nom}')
ok('arrondi' not in fig.FIGURES['296_arrondi_enonce'].lower(),'énoncé arrondi sans résultat')
ok('33{,}916' not in fig.FIGURES['296_parcours_enonce'],'lecture P non donnée')
ok('4{,}234' not in fig.FIGURES['296_graduations_enonce'],'lecture C non donnée')
ok('A=' not in fig.FIGURES['296_etiquettes_enonce'],'aucun candidat donné énoncé étiquettes')

# Identifiants, correction de chaque question et source inchangée.
txt=(D/'exercices.txt').read_text(encoding='utf-8');blocks=[b for b in re.split(r'^===\s*$',txt,flags=re.M) if 'Id:' in b]
ids=set(map(int,re.findall(r'^Id: (\d+)$',txt,re.M)));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf-8'),re.M)))
meta=json.loads((D/'sauvegardes/296_source_initiale/meta.json').read_text(encoding='utf-8'))
ok(len(ids)==len(blocks)==10 and not ids&ret,'10identifiants uniques')
ok(ids|ret=={e['id'] for e in meta['exercices']},'21identifiants documentés')
total=0
for b in blocks:
    eno,cor=b.split('Étapes:\n');nq=len(re.findall(r'^\d+\.',eno,re.M));total+=nq
    ok(nq==len(re.findall(r'^## Question ',cor,re.M)),'chaque question corrigée')
    ok(nq==len(re.findall(r'^::: methode',cor,re.M))==len(re.findall(r'^::: resultat',cor,re.M)),'méthode/résultat parquestion')
    ok('::: attention' in cor and '::: retenir' in cor,'erreur fréquente et À retenir par exercice')
ok(total==40,'40 questions')
correspondance=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
for rubrique,items in correspondance.items():
    for eid,positions in items.items():
        if rubrique=='cours':texte=(D/'cours_297.txt').read_text(encoding='utf-8')
        elif rubrique=='fiches':texte=(D/'fiche_235.txt').read_text(encoding='utf-8')
        else:texte=next(b for b in blocks if re.search(r'^Id: '+eid+r'$',b,re.M))
        ok(set(map(int,positions))==set(map(int,re.findall(r'\[IMAGE_(\d+)\]',texte))),f'appels images cohérents {rubrique}/{eid}')
for name in ['cours_297.txt','fiche_235.txt','exercices.txt']:
    txt=(D/name).read_text(encoding='utf-8')
    ok(txt.count('**')%2==0,f'gras fermés {name}')
    ok(not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f\ufffd]',txt),f'UTF8 propre {name}')
for p in (D/'source_en_ligne').iterdir():
    if p.is_file():ok((D/'sauvegardes/296_source_initiale'/p.name).exists(),f'source intacte {p.name}')
print(f'verif_296 : {N} contrôles exacts réussis ; 40 questions, 32 figures.')
