# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

import importlib.util
import json
import sympy as S

TYPES_ATTENDUS = ['Découverte']*3 + ['Entraînement']*3 + ['Problème']*2 + ['Synthèse']*2
spec=importlib.util.spec_from_file_location('fig370', ICI/'figures/figures.py')
FM=importlib.util.module_from_spec(spec);spec.loader.exec_module(FM)

def decomposition(n):
    return n//100,n//10%10,n%10

def valeur(c,d,u):
    return 100*c+10*d+u

# Valeurs relues indépendamment : cours, fiche et toutes les collections.
for n,att in [(368,(3,6,8)),(247,(2,4,7)),(427,(4,2,7)),(304,(3,0,4)),(430,(4,3,0)),
              (502,(5,0,2)),(300,(3,0,0)),(295,(2,9,5)),(325,(3,2,5)),(335,(3,3,5)),
              (107,(1,0,7)),(460,(4,6,0)),(902,(9,0,2)),(180,(1,8,0)),(508,(5,0,8)),
              (790,(7,9,0)),(215,(2,1,5)),(381,(3,8,1)),(600,(6,0,0)),(472,(4,7,2)),
              (302,(3,0,2)),(405,(4,0,5)),(614,(6,1,4)),(604,(6,0,4)),(615,(6,1,5))]:
    ok(decomposition(n)==att,f'{n} rangs exacts')
    egal(valeur(*att),n,0,f'{n} reconstruction')
    ok(str(n) in TOUT,f'{n} présent dans le texte')

# Chaque égalité imprimée, centrée ou dans une étape, est recalculée.
expr=re.compile(r'(?<![\d])([\d]+(?:\s*[+×]\s*[\d]+)+)\s*=\s*([\d]+)')
equations=0
for nom,t in [('cours',COURS),('fiche',FICHE),('exercices',EXOS)]:
    clean=t.replace(r'\,','').replace(r'\times','×')
    clean=re.sub(r'(?<=\d)[ \u00a0\u202f](?=\d{3}(?!\d))','',clean)
    for m in expr.finditer(clean):
        egal(int(S.sympify(m[1].replace('×','*'))),int(m[2]),0,nom+' '+m[0])
        equations+=1
    for m in re.finditer(r'(\d+)\s*=\s*(\d+(?:\s*[+×]\s*\d+)+)',clean):
        egal(int(S.sympify(m[2].replace('×','*'))),int(m[1]),0,nom+' '+m[0])
        equations+=1
ok(equations>=15,'toutes les familles de calculs imprimés sont contrôlées')

# Les noms français sont reconstruits sans utiliser WORDS du générateur.
SMALL=['zéro','un','deux','trois','quatre','cinq','six','sept','huit','neuf','dix','onze','douze','treize','quatorze','quinze','seize']
def fr(n):
    if n==1000:return 'mille'
    if n<17:return SMALL[n]
    if n<20:return 'dix-'+SMALL[n-10]
    if n<70:
        tens=['','','vingt','trente','quarante','cinquante','soixante'][n//10]
        return tens+('' if n%10==0 else '-et-un' if n%10==1 else '-'+fr(n%10))
    if n<80:return 'soixante-'+('et-onze' if n==71 else fr(n-60))
    if n<100:return 'quatre-vingt'+('s' if n==80 else '-'+fr(n-80))
    c,r_=divmod(n,100)
    return ('' if c==1 else SMALL[c]+'-')+'cent'+('s' if c>1 and r_==0 else '')+('' if r_==0 else '-'+fr(r_))
for n,mot in FM.WORDS.items():
    ok(fr(n)==mot,f'{n} écriture correcte dans les figures')
for n in [247,502,295,325,107,460,902,427,302,405,614,600,300,80,83,81,91,71,61,51,41,31,21]:
    ok(fr(n) in TOUT.lower(),f'{n} nom présent et exact : {fr(n)}')

# Suites, passages et échanges de toutes les questions concernées.
for seq,start,step in [([397,398,399,400,401],397,1),([598,599,600,601,602],598,1),
                       ([250,350,450,550,650],250,100),([125,225,325,425,525],125,100),
                       ([498,499,500,501],498,1),([140,240,340,440],140,100),
                       ([997,998,999,1000],997,1)]:
    ok(seq==[start+j*step for j in range(len(seq))],f'suite depuis {start}')
for a,b in [(799,800),(999,1000),(599,600),(614,615)]:
    egal(a+1,b,0,'successeur')
egal(10*100,1000,0,'dix centaines')
egal(100*10,1000,0,'cent barres')
egal(10*10,100,0,'dix dizaines')
egal(2*100//10+4,24,0,'dizaines complètes dans 247')

# Les valeurs de chaque réponse sont spécifiées indépendamment du rédacteur.
EXPECTED={
'4957':[[3,2,5],[325],[],[3,300],[335]],
'4958':[[107],[460],[902],[107],[460,902]],
'4959':[[],[],[],[],[508,790]],
'4960':[[],[],[],[],[80,83]],
'4961':[[399,400],[599,601],[800],[1000,999],[599,600]],
'4962':[[450,550,650],[225,325,425,525],[],list(range(0,1001,100)),[]],
'4963':[[427],[],[472],[2,20],[3,100,2,302]],
'4964':[[10],[1000],[],[100],[1000,100]],
'4965':[[],[405],[],[4,5],[]],
'nouveau-1':[[614],[],[604],[604,4,0],[615]]}
blocs=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok(len(blocs)==10,'dix exercices')
for b in blocs:
    ident=re.search(r'^Id: (\S+)',b,re.M)[1]
    etapes=b.split('Étapes:')[1].split('Solution:')[0]
    results=re.findall(r'::: resultat\n(.*?)\n:::',etapes,re.S)
    sol=b.split('Solution:')[1]
    short=re.findall(r'^\d+\. (.*)',sol,re.M)
    ok(results==short,f'{ident} résultats et solutions identiques mot pour mot')
    ok(len(results)==5,f'{ident} cinq résultats')
    for j,(result,nums) in enumerate(zip(results,EXPECTED[ident]),1):
        clean=re.sub(r'(?<=\d)[ \u00a0\u202f](?=\d{3}(?!\d))','',result)
        ok(list(map(int,re.findall(r'\d+',clean)))==nums,f'{ident} Q{j} nombres exacts')
    for sec in re.split(r'^## Question \d+ : ',etapes,flags=re.M)[1:]:
        ok(sec.count('::: etape ')==2,f'{ident} deux étapes distinctes')
        ok(sec.index('::: resultat')<sec.index('::: attention Erreur fréquente'),f'{ident} erreur après résultat')
    ok(etapes.rstrip().endswith(':::'),f'{ident} correction fermée')
    ok('::: retenir' in etapes.rsplit('::: attention Erreur fréquente',1)[-1],f'{ident} retenir en fin')
    ok(len(etapes)>=3000,f'{ident} corrigé assez développé')
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocs]==list(EXPECTED),'identifiants conservés et ordre')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(EXPECTED)-{'nouveau-1'},'aucun identifiant en ligne perdu')

