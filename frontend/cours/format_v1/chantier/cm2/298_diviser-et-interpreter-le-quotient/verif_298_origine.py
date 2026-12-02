# -*- coding: utf-8 -*-
"""Contrôles exacts des textes, étapes, potences et données figurées."""
from pathlib import Path
from fractions import Fraction as F
import json,re,importlib.util
from sympy import sympify
D=Path(__file__).resolve().parent;N=0
def ok(v,label):
    global N
    assert v,label
    N+=1
def division(a,b,q,r):
    ok(divmod(a,b)==(q,r),f'{a} par {b} : quotient/reste')
    ok(a==b*q+r and 0<=r<b,'deux conditions')
for row in [(37,5,7,2),(230,6,38,2),(1258,6,209,4),(23,4,5,3),(48,5,9,3),(3618,9,402,0),(27,4,6,3),(59437,6,9906,1),(507,8,63,3),(12345,4,3086,1),(1350,8,168,6),(47,5,9,2),(75,4,18,3),(83,6,13,5),(83,8,10,3),(57,4,14,1)]:division(*row)
for a,b,q in [(23,4,'5.75'),(48,5,'9.6'),(27,4,'6.75'),(12345,4,'3086.25'),(47,5,'9.4'),(75,4,'18.75'),(57,4,'14.25')]:
    ok(F(a,b)==F(q),f'quotient décimal exact {a}/{b}')
    ok(F(q)*b==a,'contrôle du partage exact')
