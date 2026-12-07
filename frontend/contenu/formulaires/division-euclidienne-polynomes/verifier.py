# -*- coding: utf-8 -*-
"""Contrôle du formulaire « Division euclidienne de polynômes ».

1. Recalcule avec sympy chaque division, factorisation et reste cités dans la
   page et dans ses figures.
2. Compare le calculateur (scripts/ressources/outils/division-polynomes.js),
   exécuté avec Node, à sympy sur des milliers de divisions aléatoires à
   coefficients complexes rationnels, et vérifie que l'écriture affichée se
   relit à l'identique.
3. Vérifie que l'exemple affiché sans JavaScript (outils.mjs) est exactement
   ce que calcule le calculateur.

Lancement, depuis frontend/ :  python -X utf8 contenu/formulaires/division-euclidienne-polynomes/verifier.py
"""
import json
import random
import re
import subprocess
from pathlib import Path

from sympy import I, Poly, QQ, Rational, diff, div, expand, factor, symbols

DOSSIER = Path(__file__).resolve().parent
FRONTEND = DOSSIER.parents[2]
X, z = symbols('X z')

# ---------- 1. Bloc d'informations ----------
source = (DOSSIER / 'formulaire.md').read_text(encoding='utf-8')
meta = json.loads(re.match(r'---\s*\n(.*?)\n---', source, re.S)[1])
assert len(meta['titreSeo']) <= 65, len(meta['titreSeo'])
assert 140 <= len(meta['description']) <= 160, len(meta['description'])
assert 5 <= len(meta['faq']) <= 6


def division(a, b, var=X):
    q, r = div(Poly(a, var, domain='QQ_I'), Poly(b, var, domain='QQ_I'))
    return expand(q.as_expr()), expand(r.as_expr())


def verifie(a, b, q, r, var=X):
    assert division(a, b, var) == (expand(q), expand(r)), (a, b, division(a, b, var))
    assert expand(b * q + r - a) == 0
    assert Poly(r, var).degree() < Poly(b, var).degree() or expand(r) == 0


# ---------- 2. Exemples de la page ----------
A = 2*X**4 + 3*X**3 - X**2 + 4*X - 5
B = X**2 + X - 2
verifie(A, B, 2*X**2 + X + 2, 4*X - 1)
# étapes de la division posée (figure division_posee et partie II)
assert expand(A - 2*X**2*B) == X**3 + 3*X**2 + 4*X - 5
assert expand(X**3 + 3*X**2 + 4*X - 5 - X*B) == 2*X**2 + 6*X - 5
assert expand(2*X**2 + 6*X - 5 - 2*B) == 4*X - 1
assert expand(B*(2*X**2 + X + 2)) == 2*X**4 + 3*X**3 - X**2 - 4
assert factor(B) == (X - 1)*(X + 2)
assert A.subs(X, 1) == 3 == (4*X - 1).subs(X, 1) and A.subs(X, -2) == -9 == (4*X - 1).subs(X, -2)
# « une égalité vraie ne suffit pas »
assert expand(B*(2*X**2 + X + 1) + X**2 + 5*X - 3 - A) == 0

# Horner et équation de degré 3 (parties III et IV, figures horner et racines)
P = z**3 - 3*z**2 + 4*z - 2
verifie(P, z - 1, z**2 - 2*z + 2, 0, z)
assert P.subs(z, 1) == 0
assert expand((z - 1)*(z - 1 - I)*(z - 1 + I) - P) == 0
assert (-2)**2 - 4*1*2 == -4
assert all(expand(P.subs(z, s)) == 0 for s in (1, 1 + I, 1 - I))

# Division complexe (partie V, figure division_posee_complexe)
Ac = X**3 + 2*I*X**2 - X + 3
Bc = X**2 + I*X + 1
verifie(Ac, Bc, X + I, -X + 3 - I)
assert expand(Ac - X*Bc) == expand(I*X**2 - 2*X + 3)
assert expand(I*Bc) == expand(I*X**2 - X + I)
# Horner en a = i
Ah = X**3 + (1 - 2*I)*X**2 + (3 - I)*X + 2*I
verifie(Ah, X - I, X**2 + (1 - I)*X + 4, 6*I)
assert expand(1*I + (1 - 2*I)) == 1 - I and expand((1 - I)*I) == 1 + I
assert expand((3 - I) + (1 + I)) == 4 and expand(Ah.subs(X, I)) == 6*I
assert expand(1/(1 + I) - (1 - I)/2) == 0

