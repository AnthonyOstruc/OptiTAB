# -*- coding: utf-8 -*-
"""Calculs exacts, algorithmes par rangs, figures et recherche exhaustive de297."""
from pathlib import Path
import importlib.util,json,re
from sympy import sympify
D=Path(__file__).resolve().parent;N=0
def ok(c,m):
    global N
    assert bool(c),m
    N+=1
def eq(a,b,m):ok(a==b,m)
def addition(a,b):
    c=0;out=[];carries={};power=0
    while a or b or c:
        s=a%10+b%10+c
        out.append(s%10);c=s//10
        if c:carries[power+1]=c
        a//=10;b//=10;power+=1
    return list(reversed(out)),carries
def exchanges(a,b):
    top=list(map(int,str(a)));bottom=list(map(int,str(b).zfill(len(top))))
    for i in range(len(top)-1,-1,-1):
        if top[i]<bottom[i]:
            j=i-1
            while top[j]==0:j-=1
            top[j]-=1
            for k in range(j+1,i):top[k]=9
            top[i]+=10
    result=[x-y for x,y in zip(top,bottom)]
    return top,result
def times_digit(a,b):
    out=[];c=0;carries={};p=0
    while a:
        x=(a%10)*b+c;out.append(x%10);c=x//10
        if c:carries[p+1]=c
        a//=10;p+=1
    if c:out.extend(reversed(list(map(int,str(c)))))
    return int(''.join(map(str,reversed(out)))),carries

# Algorithmes indépendants, colonne par colonne.
for a,b,total,c in [(1548,276,1824,{1:1,2:1}),(38476,7859,46335,{1:1,2:1,3:1,4:1})]:
    ds,cs=addition(a,b)
    eq(int(''.join(map(str,ds))),total,'addition posée')
    eq(cs,c,'retenues et rangs de l’addition')
    eq(a+b,total,'somme exacte')
for a,b,diff,top in [(6402,1785,4617,[5,13,9,12]),(70200,2460,67740,[6,9,11,10,0])]:
    vals,ds=exchanges(a,b)
    eq(vals,top,'échanges à travers les zéros')
    eq(sum(v*10**(len(top)-1-i) for i,v in enumerate(vals)),a,'valeur conservée après échanges')
    ok(all(0<=x<=9 for x in ds),'chiffres après retrait dans chaque rang')
    eq(int(''.join(map(str,ds))),diff,'résultat par colonnes')
    eq(a-b,diff,'différence exacte');eq(diff+b,a,'contrôle inverse')
