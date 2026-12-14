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
// Physique-chimie : la fiche de formules ou la page d'exercices corrigés qui traite le
// sujet du chapitre (table FICHES_PC ci-dessous) ; sinon, en 3e, les formules du brevet (tout le programme de
// l'année) ; sinon la rubrique Physique-chimie.
import { RACINE, urlCours, urlExercices, urlFiche } from './pages.mjs'
import { RUBRIQUES, urlFormulaire } from './formulaires.mjs'

export const HUB_EXERCICES = RUBRIQUES.exercices.racine
export const RACINE_PC = RUBRIQUES.physique.racine

// Fiche de physique-chimie (dossier de contenu/physique-chimie/ ou, pour les exercices
// corrigés, de contenu/exercices-corriges-physique-chimie/) → anciens chapitres
// « classe/chapitre » qu'elle remplace. Choix fait d'après les parties de chaque fiche
// (07/12/2026). Un chapitre ne figure qu'une fois ; generer.mjs vérifie que chaque
// fiche et chaque chapitre existent.
export const FICHES_PC = {
  'lois-de-l-electricite': [
    '4e/l-intensite-du-courant-electrique', '4e/la-tension-electrique',
    '3e/circuits-electriques-intensite-et-tension',
    'seconde/signaux-et-capteurs',
    'premiere/energie-et-puissance-electriques'
  ],
  'masse-volumique-des-materiaux': [
    '4e/l-air-qui-nous-entoure',
    '3e/melanges-solutions-et-masse-volumique',
    'seconde/corps-purs-et-melanges',
    'premiere/description-d-un-fluide-au-repos',
    'terminale/ecoulement-des-fluides'
  ],
  'tableau-periodique': [
    '4e/atomes-molecules-et-equations-de-reaction',
    '3e/atomes-molecules-et-transformations-chimiques',
    'seconde/le-modele-de-l-atome', 'seconde/vers-des-entites-plus-stables',
    'premiere/schemas-de-lewis-geometrie-et-polarite'
  ],
  'ions-courants': [
    '3e/acides-bases-et-metaux'
  ],
  'quantite-de-matiere-concentration': [
    'seconde/transformations-chimiques',
    'premiere/composition-d-un-systeme-chimique',
    'premiere/syntheses-organiques',
    'terminale/methodes-physiques-d-analyse',
    'terminale/equilibre-chimique-et-sens-d-evolution',
    'terminale/strategies-de-synthese-organique'
  ],
  'formules-de-mecanique': [
    'seconde/decrire-un-mouvement', 'seconde/modeliser-une-action-par-une-force', 'seconde/le-principe-d-inertie',
    'premiere/interactions-fondamentales-et-champs', 'premiere/forces-et-variation-de-la-vitesse',
    'terminale/decrire-un-mouvement'
  ],
  // Exercices corrigés sur la deuxième loi de Newton (11/12/2026) : « deuxième loi de Newton » et « mouvement dans un champ uniforme » (Terminale).
  'deuxieme-loi-de-newton-terminale': [
    'terminale/deuxieme-loi-de-newton', 'terminale/mouvement-dans-un-champ-uniforme'
  ],
  // Travail et énergie cinétique : seule fiche qui les traite (partie III). L’énergie mécanique a sa page d’exercices (12/12/2026).
  'formulaire-mecanique-prepa': [
    'premiere/travail-et-energie-cinetique'
  ],
  'unites-si-constantes-physiques': [
    'seconde/mesure-et-incertitudes', 'premiere/mesures-et-incertitudes', 'terminale/mesures-et-incertitudes',
    'premiere/lumiere-ondes-et-photons', 'terminale/photons-et-effet-photoelectrique',
    'terminale/modele-du-gaz-parfait',
    // Données astronomiques et terrestres (partie VII).
    '5e/le-systeme-solaire', '4e/l-univers-et-le-systeme-solaire'
  ],
  // Exercices corrigés sur la vitesse (11/12/2026) : les chapitres « décrire un mouvement » du collège (5e, 4e, 3e).
  'vitesse-4e': [
    '5e/decrire-un-mouvement', '4e/decrire-un-mouvement-et-calculer-une-vitesse', '3e/decrire-un-mouvement'
  ],
  // Exercices corrigés sur la dilution (11/12/2026) : « solutions aqueuses » (Seconde : concentration en masse, dissolution, dilution).
  'dilution-seconde': [
    'seconde/solutions-aqueuses'
  ],
  // Exercices corrigés sur la réfraction (11/12/2026) : « réfraction et dispersion » (Seconde : lois de Snell-Descartes, indice, dispersion).
  'refraction-snell-descartes-seconde': [
    'seconde/refraction-et-dispersion'
  ],
  // Exercices corrigés sur les titrages (11/12/2026) : « titrages colorimétriques » (Première) et « titrages pH-métriques et conductimétriques » (Terminale).
  'titrage-terminale': [
    'premiere/titrages-colorimetriques', 'terminale/titrages-ph-metriques-et-conductimetriques'
  ],
  // Exercices corrigés de cinétique chimique (12/12/2026) : « cinétique chimique » et « mécanismes réactionnels » (Terminale).
  'cinetique-chimique-terminale': [
    'terminale/cinetique-chimique', 'terminale/mecanismes-reactionnels'
  ],
  // Exercices corrigés sur le circuit RC (12/12/2026) : « circuit RC et capteurs capacitifs » (Terminale), retiré de lois-de-l-electricite.
  'circuit-rc-condensateur-terminale': [
    'terminale/circuit-rc-et-capteurs-capacitifs'
  ],
  // Exercices corrigés sur la loi de Beer-Lambert (12/12/2026) : « absorbance et dosage par étalonnage » (Première), retiré de quantite-de-matiere-concentration.
  'loi-de-beer-lambert-premiere': [
    'premiere/absorbance-et-dosage-par-etalonnage'
  ],
  // Exercices corrigés de décroissance radioactive (12/12/2026) : « décroissance radioactive » (Terminale).
  'decroissance-radioactive-terminale': [
    'terminale/decroissance-radioactive'
  ],
  // Exercices corrigés sur le pH et les acides-bases (12/12/2026) : « transformations acide-base » et « force des acides et des bases » (Terminale).
  'ph-acides-bases-terminale': [
    'terminale/transformations-acide-base', 'terminale/force-des-acides-et-des-bases'
  ],
  // Exercices corrigés sur la lentille convergente (11/12/2026) : « lentilles minces et vision » (Seconde : foyers, image, grandissement, œil).
  'lentille-convergente-seconde': [
    'seconde/lentilles-minces-et-vision'
  ],
  // Exercices corrigés sur l’énergie cinétique (11/12/2026) : « énergie cinétique et sécurité routière » (3e).
  'energie-cinetique-3e': [
    '3e/energie-cinetique-et-securite-routiere'
  ],
  // Exercices corrigés sur le poids et la masse (11/12/2026) : « gravitation et poids » (3e) et « actions mécaniques, forces et poids » (4e).
  'poids-et-masse-3e': [
    '3e/gravitation-et-poids', '4e/actions-mecaniques-forces-et-poids'
  ],
  // Exercices corrigés sur la quantité de matière (11/12/2026) : le chapitre « compter les entités, la mole » de Seconde.
  'quantite-de-matiere-seconde': [
    'seconde/compter-les-entites-la-mole'
  ],
  // Exercices corrigés sur la masse volumique (11/12/2026) : le chapitre « masse volumique » de 4e.
  'masse-volumique-4e': [
    '4e/la-masse-volumique'
  ],
  // Exercices corrigés sur la loi d'Ohm (09/12/2026) : les deux chapitres « loi d'Ohm » du collège.
  'loi-d-ohm-4e': [
    '4e/la-resistance-electrique-et-la-loi-d-ohm', '3e/resistance-et-loi-d-ohm'
  ],
  // Exercices corrigés sur le tableau d'avancement (09/12/2026) : le chapitre « avancement » de Première.
  'tableau-d-avancement-premiere': [
    'premiere/avancement-et-bilan-de-matiere'
  ],
  // Exercices corrigés d’oxydoréduction (12/12/2026) : « réactions d’oxydoréduction » (Première), retiré d’electrochimie-corrosion.
  'oxydoreduction-premiere': [
    'premiere/reactions-d-oxydoreduction'
  ],
  // Exercices corrigés sur les ondes mécaniques (12/12/2026) : « ondes mécaniques » (Première).
  'ondes-mecaniques-premiere': [
    'premiere/ondes-mecaniques'
  ],
  // Exercices corrigés sur les satellites et les lois de Kepler (12/12/2026) : « mouvement dans un champ de gravitation » (Terminale), retiré de formules-de-mecanique.
  'satellites-lois-de-kepler-terminale': [
    'terminale/mouvement-dans-un-champ-de-gravitation'
  ],
  // Exercices corrigés sur la puissance et l’énergie électrique (14/12/2026) : « puissance et énergie électriques » (3e), retiré de lois-de-l-electricite.
  'puissance-et-energie-electrique-3e': [
    '3e/puissance-et-energie-electriques'
  ],
  // Exercices corrigés sur les atomes et les ions (14/12/2026) : « les constituants de l’atome » (3e), retiré de tableau-periodique,
  // et « les ions et le pH » (3e), retiré de ions-courants.
  'atomes-et-ions-3e': [
    '3e/les-constituants-de-l-atome', '3e/les-ions-et-le-ph'
  ],
  // Exercices corrigés sur le circuit électrique (14/12/2026) : « le circuit électrique » et « circuits en série et en dérivation » (5e),
  // retirés de lois-de-l-electricite.
  'circuit-electrique-5e': [
    '5e/le-circuit-electrique', '5e/circuits-en-serie-et-en-derivation'
  ],
  // Exercices corrigés sur les changements d’état (14/12/2026) : « les états physiques de la matière » et « les changements d’état » (5e),
  // qui menaient jusque-là à la rubrique Physique-chimie.
  'changements-d-etat-5e': [
    '5e/les-etats-physiques-de-la-matiere', '5e/les-changements-d-etat'
  ],
  // Exercices corrigés sur la masse et le volume (14/12/2026) : « masse et volume » (5e), retiré de masse-volumique-des-materiaux.
  'masse-et-volume-5e': [
    '5e/masse-et-volume'
  ],
  // Exercices corrigés sur l’énergie mécanique (12/12/2026) : « énergie potentielle et énergie mécanique » (Première), retiré de formulaire-mecanique-prepa.
  'energie-mecanique-premiere': [
    'premiere/energie-potentielle-et-energie-mecanique'
  ],
  'electrochimie-corrosion': [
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
    // (Exercices du supérieur : rubriques à part depuis le 14/12/2026, ex. electrochimie-corrosion.)
    const f = pages.find((p) => ['physique', 'exercicesPC', 'superieurPhysique', 'superieurChimie'].includes(p.categorie) && p.slug === slug)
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