# Restes sans poser la division (partie VI, figure reste_graphique)
for n in range(0, 40):
    verifie(X**n, (X - 1)*(X - 2), div(X**n, (X - 1)*(X - 2), X)[0], (2**n - 1)*X + 2 - 2**n)
    if n >= 1:
        q = div(X**n, (X - 1)**2, X)[0]
        verifie(X**n, (X - 1)**2, q, n*X + 1 - n)
verifie(X**4, (X - 1)*(X - 2), div(X**4, (X - 1)*(X - 2), X)[0], 15*X - 14)
assert 15*1 - 14 == 1 and 15*2 - 14 == 16
t = 4*(X - 1) + 1                                        # tangente à x^4 en 1
assert expand(t) == 4*X - 3 and diff(X**4, X).subs(X, 1) == 4
assert 103 == 4*25 + 3 and I**103 == -I and (-I)**103 == I
verifie(X**103, X**2 + 1, div(Poly(X**103, X), Poly(X**2 + 1, X))[0].as_expr(), -X)

# Cas particuliers (partie VII) et entraînement (partie VIII)
verifie(X + 3, X**2 + 1, 0, X + 3)
verifie(2*X**2 + 4, 2, X**2 + 2, 0)
verifie(X**2 - 1, X + 1, X - 1, 0)
verifie(X**2 + 1, X - 2, X + 2, 5)
verifie(X**3 + 2*X**2 - X + 1, X - 1, X**2 + 3*X + 2, 3)
verifie(X**4 + 1, X**2 + 1, X**2 - 1, 2)
verifie(X**3, X - I, X**2 + I*X - 1, -I)
print('Exemples de la page : tous recalculés.')

# ---------- 3. Calculateur (Node) contre sympy ----------
HARNAIS = r"""
import fs from 'node:fs'
import { divisionPolynomesHtml } from './scripts/ressources/division-polynomes.mjs'
globalThis.window = {}
eval(fs.readFileSync('scripts/ressources/outils/division-polynomes.js', 'utf8'))
const T = window.OTDivPoly
const cas = JSON.parse(fs.readFileSync(0, 'utf8'))
const f = (x) => x[0] + '/' + x[1]
const coefs = (p) => p.map((c) => [f(c.r), f(c.i)])
const sortie = cas.map(([a, b]) => {
  // Le calcul complet de la page (aperçus, rendu HTML) ne doit jamais échouer.
  const r = T.construire(a, b, 'complexe')
  if (r.erreur) return { erreur: r.erreur }
  T.resultatHtml(r)
  // L'écriture affichée doit se relire à l'identique.
  const textes = [T.pTxt(r.Q, 'X'), T.pTxt(r.R, 'X')]
  const relu = textes.map((t) => T.lire(t))
  if (relu.some((l) => !l || l.erreur)) return { erreur: 'relecture : ' + textes.join(' | ') }
  return { A: coefs(r.A), B: coefs(r.B), Q: coefs(r.Q), R: coefs(r.R), relu: relu.map((l) => coefs(l.p)) }
})
// Exemples proposés par le calculateur, dans leur mode.
const exemples = []
for (const mode of ['reel', 'complexe']) for (const [lib, a, b] of T.EXEMPLES[mode]) {
  const r = T.construire(a, b, mode)
  exemples.push({ mode, lib, a, b, erreur: r.erreur || null })
}
// Mode réel : le nombre i est refusé avec un message clair.
const refus = T.construire('X^2 + i', 'X', 'reel')
// Page sans JavaScript : contient le résultat calculé du premier exemple.
const [, a0, b0] = T.EXEMPLES.reel[0]
const statique = divisionPolynomesHtml().includes(T.resultatHtml(T.construire(a0, b0, 'reel')))
console.log(JSON.stringify({ sortie, exemples, refus: { erreur: refus.erreur, vers: refus.versComplexe }, statique }))
"""


def fraction(s):
    n, d = s.split('/')
    return Rational(int(n), int(d))


def poly_js(coefs):
    return expand(sum((fraction(r) + I*fraction(i)) * X**k for k, (r, i) in enumerate(coefs)))


def nombre_txt(c):
    """Écriture d'un coefficient pour la saisie du calculateur."""
    c = Rational(c)
    return f'{c.p}/{c.q}' if c.q != 1 else str(c.p)


def poly_txt(coefs):
    morceaux = []
    for k, (a, b) in enumerate(coefs):
        if a == 0 and b == 0:
            continue
        coef = f'({nombre_txt(a)}+({nombre_txt(b)})i)'
        morceaux.append(coef + ('' if k == 0 else 'X' if k == 1 else f'X^{k}'))
    return ' + '.join(morceaux) or '0'


