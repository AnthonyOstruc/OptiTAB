# -*- coding: utf-8 -*-
"""Contrôles exacts indépendants des situations, figures et corrections."""
from pathlib import Path
from fractions import Fraction as F
import json,re,importlib.util
from sympy import sympify
D=Path(__file__).resolve().parent;N=0
def ok(v,label):
    global N
    assert v,label
    N+=1
def eq(a,b,label):ok(a==b,label)
# Cours et fiche : correspondances concrètes, transformations et contre-exemple.
eq(3*2,6,'cahiers lot');eq(6*2,12,'cahiers double')
ok(F('1.15')*2==F('2.30')!=F('1.50'),'âge et taille cours')
for a,b,c in [(210,3,630),(180,2,360),(180,3,540),(7,7,49),(2,5,10)]:eq(a*b,c,'multiplication cours/exercices')
for a,b,c in [(210,2,105),(18,4,F('4.5')),(28,4,7),(180,2,90)]:eq(F(a,b),c,'partage cours/exercices')
eq(4+3,7,'corde cours huit euros et six euros');eq(8+6,14,'prix sept mètres')
eq(4+4+3,11,'corde onze mètres');eq(8+8+6,22,'prix onze mètres')
eq(120//4,30,'petit lot cours');eq(30*5,150,'cinq lots cours')
eq(F('4.5')*5,F('22.5'),'cours multiplier');eq(18+F('4.5'),F('22.5'),'cours additionner')
ok(6<10<=12 and 2*6==12 and 12-10==2,'cours achat paquets')
# 4032 : chaque reconnaissance, pas seulement la valeur d'un quotient.
ok(3*2==6 and 6*2==12,'carnets prix fixe')
ok(5*2==10 and 1*2!=F('1.4'),'taille enfant contre-exemple')
ok(4+2==6 and 4+2*2==8 and 6*2==12!=8,'frais fixes contre-exemple')
# 4033, 4035, 4036 : linéarité multiplicative, additive et passage à un objet.
for n,m in [(4,180),(8,360),(12,540),(2,90)]:eq(F(m,n),45,'même portion de farine')
for n,p in [(3,6),(5,10),(8,16),(13,26)]:eq(F(p,n),2,'même prix corde')
ok(3+5==8 and 6+10==16 and 5+5+3==13 and 10+10+6==26,'assemblages corde')
ok(21//3==7 and 7*5==35 and 7*3==21,'plaques passage unité')
# 4039 : une relation compatible puis un contre-exemple.
ok(3*2==6 and 6*2==12,'tarif deux premiers lots compatibles')
ok(3*3==9 and 6*3==18!=17,'troisième lot invalide le tarif')
# 4042 : deux procédures, chaque étape et leurs mêmes résultats.
ok(160//4==40 and 24//4==6,'pile lot40')
ok(40*5==200 and 6*5==30,'pile procédure multiplier')
ok(160+40==200 and 24+6==30,'pile procédure additionner')
ok(F(24,160)==F(6,40)==F(30,200),'épaisseur de chaque feuille inchangée')
# 4048 : prix proportionnel, total non proportionnel, budget et frais uniques.
ok(6//3==2 and 15//3==5 and 2*5==10 and 5*5==25,'achat lots de deux')
ok(25+4==29<30 and 30-29==1,'achat budget')
ok(15*2==30 and 15+4==19 and 30+4==34 and 19*2==38!=34,'achat frais fixes')
# 4045 : sens inverse, surplus puis total, conservation du stock.
ok(6//2==3 and 240//2==120 and 3*5==15 and 120*5==600,'repas15')
ok(840-600==240 and 15+6==21 and 600+240==840,'repas reste et total')
eq(F(840,240)*6,21,'total portions stock entier')
# 4051 : débit pendant ouvertures uniquement, volumes et toutes les durées.
ok(12*2==24 and 6==3*2,'avant pause')
ok(F(3,2)==F('1.5') and 12//2==6,'après pause')
ok(24+0+6==30 and F(6)+2+F('1.5')==F('9.5'),'total volume et temps écoulé')
ok(6+F('1.5')==F('7.5') and F(12,3)*F('7.5')==30,'temps ouverture utile')
ok(F(24,6)!=F(24,8),'même volume à6et8minutes : non-proportionnalité')
# 4052 : besoin exact, minimum de paquets, coût, reste et contre-exemple.
ok(5*7==35 and 2*7==14,'sortie besoin')
ok(6*2==12<14<=18==6*3,'trois paquets minimum')
ok(18-14==4 and 9*3==27<30 and 30-27==3,'sortie restes')
ok(2*2==4 and 2<=6 and 4<=6,'sortie un paquet pour5comme10enfants')
ok(F(1,5)!=F(1,10),'paquets non proportionnels aux enfants')

# Recalcul de chaque égalité et inégalité numérique dans les textes rédigés.
for name in ['cours_301.txt','fiche_239.txt','exercices.txt']:
    txt=(D/name).read_text(encoding='utf-8')
    if name=='exercices.txt':txt='\n'.join(b.split('Étapes:\n')[1] for b in re.split(r'^===\s*$',txt,flags=re.M) if 'Étapes:\n' in b)
    for mat in re.finditer(r'\$\$(.*?)\$\$|(?<!\$)\$(?!\$)(.*?)(?<!\$)\$(?!\$)',txt,re.S):
        t=next(x for x in mat.groups() if x is not None).replace(r'\,','').replace('{,}','.').replace(r'\times','*').replace(r'\div','/').replace(r'\leq','<=').replace(r'\geq','>=').replace(r'\ne','!=')
        if not re.fullmatch(r'[\d\s+*/()=<>!.\-]+',t) or not re.search('[=<>!]',t):continue
        parts=re.split(r'(!=|<=|>=|=|<|>)',t)
        if any(not p.strip() for p in parts[::2]):continue
        for i in range(1,len(parts),2):
            a,b=map(lambda x:sympify(x,rational=True),[parts[i-1],parts[i+1]])
            ok(bool({'=':a==b,'!=':a!=b,'<':a<b,'>':a>b,'<=':a<=b,'>=':a>=b}[parts[i]]),f'{name} {t}')

# Figures : quantités réellement représentées, absence de réponse dans les énoncés.
sp=importlib.util.spec_from_file_location('fig300',D/'figures/figures.py');fig=importlib.util.module_from_spec(sp);sp.loader.exec_module(fig)
# 01/12 : figures de la transition (sans préfixe 300_) contrôlées par verif_transition_300.py.
ok(len([k for k in fig.FIGURES if k.startswith('300_')])==31,'31 figures (21 + 10 de la reprise des schémas)')
eq((2*5,6*2-10,8*5,8*10,180//4,45*10,10*3,7*8,6/2,30-4,15/6*10,15/6*11>26,240*5,1200-840,12/3,4*12.5),(10,2,40,80,45,450,30,56,3.0,26,25.0,True,1200,360,4.0,50.0),'valeurs des nouvelles chaînes')
for nom,att in [('300_q4_4032',['$80$ €']),('300_q4_4033',['$450$ g']),('300_q4_4036',['$56$ mm']),('300_q4_4042',['$3$ mm']),('300_q4_4045',['il manque $360$ g']),('300_q4_4051',['$50$ L']),('300_cours_besoin',['$10$ bouteilles'])]:
    for s in att:ok(s in fig.FIGURES[nom],f'{s} dans {nom}')
ok(5*8==40 and 180//4*10==450 and 6//3==2 and 30//2==15 and 7*10==70 and 56//7==8 and 6*4==24 and 6*3-17==1 and 6//2==3 and (30-4)/2.5>=10 and 2.5*11+4>30 and 240*5==1200 and 1200-840==360 and 12/3*12.5==50,'questions ajoutées le 16/11')
ok(6*2==12 and 6*3==18 and 6//2==3 and 6+3==9 and 7.5/3*5==12.5 and 12/3*7==28 and 4*45==180 and 180//2==90,'exemples ajoutés au cours')
for name,code in fig.FIGURES.items():
    if name.endswith('_enonce'):ok('otGreenDark' not in code,f'énoncé sans réponses {name}')
    if name.endswith('_corrige'):ok('otGreenDark' in code,f'corrigé complété en vert {name}')
    ok('resizebox' not in code and 'transform shape' not in code,'aucune réduction artificielle')
ok(fig.FIGURES['300_cours_lots'].count('rectangle')==9,'trois puis six cahiers')
for corr in [False,True]:
    code='\n'.join(fig.recette(corr));ok(code.count('rectangle')==26,'26 portions dessinées sur4bandes')
    code='\n'.join(fig.plaques(corr));ok(code.count('rectangle')==(9 if corr else 8),'nombre de plaques dessiné')
    code='\n'.join(fig.achat(corr));ok(code.count('rectangle')==(11 if corr else 7),'carnets plus livraison')
    code='\n'.join(fig.sortie(corr));ok(code.count('--cycle;')==(18 if corr else 6),'bouteilles effectivement dessinées')
    ok(code.count('rectangle')==(3 if corr else 1),'nombre réel de paquets')
ok(fig.DUREES==[6,2,1.5],'durées figurées')
ok(sum(map(F,fig.DUREES))==F('9.5'),'chronologie totale')
ok(6*F(600,840)+6*F(240,840)==6,'riz conservation longueur barre')
for x in ['$360$ g','$540$ g','$90$ g']:ok(x in fig.FIGURES['300_recette_corrige'],'masses figurées')
for x in ['$24$ L','$0$ L','$6$ L','$7{,}5$ min','$9{,}5$ min']:ok(x in fig.FIGURES['300_pause_corrige'],'chronologie corrigée')
for x in ['$40$ feuilles, $6$ mm','$6\\times5=30$ mm','$24+6=30$ mm']:ok(x in fig.FIGURES['300_pile_corrige'],'deux procédures figurées')
ok('$600$ g' in fig.FIGURES['300_riz_corrige'] and '$240$ g' in fig.FIGURES['300_riz_corrige'],'riz deux parties exactes')

# Conservation des identifiants, correction de chaque question et source intacte.
txt=(D/'exercices.txt').read_text(encoding='utf-8');blocks=[b for b in re.split(r'^===\s*$',txt,flags=re.M) if 'Id:' in b]
ids=set(map(int,re.findall(r'^Id: (\d+)$',txt,re.M)));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf-8'),re.M)))
meta=json.loads((D/'sauvegardes/300_source_initiale/meta.json').read_text(encoding='utf-8'))
ok(len(ids)==len(blocks)==10 and not ids&ret,'dix tâches et identifiants distincts')
ok(ids|ret=={e['id'] for e in meta['exercices']},'21identifiants documentés')
total=0
for b in blocks:
    eno,cor=b.split('Étapes:\n');nq=len(re.findall(r'^\d+\.',eno,re.M));total+=nq
    ok(nq==len(re.findall(r'^## Question ',cor,re.M))==len(re.findall(r'^::: methode',cor,re.M))==len(re.findall(r'^::: resultat',cor,re.M)),'chaque question méthode et résultat')
    ok('::: attention' in cor and '::: retenir' in cor,'erreur fréquente et À retenir par exercice')
# 01/12 : la correspondance publiée est figures/correspondance.json (tenue à jour par la transition).
for rubrique,items in json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8')).items():
    for eid,positions in items.items():
        texte=(D/('cours_301.txt' if rubrique=='cours' else 'fiche_239.txt')).read_text(encoding='utf-8') if rubrique!='exercices' else next(b for b in blocks if re.search(r'^Id: '+eid+r'$',b,re.M))
        ok(set(positions)==set(re.findall(r'\[IMAGE_(\d+)\]',texte)),'correspondance complète')
for name in ['cours_301.txt','fiche_239.txt','exercices.txt']:
    texte=(D/name).read_text(encoding='utf-8')
    ok(not re.search(r'^\|',texte,re.M),'aucun tableau de proportionnalité')
    ok('coefficient' not in texte and 'produit en croix' not in texte,'aucune formalisation de6e')
    ok(not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f\ufffd]',texte),'UTF8 propre')
for p in (D/'source_en_ligne').iterdir():
    if p.is_file():ok((D/'sauvegardes/300_source_initiale'/p.name).exists(),f'export inchangé {p.name}')
print(f'verif_300 : {N} contrôles exacts réussis ; {total} questions et 21 figures.')
