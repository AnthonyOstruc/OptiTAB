// Recherche de la liste des exercices corrigés (filtre-exercices.js).
//   node --test scripts/ressources/filtre-exercices.test.mjs
// Les derniers tests lisent la vraie page générée (.ressources-local, ou dist)
// et sont sautés si elle n'existe pas encore.
import assert from 'node:assert/strict'
import fs from 'node:fs'
import test from 'node:test'
import vm from 'node:vm'

const bac = { window: {} }
vm.createContext(bac)
vm.runInContext(fs.readFileSync(new URL('./filtre-exercices.js', import.meta.url), 'utf8'), bac)
const F = bac.window.OTFiltreEx

test('mots : accents, mots vides, classes, terminaisons', () => {
  assert.deepEqual([...F.mots('Exercices corrigés de Factorisation en 3ème (PDF)')], ['factoris', '3e'])
  assert.deepEqual([...F.mots('factoriser')], ['factoris'])
  assert.deepEqual([...F.mots('Développer et réduire')], ['developp', 'reduir'])
  assert.deepEqual([...F.mots('première')], ['1re'])
  assert.deepEqual([...F.mots('nombres premiers')], ['nombr', 'premier'])
  assert.deepEqual([...F.mots('Équations')], ['equation'])
  assert.deepEqual([...F.mots('exercice corrigé')], [])
})

test('distance d’une lettre', () => {
  assert.ok(F.proche('pythagor', 'pithagor'))
  assert.ok(F.proche('developp', 'devlopp'))
  assert.ok(F.proche('angle', 'angles'))
  assert.ok(!F.proche('factor', 'facteu'))
  assert.ok(!F.proche('aire', 'arbre'))
})

const INDEX = F.preparer([
  { slug: 'a', s: '3e', c: '3e brevet', k: 'Calcul littéral 3e identités remarquables', x: [['exercice-1', 'Exercice 1 : Développer', 'Simple distributivité'], ['exercice-2', 'Exercice 2 : Factoriser', 'Facteur commun']] },
  { slug: 'b', s: '6e', c: '6e', k: 'Périmètres et aires 6e', x: [['exercice-1', 'Exercice 1 : Le rectangle', 'Longueur et largeur'], ['exercice-2', 'Exercice 2 : Le disque', 'Rayon et diamètre']] }
])
const voir = (q, classe = '') => [...F.chercher(INDEX, q, classe)].map((r) => ({ ...r, exos: [...r.exos].map((x) => x.id) }))

test('une méthode trouve sa page et l’exercice ciblé', () => {
  const [a, b] = voir('factorisation')
  assert.ok(a.trouvee && !b.trouvee)
  assert.deepEqual(a.exos, ['exercice-2'])
})

test('un mot du titre trouve la page sans cibler tous ses exercices', () => {
  const [a] = voir('calcul littéral')
  assert.ok(a.trouvee)
  assert.deepEqual(a.exos, [])
})

test('les mots des exercices comptent pour la page, la classe pour l’exercice', () => {
  const [a] = voir('facteur commun')
  assert.ok(a.trouvee)
  assert.deepEqual(a.exos, ['exercice-2'])
  assert.deepEqual(voir('factoriser 3e')[0].exos, ['exercice-2'])
  assert.deepEqual(voir('diamètre 6ème')[1].exos, ['exercice-2'])
})

test('faute de frappe, classe, plusieurs mots', () => {
  assert.ok(voir('devlopper')[0].trouvee)
  assert.ok(voir('aires 6ème')[1].trouvee && !voir('aires 3e')[1].trouvee)
  assert.ok(!voir('thalès')[0].trouvee && !voir('thalès')[1].trouvee)
  const [, b] = voir('disque', '3e')
  assert.ok(b.trouvee && !b.classe)
})

test('exercices du supérieur : une page a plusieurs niveaux (MPSI, PCSI, L1…)', () => {
  const sup = F.preparer([
    { slug: 't', s: ['MPSI', 'PCSI', 'L1'], c: 'thermodynamique MPSI PCSI L1', k: 'Thermodynamique premier principe', x: [['exercice-1', 'Exercice 1 : Gaz parfait', 'Travail et chaleur']] },
    { slug: 'o', s: ['MP', 'L2'], c: 'analyse MP L2', k: 'Topologie boules ouverts fermés', x: [['exercice-1', 'Exercice 1 : Normes', 'Boules unités']] }
  ])
  const dans = (classe) => [...F.chercher(sup, '', classe)].filter((r) => r.classe).map((r) => r.slug)
  assert.deepEqual(dans('PCSI'), ['t'])
  assert.deepEqual(dans('L2'), ['o'])
  assert.deepEqual(dans(''), ['t', 'o'])
  assert.deepEqual(dans('BTS'), [])
  const [t] = [...F.chercher(sup, 'gaz parfait', 'L1')]
  assert.ok(t.trouvee && t.classe)
})

// La vraie page de liste : l'index produit à la construction.
const pages = ['.ressources-local', 'dist'].map((d) => new URL(`../../${d}/ressources-gratuites/exercices-corriges/index.html`, import.meta.url))
const page = pages.find((u) => fs.existsSync(u))
const vrai = page && F.preparer(JSON.parse(fs.readFileSync(page, 'utf8').match(/<script type="application\/json" id="ex-index">([\s\S]*?)<\/script>/)[1]))
const trouvees = (q, classe = '') => [...F.chercher(vrai, q, classe)].filter((r) => r.trouvee && r.classe).map((r) => r.slug)

test('vraie page : les exemples de la case de recherche trouvent tous une page', { skip: !page }, () => {
  const html = fs.readFileSync(page, 'utf8')
  const exemples = html.match(/placeholder="Une méthode : ([^"]+)…"/)[1].split(', ')
  for (const q of exemples) assert.ok(trouvees(q).length > 0, `« ${q} » ne trouve rien`)
})

test('vraie page : recherches courantes', { skip: !page }, () => {
  assert.ok(trouvees('PGCD').includes('arithmetique-3e'))
  assert.ok(trouvees('fraction irréductible').includes('arithmetique-3e'))
  assert.ok(trouvees('nombres premiers').includes('arithmetique-3e'))
  assert.ok(trouvees('identité remarquable').includes('calcul-litteral-3e'))
  assert.ok(trouvees('angles alternes-internes').includes('angles-5e'))
  assert.ok(trouvees('périmètre').includes('perimetres-aires-6e'))
  assert.ok(trouvees('suites géométriques').includes('suites-terminale'))
  // « première » est la classe : elle trouve les pages de Première, jamais les nombres premiers.
  const premiere = trouvees('première')
  assert.ok(!premiere.includes('arithmetique-3e'), '« première » ne doit pas trouver les nombres premiers')
  assert.ok(premiere.every((s) => vrai.find((p) => p.slug === s).s === 'premiere'), '« première » ne doit trouver que des pages de Première')
  if (vrai.some((p) => p.s === 'premiere')) assert.ok(premiere.length > 0, '« première » doit trouver les pages de Première')
  assert.deepEqual(trouvees('exercice corrigé pdf').length, vrai.length, 'des mots vides montrent tout')
  assert.ok(trouvees('factoriser', '3e').every((s) => vrai.find((p) => p.slug === s).s === '3e'))
})