random.seed(2026)
CAS, ATTENDUS = [], []
valeurs = [0, 0, 1, -1, 2, -3, Rational(1, 2), Rational(-5, 3), 7]
for _ in range(2000):
    da, db = random.randint(0, 7), random.randint(0, 4)
    reel = random.random() < .4
    ca = [(random.choice(valeurs), 0 if reel else random.choice(valeurs)) for _ in range(da + 1)]
    cb = [(random.choice(valeurs), 0 if reel else random.choice(valeurs)) for _ in range(db + 1)]
    if cb[-1] == (0, 0):
        cb[-1] = (1, 0)
    a, b = poly_txt(ca), poly_txt(cb)
    CAS.append([a, b])
    pa = expand(sum((x + I*y) * X**k for k, (x, y) in enumerate(ca)))
    pb = expand(sum((x + I*y) * X**k for k, (x, y) in enumerate(cb)))
    ATTENDUS.append((pa, pb))
# Écritures libres, comme les élèves les tapent.
LIBRES = [('2X⁴ + 3X³ − X² + 4X − 5', 'X² + X − 2', A, B),
          ('(X-1)(X+2)(X-3)', 'x - 1', (X - 1)*(X + 2)*(X - 3), X - 1),
          ('X^5 - 1', '(X-1)^2', X**5 - 1, (X - 1)**2),
          ('1/2X^2 + 0,5', '2X + i', X**2/2 + Rational(1, 2), 2*X + I),
          ('(1+i)X^3 - iX + 2', '(2-i)X^2 + 1', (1 + I)*X**3 - I*X + 2, (2 - I)*X**2 + 1),
          ('z^3 - 3z^2 + 4z - 2', 'z - 1', X**3 - 3*X**2 + 4*X - 2, X - 1),
          ('X^2·(3 − 2i) ÷ 4', '−X', (3 - 2*I)*X**2/4, -X)]
for a, b, pa, pb in LIBRES:
    CAS.append([a, b])
    ATTENDUS.append((expand(pa), expand(pb)))

def parse_expr(t):
    from sympy.parsing.sympy_parser import parse_expr as pe, standard_transformations, implicit_multiplication_application, convert_xor
    t = t.replace('−', '-').replace('⁵', '^5').replace('²', '^2')
    return expand(pe(t, transformations=standard_transformations + (implicit_multiplication_application, convert_xor),
                     local_dict={'X': X, 'i': I}))


EXEMPLES_JS = json.loads(subprocess.run(['node', '--input-type=module', '-e',
    "globalThis.window={};eval(require('fs').readFileSync('scripts/ressources/outils/division-polynomes.js','utf8'));console.log(JSON.stringify(window.OTDivPoly.EXEMPLES))".replace("require('fs')", "(await import('node:fs'))")],
    cwd=FRONTEND, capture_output=True, text=True, encoding='utf-8', check=True).stdout)
for mode in ('reel', 'complexe'):
    for _, a, b in EXEMPLES_JS[mode]:
        CAS.append([a, b])
        ATTENDUS.append((parse_expr(a), parse_expr(b)))

res = subprocess.run(['node', '--input-type=module', '-e', HARNAIS], cwd=FRONTEND, input=json.dumps(CAS),
                     capture_output=True, text=True, encoding="utf-8")
if res.returncode:
    raise SystemExit(res.stderr[-3000:])
donnees = json.loads(res.stdout)
for (a, b), attendu, s in zip(CAS, ATTENDUS, donnees['sortie']):
    assert not s.get('erreur'), (a, b, s.get('erreur'))
    pa, pb = poly_js(s['A']), poly_js(s['B'])
    assert (pa, pb) == attendu, (a, b)
    q, r = division(pa, pb)
    assert (poly_js(s['Q']), poly_js(s['R'])) == (q, r), (a, b)
    assert [poly_js(x) for x in s['relu']] == [q, r], (a, b)
print(f'Calculateur : {len(CAS)} divisions identiques à sympy, écritures relues à l’identique.')

for ex in donnees['exemples']:
    assert not ex['erreur'], ex
    q, r = division(parse_expr(ex['a']), parse_expr(ex['b']))
    s = next(x for (a, b), x in zip(CAS, donnees['sortie']) if (a, b) == (ex['a'], ex['b']))
    assert (poly_js(s['Q']), poly_js(s['R'])) == (q, r), ex
print(f"Les {len(donnees['exemples'])} exemples proposés par le calculateur : justes.")
assert donnees['refus']['vers'] and 'réel' in donnees['refus']['erreur'], donnees['refus']
assert donnees['statique']
print('Mode réel : i refusé avec un message ; page sans JavaScript : résultat de l’exemple présent.')
print(f'Titre SEO : {len(meta["titreSeo"])} caractères ; description : {len(meta["description"])} caractères.')