for a,b,p1,p2,total in [(286,34,1144,8580,9724),(407,26,2442,8140,10582)]:
    eq(a*(b%10),p1,'premier produit partiel')
    eq(a*(b//10)*10,p2,'second produit partiel et rang des dizaines')
    eq(p1+p2,total,'somme des produits partiels');eq(a*b,total,'produit exact')
    eq(times_digit(a,b%10)[0],p1,'algorithme multiplication par un chiffre')
    eq(times_digit(a,b//10)[0]*10,p2,'algorithme multiplication par les dizaines')
eq(times_digit(407,6),(2442,{1:4,3:2}),'retenue4 au rang des dizaines, résultat final24 centaines')
eq(times_digit(407,2),(814,{1:1}),'retenue1 au rang des dizaines')
eq(times_digit(286,4),(1144,{1:2,2:3,3:1}),'retenues du produit du cours')

for calc,answer in [(3*24,72),(72-19,53),(38+47+62,147),(4*23*25,2300),
 (16*103,1648),(346+29,375),(725-98,627),(600*70,42000),
 ((18+12)*(11-7),120),(40-(2*(9-3)),28),(3*(5+2),21),(3*5+2,17),
 (38500+7900,46400),(46335-7859,38476),(400*26,10400),(7*26,182),
 (457+8,465),(457+19,476),(623-18,605),(623-99,524),(178+42+22+58,300),
 (4*37*25,3700),(18*102,1836),(700*800,560000),(60*3000,180000),
 (6*(14+8),132),((25+15)*(9-6),120),(50-(3*(12-5)),29),(3*(7+9),48),((3*7)+9,30),
 (2840+875,3715),(3715-1250,2465),(2465+1250-875,2840),
 (128*3,384),(128+384,512),(384-128,256),(128+3,131),
 (3*24+6,78),(80-78,2),(72*7,504),(420+504,924),(1000-924,76),((420+72)*(4+3),3444)]:eq(calc,answer,'réponse ou intermédiaire')
for n,d in [(75,150),(600,1200),(60,120)]:eq(n*2,d,'double et moitié')
eq([25*k for k in range(1,5)],[25,50,75,100],'multiples de25')
eq([(a,60//a) for a in range(1,61) if 60%a==0 and a<=60//a],[(1,60),(2,30),(3,20),(4,15),(5,12),(6,10)],'toutes les paires de facteurs de60')
ok(8+7==15 and 10==7+3 and 7*6==42 and 9*6==54,'égalités à trou')

# Recherche exhaustive indépendante : aucun cas oublié, chaque coût calculé.
combos=[(a,b) for a in range(6) for b in range(10) if 10*a+6*b==54]
eq(combos,[(0,9),(3,4)],'commandes possibles')
eq([(a,b,18*a+12*b) for a,b in combos],[(0,9,108),(3,4,102)],'coût de chaque possibilité')
eq(min((18*a+12*b,a,b) for a,b in combos),(102,3,4),'minimum justifié')
eq([54-10*a for a in range(6)],[54,44,34,24,14,4],'restes du tableau')
ok(5*10<=54<6*10,'borne de recherche')
for rem,lo,hi in [(44,42,48),(34,30,36),(14,12,18),(4,0,6)]:ok(lo<rem<hi and hi-lo==6,'cas impossibles entre deux multiples de6')

# Relire les égalités simples, y compris celles des chaînes alignées.
def controle(tex,source):
    tex=tex.replace(r'\,','').replace(r'\times','*').replace(r'\div','/').replace(r'\leq','<=')
    tex=tex.replace('&','').replace(r'\quad','')
    if not re.fullmatch(r'[\d\s()+*/=<>.\-]+',tex) or not re.search('[=<>]',tex):return
    chunks=re.split('(<=|>=|=|<|>)',tex)
    if any(not x.strip() for x in chunks[::2]):return
    for i in range(1,len(chunks),2):
        a,b=sympify(chunks[i-1]),sympify(chunks[i+1]);op=chunks[i]
        ok({'=':a==b,'<':a<b,'>':a>b,'<=':a<=b,'>=':a>=b}[op],f'{source} : {tex}')
for name in ['cours_298.txt','fiche_236.txt','exercices.txt']:
    txt=(D/name).read_text(encoding='utf8')
    for m in re.finditer(r'\$\$(.*?)\$\$|(?<!\$)\$(?!\$)(.*?)(?<!\$)\$(?!\$)',txt,re.S):
        tex=next(x for x in m.groups() if x is not None)
        if r'\begin{aligned}' in tex:
            tex=tex.replace(r'\begin{aligned}','').replace(r'\end{aligned}','');lhs=None
            for line in tex.split(r'\\'):
                line=line.strip()
                if line.startswith('&='):line=lhs+line[1:]
                elif '=' in line:lhs=line.split('=')[0].replace('&','')
                controle(line,name)
        else:controle(tex,name)

spec=importlib.util.spec_from_file_location('fig297',D/'figures/figures.py')
fig=importlib.util.module_from_spec(spec);spec.loader.exec_module(fig)
eq(fig.ADDITIONS,{'cours':(1548,276,1824,{1:1,2:1}),'affiches':(38476,7859,46335,{1:1,2:1,3:1,4:1}),'q3969':(46335,9665,56000,{1:1,2:1,3:1,4:1}),'q3970':(67740,2260,70000,{2:1,3:1,4:1})},'chiffres et retenues des figures de somme')
def _retenues(a,b):
    r={};c=0;k=0
    while a or b or c:
        s=a%10+b%10+c;c=s//10
        if c:r[k+1]=c
        a//=10;b//=10;k+=1
    return r
for _k,(_a,_b,_s,_r) in fig.ADDITIONS.items():
    eq((_a+_b,_retenues(_a,_b)),(_s,_r),f'somme et retenues recalculées {_k}')
eq((407*26-407,407*25,25*48,3*(7+9),2840-125,384-64,1800//10,1200//6,420+72*7,(420+72)*7,40-2*(9-3),286*34),(10175,10175,1200,48,2715,320,180,200,924,3444,28,9724),'valeurs des nouvelles figures')
eq(fig.SOUSTRACTIONS,{'cours':(6402,1785,4617,[5,13,9,12]),'etiquettes':(70200,2460,67740,[6,9,11,10,0])},'rangs et échanges des figures de différence')
eq(fig.PRODUITS,{'cours':(286,34,1144,8580,9724),'etiquettes':(407,26,2442,8140,10582)},'chiffres de tous les produits posés')
for nom,code in fig.FIGURES.items():
    ok(not re.search(r'\$[+-],',code),f'pas de virgule parasite après un signe {nom}')
    if nom.endswith('_enonce'):ok('otGreenDark' not in code,f'support sans réponse verte {nom}')
    if nom.endswith('_corrige'):ok('otGreenDark' in code,f'corrigé vert {nom}')
ok(all(f'${n}$' in fig.arbre(True) for n in [7,21,29]),'valeurs exactes des nœuds de l’arbre')
ok(fig.photos().count('rectangle')==4,'une barre pour Sam et trois pour Léa')
ok(fig.photos(True).count('{$128$}')==4,'quatre groupes de128 dans les photos')
ok('Stock initial : $2\\,465$' in fig.FIGURES['297_bibliotheque_corrige'],'stock initial sur le schéma')

txt=(D/'exercices.txt').read_text(encoding='utf8')
ids=set(map(int,re.findall(r'^Id: (\d+)$',txt,re.M)))
removed=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)))
m=json.loads((D/'sauvegardes/297_source_initiale/source_en_ligne/meta.json').read_text(encoding='utf8'))
ok(len(ids)==10 and len(removed)==11 and not ids&removed,'10 gardés et11 retirés')
eq(ids|removed,{e['id'] for e in m['exercices']},'identifiants tous documentés')
for typ,n in [('Découverte',3),('Entraînement',3),('Problème',3),('Synthèse',1)]:eq(len(re.findall('^=== '+typ,txt,re.M)),n,'progression '+typ)
ok(len(re.findall('^::: attention',txt,re.M))>=20 and len(re.findall('^::: retenir',txt,re.M))==10,'erreurs fréquentes et À retenir par exercice')
ok(46335+9665==56000 and 67740+2260==70000 and 407*25==10582-407==10175 and 25*48==1200 and 2840-125==2715 and 384-64==320 and 1800//10==180 and 1200//6==200,'questions ajoutées le 16/11')
ok(2365+748+1090==4203 and 684-279==405 and 5000-1236==3764 and 34*200+34*80+34*6==9724 and 27*6+180==342 and 48*5==240 and 36*50==1800 and 44*25==1100 and 500*40==20000 and 5*(12+8)==100 and 5*12+8==68,'exemples ajoutés au cours')
totalq=0
for b in re.split(r'^===\s*$',txt,flags=re.M):
    if 'Id:' not in b:continue
    eno,steps=b.split('Étapes:\n');steps,sol=steps.split('Solution:\n')
    n=len(re.findall(r'^\d+\.',eno,re.M));totalq+=n
    ok(n==len(re.findall('^## Question',steps,re.M))==len(re.findall('^::: methode',steps,re.M))==len(re.findall('^::: resultat',steps,re.M)),'chaque question a méthode, étapes et résultat')
eq(totalq,41,'41 questions')
for name in ['cours_298.txt','fiche_236.txt','exercices.txt']:
    ok(not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f\ufffd]',(D/name).read_text(encoding='utf8')),'texte intact '+name)
    ok('$ €' not in (D/name).read_text(encoding='utf8'),'montants et devise inséparables '+name)
for p in (D/'source_en_ligne').iterdir():
    if p.is_file():ok((D/'sauvegardes/297_source_initiale/source_en_ligne'/p.name).exists(),'source préservée '+p.name)
print(f'verif_297 : {N} contrôles exacts réussis ; opérations, rangs, algorithmes, figures, recherche et structure.')