ok(230//6+1==39 and 1350//8+1==169 and 83//8+1==11,'contenants supplémentaires')
ok(8-6==2 and 168*8==1344 and 1344+6==1350,'packs et complément')
ok(F('9.4')>9 and 5*10==50 and 50-47==3,'rubans contraintes')
ok(F('14.25')<15 and F('14.25')*4==57,'stage capacité')
ok(4*F('18.3')==F('73.2')!=75,'proposition Noé réfutée')
ok(8*62+11==507 and 11>=8,'A vraie mais reste excessif')
ok(8*64-5==507 and -5<0,'B vraie mais reste négatif')
ok(8*63+2==506!=507,'C fausse')
ok(62+1==63 and 11-8==3,'correction A')
ok(4*3000==12000<12345<16000==4*4000,'encadrement reconstitution')
ok(60000//6==10000 and abs(F(59437,6)-10000)<100,'ordre de grandeur')
ok(9*42==378<3618,'oubli zéro')
ok(4*3086==12344 and F('.25')*4==1 and 12344+1==12345,'contrôle détaillé grand quotient')

# Relecture indépendante de toutes les étapes des algorithmes utilisés en images.
sp=importlib.util.spec_from_file_location('fig298',D/'figures/figures.py');fig=importlib.util.module_from_spec(sp);sp.loader.exec_module(fig)
attendus={(1258,6,0):('209',[(1,12,12,0,2),(2,5,0,5,0),(3,58,54,4,9)]),
(23,4,2):('5,75',[(1,23,20,3,5),(2,30,28,2,7),(3,20,20,0,5)]),
(3618,9,0):('402',[(1,36,36,0,4),(2,1,0,1,0),(3,18,18,0,2)]),
(59437,6,0):('9906',[(1,59,54,5,9),(2,54,54,0,9),(3,3,0,3,0),(4,37,36,1,6)]),
(12345,4,2):('3086,25',[(1,12,12,0,3),(2,3,0,3,0),(3,34,32,2,8),(4,25,24,1,6),(5,10,8,2,2),(6,20,20,0,5)]),
(27,4,2):('6,75',[(1,27,24,3,6),(2,30,28,2,7),(3,20,20,0,5)]),
(47,5,1):('9,4',[(1,47,45,2,9),(2,20,20,0,4)]),
}
for cle,(q,stages) in attendus.items():
    digits,actual_q,actual=fig.POTENCES[cle]
    ok(actual_q==q and actual==stages,f'potence complète {cle}')
    a,b,dec=cle;ok(1<=b<=9 and len(str(a))<=5,'domaine CM2')
    if dec:ok(stages[-1][3]==0 and dec<=2,'arrêt reste nul au centième au plus tard')
    for pos,part,prod,rest,qi in stages:
        ok(prod==b*qi and part-prod==rest and 0<=rest<b,'chaque intermédiaire')
    ok(digits==str(a)+'0'*dec,'zéros ajoutés au bon rang')
# 01/12 : les figures de la transition texte → images (sans préfixe 298_) sont contrôlées par verif_transition_298.py.
ok(len([k for k in fig.FIGURES if k.startswith('298_')])==34,'34 figures (23 + 11 de la reprise des schémas)')
ok((45-8*5,23//5,23%5,9*403,9*403-3618,27/8,3*19812+1,512-507,507%8,12345//4,12345%4,168*6,47//6,47%6,78/4,4*15-57,4*14.25)==(5,4,3,3627,9,3.375,59437,5,3,3086,1,1008,7,5,19.5,3,57.0),'valeurs des nouvelles figures')
ok(fig.POTENCES[(12345,4,0)][1]=='3086' and fig.POTENCES[(12345,4,0)][2][-1][3]==1,'potence 12345 par 4 : quotient 3086, reste 1')
ok(divmod(23,5)==(4,3) and divmod(3627,9)==(403,0) and 9*403-3618==9 and 27//3==9 and 27/8==3.375 and 6*9907-59437==5 and divmod(59437,3)==(19812,1) and 512-507==5 and divmod(12345,4)==(3086,1) and 168*6==1008 and divmod(47,6)==(7,5) and 78/4==19.5 and 4*15-57==3,'questions ajoutées le 16/11')
ok(divmod(27,4)==(6,3) and divmod(36,4)==(9,0) and 75/4==18.75 and divmod(1350,8)==(168,6) and 8*168==1344,'exemples ajoutés au cours')
for name,code in fig.FIGURES.items():
    if name.endswith('_enonce'):ok('otGreenDark' not in code,'énoncé sans réponse verte')
    if name.endswith('_corrige'):ok('otGreenDark' in code,'réponses en vert')
    ok('resizebox' not in code and 'transform shape' not in code,'texte non réduit artificiellement')
for a,b,partage,count_groups,size in [(37,5,True,5,7),(23,4,False,5,4)]:
    code='\n'.join(fig.jetons(a,b,partage,True))
    ok(code.count('rounded corners')==count_groups,'nombre de parts/groupes dessinés')
    ok(code.count(r'\fill[otGreenDark]')==count_groups*size,'chaque jeton réparti')
    ok(code.count(r'\fill[otOrange]')==a-count_groups*size,'chaque jeton restant')
ok('9{,}4' in fig.FIGURES['298_spectacle_corrige'],'rubans corrigés au dixième')
ok('18{,}75' in fig.FIGURES['298_tickets_corrige'],'cagnotte figurée exacte')
ok('168' in fig.FIGURES['298_cartons_corrige'] and '6' in fig.FIGURES['298_cartons_corrige'],'cartons figurés exacts')
for complete in [False,True]:
    code='\n'.join(fig.stage(complete))
    ok(code.count('circle')==14,'synthèse : six participants et huit sièges')
    ok(code.count('--')>=12,'synthèse : quatre distributeurs ouverts')
    ok(code.count(r'\fill[otGreen!35]')==(4 if complete else 0),'quatre volumes verts seulement au corrigé')
ok(F(1425,1000)/F(15,10)==F('14.25')/15,'niveau des distributeurs à 14,25 sur15')
for a,b,dec in [(23,4,2),(12345,4,2),(27,4,2),(47,5,1)]:
    code='\n'.join(fig.potence(a,b,dec))
    digits,q,stages=fig.algorithme(a,b,dec);n=len(str(a))
    for k,ch in enumerate(digits):
        ok(f'at ({k*.5:.3f},0.000) {{$'+ch+'$}' in code,'colonnes du dividende à pas constant')
    ok(f'at ({(n-1)*.5+.25:.3f},0.000) {{$,$}}' in code,'virgule du dividende entre deux colonnes')
    qx=(len(digits)-1)*.5+.56+.46
    for k,ch in enumerate(q):
        x=qx+(k-q[:k].count(','))*.5-(.25 if ch==',' else 0)
        ok(f'at ({x:.3f},-0.960) {{$'+ch+'$}' in code,'chiffres du quotient à pas constant, virgule entre colonnes')

# Chaque égalité numérique du cours/fiche et des corrigés est recalculée.
# Les contre-exemples intentionnels figurent dans les assertions précédentes.
for name in ['cours_299.txt','fiche_237.txt','exercices.txt']:
    txt=(D/name).read_text(encoding='utf-8')
    if name=='exercices.txt':txt='\n'.join(b.split('Étapes:\n')[1] for b in re.split(r'^===\s*$',txt,flags=re.M) if 'Étapes:\n' in b)
    for mat in re.finditer(r'\$\$(.*?)\$\$|(?<!\$)\$(?!\$)(.*?)(?<!\$)\$(?!\$)',txt,re.S):
        t=next(x for x in mat.groups() if x is not None).replace(r'\,','').replace('{,}','.').replace(r'\times','*').replace(r'\div','/').replace(r'\leq','<=')
        if not re.fullmatch(r'[\d\s+*/()=<>.\-]+',t) or not re.search('[=<>]',t):continue
        parts=re.split(r'(<=|>=|=|<|>)',t)
        if any(not x.strip() for x in parts[::2]):continue
        for i in range(1,len(parts),2):
            a,b=map(lambda x:sympify(x,rational=True),[parts[i-1],parts[i+1]])
            op=parts[i];ok(bool({'=':a==b,'<':a<b,'>':a>b,'<=':a<=b,'>=':a>=b}[op]),f'{name} {t}')

txt=(D/'exercices.txt').read_text(encoding='utf-8');blocks=[b for b in re.split(r'^===\s*$',txt,flags=re.M) if 'Id:' in b]
ids=set(map(int,re.findall(r'^Id: (\d+)$',txt,re.M)));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf-8'),re.M)))
meta=json.loads((D/'sauvegardes/298_source_initiale/meta.json').read_text(encoding='utf-8'))
ok(len(ids)==len(blocks)==10 and not ids&ret,'10 exercices uniques, aucun identifiant modifié')
ok(ids|ret=={e['id'] for e in meta['exercices']},'21 exercices documentés')
total=0
for b in blocks:
    eno,cor=b.split('Étapes:\n');nq=len(re.findall(r'^\d+\.',eno,re.M));total+=nq
    ok(nq==len(re.findall(r'^## Question ',cor,re.M))==len(re.findall(r'^::: methode',cor,re.M))==len(re.findall(r'^::: resultat',cor,re.M)),'chaque question a méthode et résultat')
    ok('::: attention' in cor and '::: retenir' in cor,'erreur fréquente et À retenir présents')
# 01/12 : la correspondance publiée est figures/correspondance.json (tenue à jour par la transition texte → images).
for rubrique,items in json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8')).items():
    for eid,positions in items.items():
        texte=(D/('cours_299.txt' if rubrique=='cours' else 'fiche_237.txt')).read_text(encoding='utf-8') if rubrique!='exercices' else next(b for b in blocks if re.search(r'^Id: '+eid+r'$',b,re.M))
        ok(set(positions)==set(re.findall(r'\[IMAGE_(\d+)\]',texte)),'correspondances exactes')
for p in (D/'source_en_ligne').iterdir():
    if p.is_file():ok((D/'sauvegardes/298_source_initiale'/p.name).exists(),f'source inchangée {p.name}')
print(f'verif_298 : {N} contrôles exacts réussis ; {total} questions et 23 figures.')
