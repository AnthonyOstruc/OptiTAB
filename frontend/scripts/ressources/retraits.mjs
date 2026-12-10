// Cours gratuits retirés le 07/12/2026 (décision du propriétaire) : d'abord les maths,
// puis la physique-chimie. Les cours complets sont sur la plateforme ; restent en
// accès libre les exercices corrigés par thème, les formulaires, les tables, les
// méthodes, les fiches de formules de physique-chimie et la maternelle.
//
// Chaque ancienne adresse (classe, cours, fiche, exercices) devient une page de
// redirection vers la page gratuite la plus proche.
//
// Maths, dans cet ordre :
//   1. la page d'exercices corrigés de la même classe liée au chapitre (champ chapitresLies) ;
//   2. le formulaire, la table, la méthode, l'opération, la fiche ou le sujet lié au chapitre ;
//   3. une page d'exercices corrigés d'une autre classe liée au chapitre ;
//   4. au collège et au lycée : les exercices corrigés de la classe (ou toute la liste) ;
//   5. sinon (école primaire, CP retiré) : l'accueil des ressources gratuites.
// Entre deux pages liées, la mieux placée est celle où le chapitre vient le plus tôt
// dans chapitresLies (les premiers sont les chapitres principaux), puis la plus ciblée.
//
// Physique-chimie : la fiche de la rubrique qui traite le sujet du chapitre (table
// FICHES_PC ci-dessous) ; sinon, en 3e, les formules du brevet (tout le programme de
// l'année) ; sinon la rubrique Physique-chimie.
import { RACINE, urlCours, urlExercices, urlFiche } from './pages.mjs'
import { RUBRIQUES, urlFormulaire } from './formulaires.mjs'

export const HUB_EXERCICES = RUBRIQUES.exercices.racine
export const RACINE_PC = RUBRIQUES.physique.racine

// Fiche de physique-chimie (dossier de contenu/physique-chimie/) → anciens chapitres
// « classe/chapitre » qu'elle remplace. Choix fait d'après les parties de chaque fiche
// (07/12/2026). Un chapitre ne figure qu'une fois ; generer.mjs vérifie que chaque
// fiche et chaque chapitre existent.
export const FICHES_PC = {
  'lois-de-l-electricite': [
    '5e/le-circuit-electrique', '5e/circuits-en-serie-et-en-derivation',
    '4e/l-intensite-du-courant-electrique', '4e/la-tension-electrique',
    '3e/circuits-electriques-intensite-et-tension', '3e/puissance-et-energie-electriques',
    'seconde/signaux-et-capteurs',
    'premiere/energie-et-puissance-electriques',
    'terminale/circuit-rc-et-capteurs-capacitifs'
  ],
  'masse-volumique-des-materiaux': [
    '5e/masse-et-volume',
    '4e/la-masse-volumique', '4e/l-air-qui-nous-entoure',
    '3e/melanges-solutions-et-masse-volumique',
    'seconde/corps-purs-et-melanges',
    'premiere/description-d-un-fluide-au-repos',
    'terminale/ecoulement-des-fluides'
  ],
  'tableau-periodique': [
    '4e/atomes-molecules-et-equations-de-reaction',
    '3e/atomes-molecules-et-transformations-chimiques', '3e/les-constituants-de-l-atome',
    'seconde/le-modele-de-l-atome', 'seconde/vers-des-entites-plus-stables',
    'premiere/schemas-de-lewis-geometrie-et-polarite'
  ],
  'ions-courants': [
    '3e/les-ions-et-le-ph', '3e/acides-bases-et-metaux'
  ],
  'quantite-de-matiere-concentration': [
    'seconde/solutions-aqueuses', 'seconde/compter-les-entites-la-mole', 'seconde/transformations-chimiques',
    'premiere/composition-d-un-systeme-chimique', 'premiere/absorbance-et-dosage-par-etalonnage',
    'premiere/titrages-colorimetriques', 'premiere/syntheses-organiques',
    'terminale/methodes-physiques-d-analyse', 'terminale/titrages-ph-metriques-et-conductimetriques',
    'terminale/cinetique-chimique', 'terminale/equilibre-chimique-et-sens-d-evolution',
    'terminale/strategies-de-synthese-organique'
  ],
  'formules-de-mecanique': [
    'seconde/decrire-un-mouvement', 'seconde/modeliser-une-action-par-une-force', 'seconde/le-principe-d-inertie',
    'premiere/interactions-fondamentales-et-champs', 'premiere/forces-et-variation-de-la-vitesse',
    'terminale/decrire-un-mouvement', 'terminale/deuxieme-loi-de-newton',
    'terminale/mouvement-dans-un-champ-uniforme', 'terminale/mouvement-dans-un-champ-de-gravitation'
  ],
  // Travail, énergie potentielle et énergie mécanique : seule fiche qui les traite (partie III).
  'formulaire-mecanique-prepa': [
    'premiere/travail-et-energie-cinetique', 'premiere/energie-potentielle-et-energie-mecanique'
  ],
  'unites-si-constantes-physiques': [
    'seconde/mesure-et-incertitudes', 'premiere/mesures-et-incertitudes', 'terminale/mesures-et-incertitudes',
    'premiere/lumiere-ondes-et-photons', 'terminale/photons-et-effet-photoelectrique',
    'terminale/modele-du-gaz-parfait',
    // Données astronomiques et terrestres (partie VII).
    '5e/le-systeme-solaire', '4e/l-univers-et-le-systeme-solaire'
  ],
  // Exercices corrigés sur la loi d'Ohm (09/12/2026) : les deux chapitres « loi d'Ohm » du collège.
  'loi-d-ohm-exercices-corriges': [
    '4e/la-resistance-electrique-et-la-loi-d-ohm', '3e/resistance-et-loi-d-ohm'
  ],
  // Exercices corrigés sur le tableau d'avancement (09/12/2026) : le chapitre « avancement » de Première.
  'tableau-d-avancement-exercices-corriges': [
    'premiere/avancement-et-bilan-de-matiere'
  ],
  'electrochimie-corrosion-exercices-corriges': [
    'premiere/reactions-d-oxydoreduction',
    'terminale/piles-et-oxydoreduction', 'terminale/electrolyse-et-stockage-de-l-energie'
  ]
}
// Classe dont une fiche couvre tout le programme : page de la classe et chapitres sans fiche.
export const FICHE_PC_DE_CLASSE = { '3e': 'formules-physique-chimie-brevet' }

