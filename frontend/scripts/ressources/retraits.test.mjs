// Règles de renvoi des anciennes adresses des cours gratuits (retraits.mjs).
//   node --test scripts/ressources/retraits.test.mjs
import assert from 'node:assert/strict'
import test from 'node:test'
import { FICHES_PC, HUB_EXERCICES, RACINE_PC, preparerRetraits } from './retraits.mjs'
import { RACINE } from './pages.mjs'

const classe = (slug, cycle, matiere = 'maths') => ({ slug, court: slug, cycle, matiere: { slug: matiere } })
const C3 = classe('3e', 'college')
const C4 = classe('4e', 'college')
const PREM = classe('premiere', 'lycee')
const CM2 = classe('cm2', 'primaire')
const PC3 = classe('3e', 'college', 'physique-chimie')
const PC5 = classe('5e', 'college', 'physique-chimie')
const PCT = classe('terminale', 'lycee', 'physique-chimie')
const ch = (c, slug) => ({ classe: c, slug, titre: slug })

const litteral3 = ch(C3, 'calcul-litteral')
const litteral4 = ch(C4, 'calcul-litteral-et-distributivite')
const second = ch(PREM, 'second-degre')
const algo = ch(PREM, 'algorithmique')
const pourcent4 = ch(C4, 'pourcentages')
const multiples = ch(CM2, 'multiples')
const heure = ch(CM2, 'heure')
const ohm3 = ch(PC3, 'resistance-et-loi-d-ohm')
const son3 = ch(PC3, 'les-signaux-sonores')
const lune5 = ch(PC5, 'ombres-phases-de-la-lune-et-eclipses')
const newton = ch(PCT, 'deuxieme-loi-de-newton')

const pages = [
  { categorie: 'exercices', slug: 'calcul-litteral-3e', section: '3e', titre: 'Exercices 3e', chapitres: [litteral3, litteral4] },
  { categorie: 'exercices', slug: 'calcul-litteral-4e', section: '4e', titre: 'Exercices 4e', chapitres: [litteral4] },
  { categorie: 'formulaire', slug: 'factorisation', titre: 'Factorisation', chapitres: [litteral4, litteral3, second] },
  { categorie: 'formulaire', slug: 'second-degre', titre: 'Second degré', chapitres: [second] },
  { categorie: 'methode', slug: 'calculer-un-pourcentage', titre: 'Pourcentage', chapitres: [pourcent4] },
  { categorie: 'table', slug: 'nombres-premiers', titre: 'Nombres premiers', chapitres: [ch(C3, 'x'), multiples] },
  { categorie: 'physique', slug: 'lois-de-l-electricite', titre: 'Lois de l’électricité', chapitres: [] },
  { categorie: 'physique', slug: 'formules-de-mecanique', titre: 'Formules de mécanique', chapitres: [] },
  { categorie: 'physique', slug: 'formules-physique-chimie-brevet', titre: 'Formules du brevet', titreCourt: 'Formules du brevet', chapitres: [] }
]
const fichesPc = {
  'lois-de-l-electricite': ['3e/resistance-et-loi-d-ohm'],
  'formules-de-mecanique': ['terminale/deuxieme-loi-de-newton']
}
const ficheDeClasse = { '3e': 'formules-physique-chimie-brevet' }
const R = preparerRetraits(pages, { fichesPc, ficheDeClasse })

test('un chapitre va d’abord vers les exercices de sa classe', () => {
  assert.equal(R.pageChapitre(litteral4), `${HUB_EXERCICES}calcul-litteral-4e/`)
  assert.equal(R.pageChapitre(litteral3), `${HUB_EXERCICES}calcul-litteral-3e/`)
})

test('sinon vers le formulaire, la table ou la méthode où il vient le plus tôt', () => {
  assert.equal(R.pageChapitre(second), `${RACINE}formulaires/second-degre/`)
  assert.equal(R.pageChapitre(pourcent4), `${RACINE}methodes/calculer-un-pourcentage/`)
  assert.equal(R.pageChapitre(multiples), `${RACINE}tables/nombres-premiers/`)
})

test('sans page liée : les exercices de la classe, toute la liste, ou l’accueil (primaire)', () => {
  assert.equal(R.pageChapitre(ch(C3, 'inconnu')), `${HUB_EXERCICES}?classe=3e`)
  assert.equal(R.pageChapitre(algo), HUB_EXERCICES)
  assert.equal(R.pageChapitre(heure), RACINE)
})

test('pages de classe et noms des pages d’arrivée', () => {
  assert.equal(R.pageClasse(C4), `${HUB_EXERCICES}?classe=4e`)
  assert.equal(R.pageClasse(PREM), HUB_EXERCICES)
  assert.equal(R.pageClasse(CM2), RACINE)
  assert.equal(R.nom(`${HUB_EXERCICES}?classe=4e`), 'Exercices corrigés de maths')
  assert.equal(R.nom(`${RACINE}formulaires/second-degre/`), 'Second degré')
  assert.equal(R.nom(RACINE), 'Ressources gratuites')
})

test('physique-chimie : la fiche du chapitre, sinon celle de la classe, sinon la rubrique', () => {
  assert.equal(R.pageChapitre(ohm3), `${RACINE_PC}lois-de-l-electricite/`)
  assert.equal(R.pageChapitre(newton), `${RACINE_PC}formules-de-mecanique/`)
  assert.equal(R.pageChapitre(son3), `${RACINE_PC}formules-physique-chimie-brevet/`)
  assert.equal(R.pageChapitre(lune5), RACINE_PC)
  assert.equal(R.pageClasse(PC3), `${RACINE_PC}formules-physique-chimie-brevet/`)
  assert.equal(R.pageClasse(PCT), RACINE_PC)
  assert.equal(R.nom(RACINE_PC), 'Formules de physique-chimie')
  assert.equal(R.nom(`${RACINE_PC}formules-physique-chimie-brevet/`), 'Formules du brevet')
})

test('physique-chimie : la table refuse une fiche absente, un chapitre inconnu ou cité deux fois', () => {
  assert.throws(() => preparerRetraits(pages, { fichesPc: { 'fiche-inconnue': [] }, ficheDeClasse: {} }), /introuvable/)
  assert.throws(() => preparerRetraits(pages, { fichesPc, ficheDeClasse, chapitresPc: [ohm3] }), /inconnu \(terminale\/deuxieme-loi-de-newton\)/)
  assert.throws(() => preparerRetraits(pages, { fichesPc: { ...fichesPc, 'formules-de-mecanique': ['3e/resistance-et-loi-d-ohm'] }, ficheDeClasse }), /deux fois/)
})

test('physique-chimie : la vraie table ne cite chaque chapitre qu’une fois', () => {
  const tous = Object.values(FICHES_PC).flat()
  assert.equal(new Set(tous).size, tous.length)
})
