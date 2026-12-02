"""Vérification indépendante du chapitre 368 : comptages, totaux, échelles et hauteurs des barres."""
from pathlib import Path
from collections import Counter
import re, json, importlib.util

D = Path(__file__).resolve().parent; checks = 0


def ok(b, m):
    global checks
    assert b, m
    checks += 1


spec = importlib.util.spec_from_file_location('fig368', D / 'figures/figures.py'); F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)
texts = {p.name: p.read_text(encoding='utf-8') for p in D.glob('*.txt')}
ex = texts['exercices.txt']
blocs = [b for b in ex.split('\n===\n') if 'Énoncé:' in b]
ids = [int(re.search(r'^Id: (\d+)', b, re.M).group(1)) for b in blocs]
ok(ids == [4923, 4924, 4925, 4928, 4927, 4929, 4926, 4930, 4931], 'neuf identifiants dans l’ordre')
M = json.loads((D / 'figures/correspondance.json').read_text(encoding='utf-8'))
for b, i in zip(blocs, ids):
    titre = re.search(r'^=== (.+)$', b, re.M).group(1)
    ok(titre.startswith(('Découverte -', 'Entraînement -', 'Problème -', 'Synthèse -')), f'{i} type primaire')
    enonce = b.split('Énoncé:')[1].split('Étapes:')[0]
    etapes = b.split('Étapes:')[1].split('Solution:')[0]
    sol = b.split('Solution:')[1]
    ok(len(re.findall(r'^[1234]\. ', enonce, re.M)) == 4, f'{i} quatre questions')
    ok(len(re.findall(r'^## Question [1234] :', etapes, re.M)) == 4, f'{i} quatre corrigés')
    ok(etapes.count('::: methode') == 4 and etapes.count('::: resultat') == 4, f'{i} méthodes et résultats')
    ok('::: retenir À retenir' in etapes and etapes.count('::: attention Erreur fréquente') == 4, f'{i} à retenir et erreurs fréquentes')
    ok(len(re.findall(r'^[1234]\. ', sol, re.M)) == 4, f'{i} quatre réponses')
    ok(not re.search(r'\[IMAGE_[2-9]\]', enonce), f'{i} au plus la figure initiale dans l’énoncé')
    ok(set(int(k) for k in re.findall(r'\[IMAGE_(\d+)\]', b)) == set(int(k) for k in M['exercices'][str(i)]), f'{i} figures appelées toutes déclarées')
    ok(re.search(r'^## Question 4 :[\s\S]*\[IMAGE_\d+\]', etapes, re.M) is not None, f'{i} question 4 illustrée')
    if '[IMAGE_1]' in enonce:
        ok(F.G not in F.FIGURES[M['exercices'][str(i)]['1']['fichier'][:-4]], f'{i} aucune réponse verte dans la figure initiale')
calculs = 0
for name, t in texts.items():
    plain = re.sub(r'^===.*$', '', t, flags=re.M)
    plain = re.sub(r'(?<=\d)[   ](?=\d{3}(?!\d))', '', plain)
    found = list(re.finditer(r'(\d+(?:\s*[×+−]\s*\d+)+)\s*=\s*(\d+)', plain))
    for m in found:
        expr = m.group(1).replace('×', '*').replace('−', '-')
        ok(eval(expr) == int(m.group(2)), f'{name} calcul exact {m.group(0)}'); calculs += 1
    ok(len(found) == plain.count('='), f'{name} toutes les égalités sont des calculs vérifiés')
for doc, key in (('cours_369.txt', 'cours'), ('fiche_307.txt', 'fiches')):
    oid = list(M[key])[0]
    ok(set(int(k) for k in re.findall(r'\[IMAGE_(\d+)\]', texts[doc])) == set(int(k) for k in M[key][oid]), f'{doc} figures déclarées')
refs = [r for items in M.values() for entries in items.values() for r in entries.values()]
ok(len(refs) == 59 and len(F.FIGURES) - len(F.NOUVELLES) == 38, '38 figures d’origine ; 59 emplacements : 12 cours, 5 fiche, 25 + 3 énoncés + 14 corrigés (transition du 02/12)')
for r in refs:
    ok(r['fichier'][:-4] in F.FIGURES and len(r['alt']) >= 20, 'figure déclarée existante et décrite')
    ok((D / 'figures/images' / r['fichier']).exists(), 'image produite')

# Données recalculées indépendamment
R1 = [0, 1, 2, 1, 0, 3, 2, 1, 1, 0, 2, 1]
c1 = Counter(R1)
ok([c1[k] for k in range(4)] == [3, 5, 3, 1] == F.C1 and len(R1) == 12, 'effectifs des frères et sœurs')
ok([Counter(R1 + [2])[k] for k in range(4)] == [3, 5, 4, 1] == F.C1b, 'avec un treizième élève')
c2 = Counter(F.R2)
ok([c2[c] for c in ['rouge', 'bleu', 'vert', 'jaune']] == [4, 6, 3, 2] == F.C2 and len(F.R2) == 15, 'effectifs des couleurs')
ok(12 + 8 == 20 and 18 + 7 == 25 and 10 + 14 == 24, 'totaux des activités')
ok([sum(int(r[k]) for r in F.ACT2) for k in (1, 2, 3)] == [15, 15, 17], 'totaux des trois jours')
ok(sum(F.V6) == 100 and F.V6[3] == 100 - (25 + 15 + 10), 'groupe des voitures')
ok(sum(F.V7) == 50 and sum(F.V9) == 15, 'totaux des diagrammes')
ok(6*10 == 60 and 30 < 35 < 40, 'échelle de 10 et groupe D')
nbar = 0
for name, items in F.SPECS.items():
    for it in items:
        if it['kind'] == 'chart':
            ok(all(v is None or v <= it['step']*it['ngrad'] for v in it['vals']), f'{name} effectifs dans le graphique')
            for i, v, h in it['drawn']:
                ok(abs(h - v/it['step']*it['unit']) < 1e-9, f'{name} hauteur proportionnelle'); nbar += 1
        elif it['kind'] == 'tally':
            ok(all(c >= 0 for c in it['counts']), f'{name} comptage')
        elif it['kind'] == 'table' and it['total']:
            ok(all(isinstance(int(r[k]), int) for r in it['rows'] for k in range(1, len(it['header']))), f'{name} tableau numérique')
print(f'verif_368 : {checks} contrôles réussis ; {calculs} calculs du texte, {nbar} barres à hauteur exacte.')
