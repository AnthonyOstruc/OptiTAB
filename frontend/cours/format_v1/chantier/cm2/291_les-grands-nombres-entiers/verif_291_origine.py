# -*- coding: utf-8 -*-
"""Vérifications indépendantes exactes : tous les calculs, rangs et figures de 291."""
import importlib.util
import json
import re
from pathlib import Path
from sympy import sympify

D=Path(__file__).resolve().parent
N=0
def ok(condition,message):
    global N
    assert condition,message
    N+=1

# Recopie indépendante des réponses et contraintes ; calculs en entiers exacts.
for n,classes in [(24306081,(24,306,81)),(9000052,(9,0,52)),(7008030,(7,8,30)),
                  (206045018,(206,45,18)),(80000200,(80,0,200)),(406072018,(406,72,18)),
                  (12345006,(12,345,6)),(60030500,(60,30,500)),(5008075,(5,8,75)),
                  (42971005,(42,971,5))]:
    a,b,c=classes
    ok(n==a*1000000+b*1000+c,f'classes {n}')
    ok(f'{n:09d}'==f'{a:03d}{b:03d}{c:03d}',f'zéros {n}')
    ok(divmod(n,1000)==(a*1000+b,c),f'milliers {n}')
for n,rang,chiffre,valeur in [(24306081,1000,6,6000),(406072018,10000,7,70000),
                             (406072018,100000000,4,400000000),(2507350,1000,7,7000)]:
    ok(n//rang%10==chiffre and chiffre*rang==valeur,f'rang {n}/{rang}')
ok(10*100000==1000000==1000*1000,'échanges entre rangs')
ok(2000000+1004*1000+15==3004015,'échange cours')
ok(4000000+1008*1000+75==5008075,'échange exercice')
ok(10000000+2000000+300000+40000+5000+6==12345006,'décomposition par rangs')
ok(6*10000000+3*10000+5*100==60030500,'recomposition')
ok(9987654<10000000 and 45320000>45230000,'comparaisons')
ok(6040020==6000000+40000+20,'égalité de deux écritures')
ok(sorted([3405200,3450200,3405020,3400520,3450020])==[3400520,3405020,3405200,3450020,3450200],'ordre croissant')
ok(sorted([3405200,3450200,3405020,3400520,3450020],reverse=True)==[3450200,3450020,3405200,3405020,3400520],'ordre décroissant')
for n,pas,bas,haut in [(8246315,1000000,8000000,9000000),(8246315,100000,8200000,8300000),
                       (7802540,1000000,7000000,8000000),(7802540,10000,7800000,7810000),
                       (42907105,100000,42900000,43000000)]:
    ok(n//pas*pas==bas and bas+pas==haut and bas<n<haut,f'encadrement {n}/{pas}')
ok(8246315<8250000<8300000,'intercalation cours')
ok(7802540<7803400<7810000 and 7803400//100%10==4,'intercalation centaines 4')
ok(not list(range(7802540+1,7802541)),'aucun entier entre deux voisins')
ok(divmod(2507350,1000)==(2507,350),'cartons et reste')
ok(2508000-2507350==650,'manque de brochures')
ok(2506000+1350==2507350 and divmod(1350,1000)==(1,350),'autre rangement')
ok(10000000-9999500==500 and 800-500==300,'complément et reste des visites')
ok(9999500+800==10000300,'nouvel affichage')
ok(10000300-1==10000299 and 10000300+1==10000301,'voisins compteur')
ok(9999999<10000001 and 10000001-9999999==2,'contre-exemple Lina')
ok(''.join(sorted('508291',reverse=True))=='985210','numéro maximum')
from itertools import permutations
possibles=[int(''.join(p)) for p in permutations('508291') if p[0]!='0']
ok(min(possibles)==102589 and max(possibles)==985210,'tous les numéros possibles')
ok(len(str(1025890))==7 and str(1025890).count('0')==2,'erreur Tom')
ok(sorted([42907105,42970015,42907051,42970150,42971005])==[42907051,42907105,42970015,42970150,42971005],'classement musée')
ok(42907051<42907100<42907105,'intercalation musée')
# Ajouts de la refonte du 16/11
ok(90*1000000+300*1000+6==90300006,'nombre dicté Q4 3843')
ok(3*10==30 and 30*100000==3000000 and 3*1000*1000==3000000,'trois millions Q4 3845')
ok(3405200<3420000<3450020 and 3420000//10000%10==2,'intercalation Q4 3846')
ok(120000+1000==121000 and (125000-121000)//1000==4,'graduation Q4 3848')
ok(divmod(2507,1000)==(2,507) and 1000*1000==1000000,'palettes Q4 3856')
autres=[int(''.join(p)+'5') for p in permutations('08291')]
ok(max(x for x in autres if str(x)[0]!='0')==982105,'plus grand numéro terminé par 5')
ok(24306081//10==2430608 and 24306081//100==243060 and 24306081//1000000==24,'nombre de dizaines, centaines, millions')
ok(5*1000000+7*10000+3*10==5070030 and 403*1000000+20*1000+7==403020007,'recompositions du cours')
ok(3476250//10000*10000==3470000 and 3470000<3476250<3480000,'encadrement à la dizaine de mille')
ok(2.46315*100000+8000000==8246315,'position du point du cours')
ok(10000300==9999500+800,'compteur des figures')

# Relecture automatique de TOUTES les égalités et inégalités numériques simples,
# y compris les chaînes alignées, dans cours, fiche et corrigés.
def controle_formule(tex,source):
    tex=tex.strip().replace(r'\,','').replace(r'\times','*').replace(r'\div','/')
    tex=tex.replace('&','').replace(r'\quad','').replace(r'\!','')
    if not re.fullmatch(r'[\d\s+*/()=<>.\-]+',tex) or not re.search('[=<>]',tex):
        return
    morceaux=re.split(r'([=<>])',tex)
    if any(not x.strip() for x in morceaux[::2]):
        return  # le symbole de comparaison seul, expliqué dans le vocabulaire
    morceaux=[re.sub(r'\b0+(\d+)',r'\1',x) if i%2==0 else x for i,x in enumerate(morceaux)]
    for i in range(1,len(morceaux),2):
        a,b=sympify(morceaux[i-1]),sympify(morceaux[i+1])
        op=morceaux[i]
        ok(bool({'=':a==b,'<':a<b,'>':a>b}[op]),f'{source} : {tex}')

for name in ['cours_292.txt','fiche_230.txt','exercices.txt']:
    txt=(D/name).read_text(encoding='utf-8')
    if name=='exercices.txt':
        # Les affirmations à réfuter sont dans les énoncés, jamais des réponses.
        txt='\n'.join(b.split('Étapes:\n',1)[1] for b in re.split(r'^===\s*$',txt,flags=re.M) if 'Étapes:\n' in b)
    for mat in re.finditer(r'\$\$(.*?)\$\$|(?<!\$)\$(?!\$)(.*?)(?<!\$)\$(?!\$)',txt,re.S):
        formule=next(v for v in mat.groups() if v is not None)
        if r'\begin{aligned}' in formule:
            corps=formule.replace(r'\begin{aligned}','').replace(r'\end{aligned}','')
            lignes=[]
            for l in corps.split(r'\\'):
                l=l.strip()
                if l.startswith(r'&\quad'):
                    lignes[-1]+=' '+l[len(r'&\quad'):]
                else:lignes.append(l)
            gauche=None
            for l in lignes:
                if l.startswith('&='):
                    l=gauche+l[1:]
                elif '=' in l:
                    gauche=l.split('=')[0].replace('&','')
                controle_formule(l,name)
        else:controle_formule(formule,name)

# Figures : coordonnées ET valeurs, et aucune réponse numérique dans l'énoncé.
spec=importlib.util.spec_from_file_location('fig291',D/'figures/figures.py')
fig=importlib.util.module_from_spec(spec);spec.loader.exec_module(fig)
attendus={'cours_droite':(2000000,200000,5,{'A':2400000,'B':2800000}),
          'unites':(350,1,6,{'A':354}),'milliers':(120000,1000,6,{'B':125000}),
          'millions':(3000000,200000,5,{'C':3600000,'D':3800000}),
          'musee':(42500000,100000,5,{'P':42800000,'Q':42600000})}
for cle,(debut,pas,n,points) in attendus.items():
    a,p,k,etiq,donnes,reponses=fig.LIGNES[cle]
    ok((a,p,k)==(debut,pas,n),f'échelle figure {cle}')
    for lettre,valeur in points.items():
        ok(debut+reponses[lettre]*pas==valeur,f'point figure {cle}/{lettre}')
        ok(0<=reponses[lettre]<=n,f'point dans la fenêtre {cle}/{lettre}')
    if cle!='cours_droite':
        code=fig.FIGURES[f'291_{cle}_enonce']
        ok('otGreenDark' not in code and 'gradV' not in code,f'pas de réponse dans énoncé {cle}')
        ok('gradV' in fig.FIGURES[f'291_{cle}_corrige'],f'corrigé vert {cle}')
for n in (7008030,406072018):
    code=fig.tableau([(None,n,'otGreenDark')])
    ok(all(f'{{${c}$}}' in code for c in str(n)),f'chiffres dessinés {n}')

texte=(D/'exercices.txt').read_text(encoding='utf-8')
ids=set(map(int,re.findall(r'^Id: (\d+)$',texte,re.M)))
retires=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf-8'),re.M)))
meta=json.loads((D/'sauvegardes/291_source_initiale/source_en_ligne/meta.json').read_text(encoding='utf-8'))
ok(len(ids)==10 and not ids&retires,'10 identifiants uniques, aucun retiré gardé')
ok(ids|retires=={e['id'] for e in meta['exercices']},'tous les anciens identifiants sont documentés')
ok(len(re.findall(r'^::: attention À vérifier',texte,re.M))==10 and len(re.findall(r'^::: retenir',texte,re.M))==10,'un avertissement et un « À retenir » par exercice')
for b in re.split(r'^===\s*$',texte,flags=re.M):
    if 'Id:' not in b:continue
    eno,steps=b.split('Étapes:\n')
    ok(len(re.findall(r'^\d+\.',eno,re.M))==len(re.findall(r'^## Question ',steps,re.M)),'chaque question est corrigée')
for p in [D/'cours_292.txt',D/'fiche_230.txt',D/'exercices.txt']:
    s=p.read_text(encoding='utf-8')
    ok(not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f\ufffd]',s),'texte UTF-8 sans caractères corrompus')
print(f'verif_291 : {N} contrôles exacts réussis (contenus, figures et structure).')
