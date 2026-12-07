// Contrôle de cohérence du site construit (dernière étape de `npm run build`).
//
// Le propriétaire veut ZÉRO contradiction entre les pages (chiffres, prix, classes,
// offres) : Google et les assistants d'IA comparent les pages entre elles. Chaque
// fait est écrit une seule fois (src/config/faits.js, relevé dans la base, puis
// vitrineContent.js) ; ce contrôle lit TOUT ce qui sera mis en ligne (pages HTML,
// versions texte, llms.txt, scripts de l'application) et refuse la construction si :
//   - un chiffre global (chapitres, exercices, classes) diffère du relevé ;
//   - un prix (pass, abonnement, cours particuliers) diffère du relevé ;
//   - une ancienne formule connue comme fausse réapparaît.
//
//   node scripts/coherence/verifier.mjs [dossier]   (par défaut : dist)
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { chiffresMatiere, chiffresSite, vitrineMatieres, vitrinePrix } from '../../src/config/vitrineContent.js'
import { coursPrixDepart } from '../../src/config/vitrineCoursParticuliers.js'

const ICI = path.dirname(fileURLToPath(import.meta.url))
const DIST = path.resolve(process.argv[2] || path.join(ICI, '..', '..', 'dist'))
const ESP = '[ \\u00a0\\u202f]'
const chiffre = (texte) => String(texte).replace(/[^\d]/g, '')

// Valeurs autorisées, toutes tirées de la source unique.
const centainesAutorisees = new Set([
  chiffre(chiffresSite.exercices),
  ...vitrineMatieres.map((m) => chiffre(chiffresMatiere(m).exercices))
])
const ATTENDU = {
  chapitres: chiffre(chiffresSite.chapitres),
  classes: chiffre(chiffresSite.classes),
  pass: vitrinePrix.pass.prix.replace(/\s/g, ' '),
  abonnement: vitrinePrix.abonnement.prix.replace(/\s/g, ' '),
  cours: String(coursPrixDepart)
}

// Formules fausses déjà rencontrées (audit du 30/11/2026).
const INTERDITS = [
  [new RegExp(`\\+${ESP}?150${ESP}+(chapitres|résumés|cours|fiches)`, 'i'), 'ancien chiffre « +150 chapitres »'],
  [new RegExp(`\\+${ESP}?1${ESP}?000${ESP}+exercices`, 'i'), 'ancien chiffre « +1000 exercices »'],
  // Badge commercial (« Le plus populaire ») ou formule « la plus choisie » ; pas les exercices
  // de statistiques (« le fruit le plus choisi »).
  [/\bLe plus (populaire|choisi)\b|(formule|offre|abonnement|parcours|pass)[^.]{0,40}\ble plus (populaire|choisi)/, 'formule mise en avant sans preuve (« le plus populaire / choisi »)'],
  [new RegExp(`abonnement[^.<"]{0,60}(dès|à partir de|démarre à|commence dès)${ESP}*${vitrinePrix.pass.prix.replace(/[^\d,]/g, '').replace(',', '[,.]')}`, 'i'), 'abonnement annoncé au prix du pass'],
  [new RegExp(`${vitrinePrix.abonnement.prix.replace(/[^\d,]/g, '').replace(',', '[,.]')}${ESP}?€?${ESP}?(/|par)${ESP}?mois`, 'i'), 'prix à la semaine présenté comme mensuel'],
  [/un seul chapitre complet|(débloque|ouvre|donne) un chapitre complet|chapitre (de )?découverte/i, 'ancienne règle du compte gratuit (aperçu de chaque chapitre depuis le 24/11)'],
  [/du CE2 à la Terminale/i, 'ancienne étendue des classes'],
  // Le CP est désactivé depuis le 01/12/2026 : le site commence au CE1 (« du CP au
  // CM2 » reste permis dans les conseils du blog, qui parlent de l'école).
  [/\bdu CP (à|au) (la )?(Terminale|prépa)\b/i, 'le site commence au CE1 (CP désactivé le 01/12/2026)'],
  [/\bMaths CP\b/, 'classe de CP présentée alors qu’elle est désactivée']
]