const cleChapitre = (ch) => `${ch.classe.slug}/${ch.slug}`
const estPc = (classe) => classe.matiere?.slug === 'physique-chimie'

// pages : toutes les pages des rubriques (lireFormulaires), avec leurs chapitres liés.
// chapitresPc : chapitres de physique-chimie du catalogue (contrôle de FICHES_PC).
export function preparerRetraits(pages, { fichesPc = FICHES_PC, ficheDeClasse = FICHE_PC_DE_CLASSE, chapitresPc } = {}) {
  const exercices = pages.filter((f) => f.categorie === 'exercices')
  const sections = new Set(exercices.map((f) => f.section))
  const parChapitre = new Map()
  for (const f of pages) {
    f.chapitres.forEach((ch, rang) => {
      const cle = cleChapitre(ch)
      if (!parChapitre.has(cle)) parChapitre.set(cle, [])
      parChapitre.get(cle).push({ f, rang, n: f.chapitres.length })
    })
  }
  const meilleure = (liste) => [...liste].sort((a, b) => a.rang - b.rang || a.n - b.n)[0]?.f

  // Physique-chimie : adresse de la fiche de chaque ancien chapitre.
  const urlFichePc = (slug) => {
    const f = pages.find((p) => p.categorie === 'physique' && p.slug === slug)
    if (!f) throw new Error(`retraits.mjs : fiche de physique-chimie introuvable (${slug})`)
    return urlFormulaire(f)
  }
  const fichePc = new Map()
  for (const [slug, chapitres] of Object.entries(fichesPc)) {
    const url = urlFichePc(slug)
    for (const cle of chapitres) {
      if (fichePc.has(cle)) throw new Error(`retraits.mjs : chapitre de physique-chimie cité deux fois (${cle})`)
      fichePc.set(cle, url)
    }
  }
  const pcDeClasse = new Map(Object.entries(ficheDeClasse).map(([classe, slug]) => [classe, urlFichePc(slug)]))
  if (chapitresPc) {
    const connus = new Set(chapitresPc.map(cleChapitre))
    for (const cle of fichePc.keys()) {
      if (!connus.has(cle)) throw new Error(`retraits.mjs : chapitre de physique-chimie inconnu (${cle})`)
    }
  }

  const pageClasse = (classe) => {
    if (estPc(classe)) return pcDeClasse.get(classe.slug) || RACINE_PC
    if (sections.has(classe.slug)) return `${HUB_EXERCICES}?classe=${classe.slug}`
    if (classe.cycle === 'college' || classe.cycle === 'lycee') return HUB_EXERCICES
    return RACINE
  }

  const pageChapitre = (ch) => {
    if (estPc(ch.classe)) return fichePc.get(cleChapitre(ch)) || pageClasse(ch.classe)
    const liees = parChapitre.get(cleChapitre(ch)) || []
    const exos = liees.filter((x) => x.f.categorie === 'exercices')
    const choix = meilleure(exos.filter((x) => x.f.section === ch.classe.slug))
      || meilleure(liees.filter((x) => x.f.categorie !== 'exercices'))
      || meilleure(exos)
    return choix ? urlFormulaire(choix) : pageClasse(ch.classe)
  }

  // Nom de la page d'arrivée (titre de la page de redirection et texte de son lien).
  const noms = new Map([
    ...Object.values(RUBRIQUES).map((r) => [r.racine, r.titre]),
    ...pages.map((f) => [urlFormulaire(f), f.titreCourt || f.titre])
  ])
  const nom = (url) => noms.get(url.replace(/[?#].*$/, '')) || 'Ressources gratuites'

  return { pageClasse, pageChapitre, nom, sections }
}

// Pages HTML retirées d'un chapitre (sa version texte index.md est traitée à part).
export const adressesChapitre = (ch) => [urlCours(ch), urlFiche(ch), urlExercices(ch)]
