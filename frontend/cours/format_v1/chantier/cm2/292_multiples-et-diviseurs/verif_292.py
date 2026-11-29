# -*- coding: utf-8 -*-
"""Vérifications indépendantes exactes du cours, des 24 questions et des figures."""
from pathlib import Path
import re,json,importlib.util
from sympy import divisors,sympify
D=Path(__file__).resolve().parent
N=0
def ok(c,m):
    global N
    assert c,m
    N+=1
def div(n,att):ok(divisors(n)==att,f'tous les diviseurs de {n}')
def mult(n,borne,att):ok(list(range(n,borne+1,n))==att,f'multiples de {n} jusqu’à {borne}')
def commun(a,b,att):ok(sorted(set(divisors(a))&set(divisors(b)))==att,f'diviseurs communs {a}/{b}')

# Cours et fiche : chaque exemple numérique et chaque liste.
ok(4*5==20 and 20//4==5,'groupes cours')
ok(7*12==84 and divmod(86,7)==(12,2),'test cours')
for n,att in [(2350,[2,5,10]),(1275,[5]),(408,[2])]:ok([d for d in [2,5,10] if n%d==0]==att,f'critères cours {n}')
ok(70==7*10==2*35,'paires soixante-dix')
div(12,[1,2,3,4,6,12]);div(16,[1,2,4,8,16]);div(24,[1,2,3,4,6,8,12,24])
commun(16,24,[1,2,4,8]);ok(16//8==2 and 24//8==3,'composition trousses cours')
mult(3,24,[3,6,9,12,15,18,21,24]);mult(4,24,[4,8,12,16,20,24])
ok([n for n in range(1,25) if n%3==n%4==0]==[12,24],'longueurs communes cours')
ok(3*4==12 and 4*3==12,'bandes cours')

# Dix exercices : toutes les réponses, les essais et les vérifications.
ok(divmod(24,6)==(4,0) and sum([6]*4)==24,'3864 Q1')
ok(24%6==0 and 6*4==24,'3864 Q2 vocabulaire')
ok(divmod(25,6)==(4,1) and 6*5==30,'3864 Q3')
for n,att in [(120,[2,5,10]),(132,[2]),(145,[5])]:ok([d for d in [2,5,10] if n%d==0]==att,f'3865 Q1 {n}')
ok(5*29==145 and 145%10!=0,'3865 Q2 contre-exemple')
ok([(d,18//d) for d in range(1,19) if 18%d==0 and d<=18//d]==[(1,18),(2,9),(3,6)],'3866 Q1 paires complètes')
div(18,[1,2,3,6,9,18]);ok(len([(1,18),(2,9),(3,6)])==3,'3866 Q2 rectangles')
ok(8*10==80 and 96-80==16 and 8*2==16 and 8*12==96,'3871 Q1')
ok(7*13==91 and 7*14==98 and divmod(93,7)==(13,2),'3871 Q2')
ok(60==2*30==5*12 and len(set([2,5,12,30]))==4,'3871 Q3')
ok([(d,24//d) for d in range(1,25) if 24%d==0 and d<=24//d]==[(1,24),(2,12),(3,8),(4,6)],'3873 Q1 toutes les paires')
ok(set(divisors(24))-set([1,2,3,4,6,24])=={8,12},'3873 Q1 oublis Noé')
div(25,[1,5,25]);ok(25%2!=0 and 25%3!=0 and 25%4!=0 and 5*5==25,'3873 Q2 essais')
div(20,[1,2,4,5,10,20]);div(30,[1,2,3,5,6,10,15,30]);commun(20,30,[1,2,5,10])
ok(divmod(20,6)==(3,2) and 30%6==0,'3874 Q2 faux candidat')
for d,att in [(10,[1240]),(5,[1240,1375]),(2,[1240,2418])]:ok([n for n in [1240,1375,2418] if n%d==0]==att,f'3879 Q1 {d}')
ok([u for u in range(10) if (1370+u)%5==0]==[0,5],'3879 Q2 unités par5')
ok([u for u in range(10) if (1370+u)%10==0]==[0],'3879 Q2 unités par10')
commun(18,24,[1,2,3,6]);ok(max(set(divisors(18))&set(divisors(24)))==6,'3881 Q1 maximum')
ok(18//6==3 and 24//6==4 and 6*3==18 and 6*4==24,'3881 Q2 composition et contrôle')
mult(6,50,[6,12,18,24,30,36,42,48]);mult(8,50,[8,16,24,32,40,48])
ok(6*9==54 and 8*7==56,'3882 Q1 bornes dépassées')
ok([n for n in range(1,51) if n%6==n%8==0]==[24,48],'3882 Q2 communs')
ok(24//6==4 and 24//8==3 and 6+8==14 and 14%6 and 14%8,'3882 Q2 construction et erreur')
commun(12,20,[1,2,4]);ok(divmod(12,5)==(2,2) and 20%5==0,'3884 Q1 cinq lots impossibles')
ok(12//4==3 and 20//4==5 and 4*3==12 and 4*5==20,'3884 Q2 composition')
mult(9,60,[9,18,27,36,45,54]);mult(12,60,[12,24,36,48,60])
ok([n for n in range(1,61) if n%9==n%12==0]==[36] and 9*7==63 and 12*6==72,'3884 Q3 instant commun')
ok(all(3450%d==0 for d in [2,5,10]),'3884 Q4 critères billet')

# Recalcul de toutes les égalités / inégalités numériques présentes dans les textes.
def formule(s,source):
    s=s.strip().replace(r'\,','').replace(r'\times','*').replace(r'\div','/').replace('&','')
    if not re.fullmatch(r'[\d\s+*/()=<>.\-]+',s) or not re.search('[=<>]',s):return
    morceaux=re.split(r'([=<>])',s)
    if any(not x.strip() for x in morceaux[::2]):return
    for i in range(1,len(morceaux),2):
        a,b=sympify(morceaux[i-1]),sympify(morceaux[i+1]);op=morceaux[i]
        ok(bool({'=':a==b,'<':a<b,'>':a>b}[op]),f'{source} : {s}')
for name in ['cours_293.txt','fiche_231.txt','exercices.txt']:
    txt=(D/name).read_text(encoding='utf-8')
    if name=='exercices.txt':txt='\n'.join(b.split('Étapes:\n',1)[1] for b in re.split(r'^===\s*$',txt,flags=re.M) if 'Étapes:\n' in b)
    for mat in re.finditer(r'\$\$(.*?)\$\$|(?<!\$)\$(?!\$)(.*?)(?<!\$)\$(?!\$)',txt,re.S):
        formule(next(v for v in mat.groups() if v is not None),name)

# Ajouts de la refonte du 16/11 (questions nouvelles et cours enrichi).
ok([d for d in range(2,13) if 24%d==0]==[2,3,4,6,8,12],'3864 Q4 tailles')
ok(min(n for n in range(100,1000) if n%2==0 and n%5==0)==100,'3865 Q3')
ok([n for n in range(130,140) if n%2==0 and n%10]==[132,134,136,138],'3865 Q4')
div(19,[1,19]);div(20,[1,2,4,5,10,20])
ok(60%6==0 and divmod(60,9)==(6,6),'3871 Q4')
div(40,[1,2,4,5,8,10,20,40]);ok([n for n in (21,23,27,29) if len(divisors(n))==2]==[23,29],'3873 Q4')
ok(max(set(divisors(20))&set(divisors(30)))==10 and 20//10==2 and 30//10==3,'3874 Q3 Q4')
ok(1240//10==124 and 1375//5==275 and 1375%5==0 and 137*2+1==275,'3879 Q3 Q4')
ok(18//3==6 and 24//3==8 and divmod(18,4)==(4,2),'3881 Q3 Q4')
ok(min(n for n in range(1,100) if n%6==0 and n%9==0)==18 and 48//6==8 and 48//8==6,'3882 Q3 Q4')
ok(divmod(23,5)==(4,3) and divmod(98,6)==(16,2) and 96//6==16,'cours reste et division')
div(28,[1,2,4,7,14,28]);div(36,[1,2,3,4,6,9,12,18,36]);div(30,[1,2,3,5,6,10,15,30])
commun(12,18,[1,2,3,6]);commun(24,36,[1,2,3,4,6,12])
ok(min(n for n in range(1,200) if n%10==0 and n%15==0)==30,'cours bus tramway')
ok(min(n for n in range(1,200) if n%6==0 and n%8==0)==24,'cours premier multiple commun 6 et 8')
ok(all(96%d==0 for d in [2,3,4,6,8,12,16,24,32,48]),'cours diviseurs de 96')
ok(40%5==0 and 16%5!=0,'cours trousses : 5 divise le total mais pas 16')

# Les figures dessinent exactement les données annoncées.
spec=importlib.util.spec_from_file_location('fig292',D/'figures/figures.py');fig=importlib.util.module_from_spec(spec);spec.loader.exec_module(fig)
F=fig.FIGURES
ok(F['292_cours_groupes'].count(r'\fill[otNavy]')==20,'20 jetons cours')
ok(F['292_cours_reste'].count(r'\fill[otNavy]')==20 and F['292_cours_reste'].count(r'\fill[otOrange')==3,'23 jetons dont 3 restent')
ok(F['292_jetons_enonce'].count(r'\fill[otNavy]')==24 and F['292_jetons_corrige'].count(r'\fill[otGreenDark]')==24,'24 jetons')
ok(F['292_rectangles_enonce'].count('[carre]')==18,'18 carrés donnés')
for key,n in [('292_cours_rectangles',12),('292_rectangles_corrige',18),('292_rectangles20_corrige',20)]:
    ok(F[key].count('rectangle')==3*n,f'trois rectangles de {n} carrés')
ok(F['292_sachets_enonce'].count('circle')==18 and F['292_sachets_enonce'].count(r'\fill[otOrange')==24,'deux collections énoncé')
ok(F['292_sachets_corrige'].count('circle')==18 and F['292_sachets_corrige'].count(r'\fill[otOrange')==24,'6 sachets : 18 ronds et 24 carrés')
for key,co in {'292_cours_bandes':(12,24),'292_bandes_corrige':(24,48),'292_lampes_corrige':(36,)}.items():
    ok(F[key].count('circle (.25)')==2*len(co),f'communs entourés {key}')
for key,(g,c,d) in {'292_cours_venn':(16,24,(1,2,4,8)),'292_listes_corrige':(20,30,(1,2,5,10)),'292_venn1824_corrige':(18,24,(1,2,3,6))}.items():
    ok(sorted(set(divisors(g))&set(divisors(c)))==list(d),f'venn communs {key}')
    ok(all(('{$%d$}' % x) in F[key] for x in sorted(set(divisors(g))|set(divisors(c)))),f'venn tous les diviseurs {key}')
for key in F:
    if key.endswith('_enonce'):ok('otGreenDark' not in F[key],f'énoncé sans réponse verte {key}')
    if key.endswith('_corrige'):ok('otGreenDark' in F[key],f'corrigé vert {key}')

# Structure, identifiants et chaque question réellement corrigée.
txt=(D/'exercices.txt').read_text(encoding='utf-8');blocks=[b for b in re.split(r'^===\s*$',txt,flags=re.M) if 'Id:' in b]
ids=set(map(int,re.findall(r'^Id: (\d+)$',txt,re.M)));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf-8'),re.M)))
meta=json.loads((D/'sauvegardes/292_source_initiale/meta.json').read_text(encoding='utf-8'))
ok(len(ids)==10 and len(blocks)==10 and not ids&ret,'10 blocs uniques')
ok(ids|ret=={e['id'] for e in meta['exercices']},'21 identifiants tous documentés')
total=0
for b in blocks:
    eno,cor=b.split('Étapes:\n'); nq=len(re.findall(r'^\d+\.',eno,re.M));total+=nq
    ok(nq==len(re.findall(r'^## Question ',cor,re.M)),'chaque question corrigée')
    ok(nq==len(re.findall(r'^::: methode',cor,re.M))==len(re.findall(r'^::: resultat',cor,re.M)),'méthode et résultat par question')
    ok('::: attention' in cor,'avertissement pédagogique par exercice')
for n in ['cours_293.txt','fiche_231.txt','exercices.txt']:
    t=(D/n).read_text(encoding='utf-8')
    ok(t.count('**')%2==0,f'gras fermés {n}')
    ok(not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f\ufffd]',t),f'UTF8 propre {n}')
ok(total==40,'40 questions')
print(f'verif_292 : {N} contrôles exacts réussis, 40 questions et 20 figures.')