// Liens interdits, cherchés dans le texte brut de chaque fichier (anciennes pages devenues
// des redirections). Les cours gratuits de maths (/ressources-gratuites/maths/…, CP compris)
// et de physique-chimie (/ressources-gratuites/physique-chimie/<classe>/…) sont retirés
// depuis le 07/12/2026 : plus aucun lien ne doit y mener (pages, versions texte, llms.txt,
// pied de page de l'application). Les fiches de formules de physique-chimie restent.
const LIENS_INTERDITS = [
  [/\/ressources-gratuites\/maths\//, 'lien vers un cours de maths gratuit (retiré le 07/12/2026, adresse redirigée)'],
  [/\/ressources-gratuites\/physique-chimie\/(?:\d+e|seconde|premiere|terminale)\//, 'lien vers un cours de physique-chimie gratuit (retiré le 07/12/2026, adresse redirigée)']
]

// Chiffres et prix comparés au relevé.
const MESURES = [
  [new RegExp(`(\\d[\\d ${'\\u00a0\\u202f'}]*)${ESP}*chapitres complets`, 'gi'), (m) => chiffre(m[1]) === ATTENDU.chapitres, () => `${ATTENDU.chapitres} chapitres complets`],
  [new RegExp(`(\\d[\\d ${'\\u00a0\\u202f'}]*)\\+${ESP}*exercices`, 'gi'), (m) => centainesAutorisees.has(chiffre(m[1])), () => `${[...centainesAutorisees].join(' / ')}+ exercices`],
  [new RegExp(`plus de${ESP}(\\d[\\d ${'\\u00a0\\u202f'}]{2,})${ESP}exercices`, 'gi'), (m) => centainesAutorisees.has(chiffre(m[1])), () => `plus de ${[...centainesAutorisees].join(' / ')} exercices`],
  [new RegExp(`(\\d+)${ESP}*classes couvertes`, 'gi'), (m) => m[1] === ATTENDU.classes, () => `${ATTENDU.classes} classes couvertes`],
  [new RegExp(`(\\d+)(?:[,.]\\d+)?${ESP}?€${ESP}?(?:de l[’']heure|/${ESP}?h\\b|par heure)`, 'gi'), (m) => m[1] === ATTENDU.cours, () => `cours particuliers à partir de ${ATTENDU.cours} € de l’heure`],
  [new RegExp(`pass 1 jour${ESP}(?:à|:)?${ESP}?(\\d+[,.]\\d+)`, 'gi'), (m) => m[1].replace('.', ',') === ATTENDU.pass.replace(/[^\d,]/g, ''), () => `pass 1 jour à ${ATTENDU.pass}`]
]

function fichiers(dossier) {
  const liste = []
  const parcourir = (d) => {
    for (const f of fs.readdirSync(d, { withFileTypes: true })) {
      const c = path.join(d, f.name)
      if (f.isDirectory()) parcourir(c)
      else if (/\.(html|md|txt|js)$/.test(f.name)) liste.push(c)
    }
  }
  parcourir(dossier)
  return liste
}

// Texte lisible : balises retirées, entités courantes décodées.
const texteDe = (contenu) => contenu
  .replace(/<script\b[^>]*type="application\/ld\+json"[^>]*>/g, ' ')
  .replace(/<[^>]+>/g, ' ')
  .replace(/&nbsp;|&#160;/g, ' ').replace(/&rsquo;|&#39;|&#x27;/g, '’').replace(/&amp;/g, '&').replace(/&euro;/g, '€')
  .replace(/\\u00a0/g, ' ').replace(/\\u202f/g, ' ')

if (!fs.existsSync(DIST)) {
  console.error(`[cohérence] dossier introuvable : ${DIST}`)
  process.exit(1)
}

const erreurs = []
let lus = 0
for (const f of fichiers(DIST)) {
  const brut = fs.readFileSync(f, 'utf8')
  const texte = f.endsWith('.js') ? brut : texteDe(brut)
  const rel = path.relative(DIST, f).replace(/\\/g, '/')
  lus++
  for (const [re, pourquoi] of LIENS_INTERDITS) {
    const m = brut.match(re)
    if (m) erreurs.push(`${rel} : ${pourquoi} → « ${brut.slice(Math.max(0, m.index - 40), m.index + 90)} »`)
  }
  for (const [re, pourquoi] of INTERDITS) {
    const m = texte.match(re)
    if (m) erreurs.push(`${rel} : ${pourquoi} → « ${texte.slice(Math.max(0, m.index - 50), m.index + m[0].length + 30).replace(/\s+/g, ' ').trim()} »`)
  }
  for (const [re, ok, attendu] of MESURES) {
    for (const m of texte.matchAll(re)) {
      if (!ok(m)) erreurs.push(`${rel} : « ${m[0].replace(/\s+/g, ' ').trim()} » au lieu de « ${attendu()} »`)
    }
  }
}

if (erreurs.length) {
  const uniques = [...new Set(erreurs)]
  console.error(`[cohérence] ${uniques.length} contradiction(s) avec la source unique (src/config/faits.js) :`)
  uniques.slice(0, 40).forEach((x) => console.error('   ✗', x))
  if (uniques.length > 40) console.error(`   … et ${uniques.length - 40} autre(s)`)
  console.error('[cohérence] Corriger la page (lire la valeur dans vitrineContent.js) ou relancer scripts/faits/actualiser_faits.py, puis node scripts/vitrine/instantanes.mjs.')
  process.exit(1)
}
console.log(`[cohérence] ${lus} fichiers relus : chiffres, prix et offres conformes à la source unique (relevé du ${(await import('../../src/config/faits.js')).FAITS.releve}).`)
