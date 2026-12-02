"""Vérification indépendante du chapitre 367 : symétriques recalculés, axes et non-axes contrôlés."""
from pathlib import Path
from fractions import Fraction as Fr
import re, json, importlib.util

D = Path(__file__).resolve().parent; checks = 0


def ok(b, m):
    global checks
    assert b, m
    checks += 1


spec = importlib.util.spec_from_file_location('fig367', D / 'figures/figures.py'); F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)


def refl(p, axis):
    """Réflexion recalculée en fractions exactes (indépendante du module des figures)."""
    x, y = Fr(p[0]).limit_denominator(1000), Fr(p[1]).limit_denominator(1000)
    if axis[0] == 'v':
        return (2*Fr(axis[1]).limit_denominator(1000) - x, y)
    if axis[0] == 'h':
        return (x, 2*Fr(axis[1]).limit_denominator(1000) - y)
    (ax, ay), (bx, by) = [tuple(Fr(c).limit_denominator(1000) for c in q) for q in (axis[1], axis[2])]
    dx, dy = bx - ax, by - ay; t = ((x-ax)*dx + (y-ay)*dy) / (dx*dx + dy*dy)
    return (2*(ax + t*dx) - x, 2*(ay + t*dy) - y)


def same(p, q):
    return abs(float(p[0]) - float(q[0])) < 1e-9 and abs(float(p[1]) - float(q[1])) < 1e-9


def same_set(A, B):
    return len(A) == len(B) and all(any(same(a, b) for b in B) for a in A)


texts = {p.name: p.read_text(encoding='utf-8') for p in D.glob('*.txt')}
ex = texts['exercices.txt']
blocs = [b for b in ex.split('\n===\n') if 'Énoncé:' in b]
ids = [int(re.search(r'^Id: (\d+)', b, re.M).group(1)) for b in blocs]
ok(ids == [4916, 4915, 4914, 4919, 4917, 4920, 4918, 4922, 4921], 'neuf identifiants dans l’ordre')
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
    ok('::: retenir À retenir' in etapes, f'{i} à retenir')
    ok(etapes.count('::: attention Erreur fréquente') == 4, f'{i} une erreur fréquente par question')
    ok(len(re.findall(r'^[1234]\. ', sol, re.M)) == 4, f'{i} quatre réponses')
    ok('[IMAGE_1]' in enonce and not re.search(r'\[IMAGE_[2-9]\]', enonce), f'{i} seule la figure initiale dans l’énoncé')
    n_img = set(int(k) for k in re.findall(r'\[IMAGE_(\d+)\]', b))
    ok(n_img == set(int(k) for k in M['exercices'][str(i)]), f'{i} figures appelées toutes déclarées')
    ok(re.search(r'^## Question 4 :[\s\S]*\[IMAGE_\d+\]', etapes, re.M) is not None, f'{i} question 4 illustrée')
    ok(F.G not in F.FIGURES[M['exercices'][str(i)]['1']['fichier'][:-4]], f'{i} aucune réponse verte dans la figure initiale')
for name, t in texts.items():
    ok('=' not in re.sub(r'^===.*$', '', t, flags=re.M), f'{name} aucune égalité à vérifier')
    ok(not re.search(r'\bseconde', t), f'{name} vocabulaire CE2')
cours = texts['cours_368.txt']
ok(set(int(k) for k in re.findall(r'\[IMAGE_(\d+)\]', cours)) == set(int(k) for k in M['cours']['368']), 'figures du cours déclarées')
ok(set(int(k) for k in re.findall(r'\[IMAGE_(\d+)\]', texts['fiche_306.txt'])) == set(int(k) for k in M['fiches']['306']), 'figures de la fiche déclarées')
refs = [r for items in M.values() for entries in items.values() for r in entries.values()]
ok(len(refs) == 59 and len(F.FIGURES) - len(F.NOUVELLES) == 43, '43 figures d’origine ; 59 emplacements : 12 cours, 5 fiche, 30 + 12 exercices (transition du 02/12)')
for r in refs:
    ok(r['fichier'][:-4] in F.FIGURES and len(r['alt']) >= 20, 'figure déclarée existante et décrite')
    ok((D / 'figures/images' / r['fichier']).exists(), 'image produite')

nref = naxes = nnon = 0
for name, items in F.SPECS.items():
    for it in items:
        k = it['kind']
        if k == 'reflect':
            ax = it['axis']
            for p, q in it['pairs']:
                ok(same(refl(p, ax), q), f'{name} symétrique exact de {p}')
                if ax[0] == 'v':
                    ok(q[1] == p[1] and abs(q[0] - ax[1]) == abs(p[0] - ax[1]), f'{name} même ligne, même distance')
                    ok((p[0] - ax[1]) * (q[0] - ax[1]) <= 0, f'{name} de l’autre côté')
                if ax[0] == 'h':
                    ok(q[0] == p[0] and abs(q[1] - ax[1]) == abs(p[1] - ax[1]), f'{name} même colonne, même distance')
                    ok((p[1] - ax[1]) * (q[1] - ax[1]) <= 0, f'{name} de l’autre côté')
                ok(all(float(c).is_integer() for c in q), f'{name} point sur un nœud du quadrillage')
                nref += 1
        elif k == 'axes':
            for a, bb in it['axes']:
                img = [refl(p, ('l', a, bb)) for p in it['pts']]
                ok(same_set(img, it['pts']), f'{name} l’axe superpose la figure')
                naxes += 1
        elif k == 'nonaxe':
            img = [refl(p, ('l',) + tuple(it['line'])) for p in it['pts']]
            ok(all(same(a, bb) for a, bb in zip(img, it['image'])), f'{name} figure repliée exacte')
            ok(not same_set(img, it['pts']), f'{name} le pli n’est pas un axe')
            nnon += 1
        elif k == 'wrong':
            ok(not same(refl(it['p'], it['axis']), it['wrong']), f'{name} le point proposé est bien faux')
# Nombres d'axes annoncés
ok(len([1 for it in F.SPECS['ex4915_corrige'] if it['kind'] == 'axes'][0:1]) == 1 and len(F.SQ_AXES) == 4, 'quatre axes du carré')
ok(len(F.RECT_AXES) == 2, 'deux axes du rectangle')
# Données des énoncés recalculées
ok(refl((1, 4), ('v', 4)) == (7, 4) and refl((3, 2), ('v', 4)) == (5, 2), '4916 : B à 3 carreaux, C à 1 carreau')
ok(refl((2, 7), ('h', 4)) == (2, 1) and refl((4, 5), ('h', 4)) == (4, 3), '4919 : B à 3, C à 1 carreau')
ok(refl((1, 6), ('h', 4)) == (1, 2) and refl((3, 5), ('h', 4)) == (3, 3) and refl((5, 1), ('h', 4)) == (5, 7), '4917 : distances 2, 1, 3')
ok(refl((1, 3), ('v', 4)) == (7, 3) and abs(6 - 4) == 2, '4922 : P à 3 carreaux, Q de Lina à 2')
ok(refl((2, 4), ('v', 4)) == (6, 4), '4922 : R à 2 carreaux, même ligne')
ok(refl((1, 4), ('v', 3)) == (5, 4) and refl((4, 1), ('v', 3)) == (2, 1), '4918 : C à 2, D à 1 carreau')
print(f'verif_367 : {checks} contrôles réussis ; {nref} symétriques recalculés, {naxes} axes et {nnon} plis non-axes vérifiés.')