# Géométrie exacte des pièces : même unité graphique pour tous les cubes d'une figure.
ok(len(FM.FIGURES)==29,'29 figures différentes')
for name,specs in FM.SPECS.items():
    pieces=[]
    for rec_ in specs:
        kind=rec_['kind']
        if kind=='piece':
            pieces.append(rec_)
            egal(rec_['w']*rec_['h']/rec_['unit']**2,rec_['value'],6,name+' aire en unités')
        elif kind=='material':
            ok(sum(p['value'] for p in pieces)==rec_['value'],name+' matériel total')
            ok(tuple(rec_[k] for k in ['C','D','U'])==decomposition(rec_['value']),name+' rangs matériel')
            ok(len({p['unit'] for p in pieces})<=1,name+' même unité graphique')
            pieces=[]
        elif kind=='band':
            v=rec_['values'];s=rec_['step']
            ok(all(b-a==s for a,b in zip(v,v[1:])),name+' pas constant')
            ok(all(0<=n<=1000 for n in v),name+' limites CE1')
        elif kind=='table':
            ok(0<=rec_['value']<1000,name+' tableau valide')
        elif kind=='thousand':
            egal(sum(p['value'] for p in pieces),1000,0,name+' mille cubes dessinés')
            ok(len(pieces)==rec_['count']==10,name+' dix plaques')
            pieces=[]
        elif kind=='exchange':
            egal(sum(p['value'] for p in pieces),200,0,name+' deux collections de cent')
            ok([p['value'] for p in pieces]==[100]+[10]*10,name+' échange exact')
            pieces=[]
        elif kind=='indices':
            ok(rec_['values']=={'A':(6,1,4),'B':(6,0,4)},name+' indices identiques au texte')
    if name.endswith('_enonce') or name=='en10_indices':
        ok('otGreenDark' not in FM.FIGURES[name],name+' sans réponse verte')
    if name.endswith('_corrige') or name=='ex10_cor':
        ok('otGreenDark' in FM.FIGURES[name],name+' compléments verts')

plan=json.loads((ICI/'figures/plan.json').read_text(encoding='utf-8'))
for part in ['cours','fiches','exercices']:
    for ident,names in plan[part].items():
        for name in names:
            ok(name in FM.FIGURES,name+' source déclarée')
            ok(len(plan['alt'][name])>=15,name+' texte alternatif')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')>=3,'cours développé et illustré')
ok('::: prerequis' in COURS,'prérequis')
ok('::: objectifs' in FICHE and 'Les 5 erreurs classiques' in FICHE,'fiche complète')
ok(not BLOCS_PYTHON,'aucun programme informatique imposé au CE1')
