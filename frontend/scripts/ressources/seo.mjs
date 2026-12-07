// Référencement des ressources gratuites : données structurées (schema.org),
// plan du site avec images, llms.txt pour les IA, correspondance des anciennes adresses.
import { RACINE, SITE, absolu } from './pages.mjs'
// Matières et niveaux des cours particuliers : même liste que la page /cours-particuliers.
import { coursMatieresEnTexte, coursPortee } from '../../src/config/vitrineCoursParticuliers.js'
// Chiffres du site : source unique (faits relevés dans la base).
import { chiffresSite, vitrineFormules, vitrineMatieres } from '../../src/config/vitrineContent.js'

// Même entité que l'application (src/services/seo.js) : même identifiant
// « #organization », même type, même logo carré, mêmes réseaux. Google relie
// ainsi toutes les pages du site à une seule organisation.
export const ORGANISATION = {
  '@type': 'EducationalOrganization',
  '@id': `${SITE}/#organization`,
  name: 'OptiTAB',
  url: `${SITE}/`,
  logo: { '@type': 'ImageObject', url: `${SITE}/logo-optitab-carre.png`, width: 512, height: 512 },
  email: 'contact@optitab.net',
  knowsAbout: ['Mathématiques', 'Physique-chimie'],
  sameAs: ['https://instagram.com/opti.tab', 'https://tiktok.com/@optitab', 'https://facebook.com/optitab']
}
const EDITEUR = { '@id': `${SITE}/#organization` }

/// Offres et étendues : lues dans la source unique (vitrineContent.js), jamais écrites ici.
const COMPTE_GRATUIT = vitrineFormules.find((f) => /compte gratuit/i.test(f.titre))
const minuscule = (t) => t.charAt(0).toLowerCase() + t.slice(1)
// « en maths du CE1 à la prépa et en physique-chimie de la 5e à la Terminale ».
const matieresEtEtendues = vitrineMatieres.map((m) => `en ${m.nomCourt} ${m.etendue}`).join(' et ')

export const FAQ = [
  ['Les ressources OptiTAB sont-elles vraiment gratuites ?',
    'Oui. Les exercices de maths corrigés, les formulaires de maths et de physique-chimie, les tables, les méthodes avec leurs calculateurs, les fiches à imprimer et les activités de maternelle sont en accès libre, sans inscription ni carte bancaire.'],
  ['Où trouver des exercices de maths corrigés ?',
    'Dans les <a href="/ressources-gratuites/exercices-corriges/">exercices corrigés</a>, classés par classe et par thème. Chaque correction donne la méthode, les étapes du calcul et l’erreur fréquente à éviter. La case de recherche retrouve une méthode précise : factoriser, PGCD, angles…'],
  ['Les exercices suivent-ils le programme officiel ?',
    'Oui. Chaque page d’exercices corrigés est écrite pour une classe précise et suit le programme de mathématiques de l’Éducation nationale.'],
  ['Comment bien utiliser ces ressources ?',
    'Cherche chaque exercice sur ton brouillon avant d’ouvrir la correction détaillée, puis compare étape par étape. Garde le formulaire du thème à côté de toi : chaque formule y est expliquée avec un exemple. Si une méthode te bloque, un prof peut te l’expliquer en cours particulier.'],
  ['Peut-on imprimer les formulaires et les fiches ?',
    'Oui. Chaque formulaire et chaque table a un bouton « Imprimer ». Les <a href="/ressources-gratuites/fiches-a-imprimer/">fiches à imprimer</a> sont en PDF, avec leur corrigé.'],
  ['Y a-t-il aussi la maternelle et la physique-chimie ?',
    'Oui : des <a href="/ressources-gratuites/maternelle/">activités de maths en maternelle</a>, de la petite à la grande section, et en <a href="/ressources-gratuites/physique-chimie/">physique-chimie</a> les formules expliquées du collège à la prépa, le tableau périodique interactif et les unités du SI.'],
  ['Y a-t-il des sujets de bac de maths corrigés ?',
    'Oui : un <a href="/ressources-gratuites/bac/sujet-bac-maths-corrige/">sujet complet de bac de maths</a> (spécialité, Terminale), au format de l’épreuve, avec son barème sur 20 et un corrigé détaillé question par question.'],
  ['Où trouver les cours complets ?',
    `Sur la plateforme <span class="marque">OptiTAB</span>, ${matieresEtEtendues} : les cours complets, les fiches de révision, ${chiffresSite.exercicesEnTexte} exercices corrigés pas à pas et le suivi des progrès. Avec un compte gratuit : ${minuscule(COMPTE_GRATUIT.texte)} <a href="/tarifs">Voir les formules</a>.`],
  ['Proposez-vous des cours particuliers de maths ?',
    `Oui : des cours particuliers en ligne en ${coursMatieresEnTexte}, ${coursPortee}, avec un professeur expérimenté. <a href="/cours-particuliers">Découvrir les cours particuliers</a>.`]
]

const texteSansBalises = (html) => String(html).replace(/<[^>]+>/g, '')

export function ariane(etapes) {
  return {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: etapes.map(([nom, href], i) => ({ '@type': 'ListItem', position: i + 1, name: nom, item: absolu(href) }))
  }
}

// blocs = donneesAccueil() (formulaires.mjs) : rubriques et maternelle.
export function jsonldAccueil(blocs, description) {
  const url = absolu(RACINE)
  const t = (texte) => String(texte).replace(/ /g, ' ')
  return [
    { '@context': 'https://schema.org', ...ORGANISATION },
    {
      '@context': 'https://schema.org',
      '@type': 'CollectionPage',
      '@id': `${url}#collection`,
      name: 'Ressources gratuites de maths et de physique-chimie',
      description,
      url,
      inLanguage: 'fr-FR',
      isAccessibleForFree: true,
      about: [{ '@type': 'Thing', name: 'Mathématiques' }, { '@type': 'Thing', name: 'Physique-chimie' }],
      audience: { '@type': 'EducationalAudience', educationalRole: 'student' },
      publisher: EDITEUR,
      hasPart: [
        { '@type': 'CollectionPage', name: t(blocs.maternelle.titre), url: absolu(blocs.maternelle.url) },
        ...blocs.rubriques.map((r) => ({ '@type': 'CollectionPage', name: t(r.titre), url: absolu(r.url) }))
      ]
    },
    {
      '@context': 'https://schema.org',
      '@type': 'FAQPage',
      mainEntity: FAQ.map(([q, r]) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: texteSansBalises(r) } }))
    },
    ariane([['Accueil', '/'], ['Ressources gratuites', RACINE]])
  ]
}

// ---------- Plan du site (avec images) ----------
const xml = (t) => String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;')

export function planDuSite(entrees) {
  const lignes = entrees.map(({ chemin, modifie, images = [] }) => {
    const date = modifie ? `<lastmod>${String(modifie).slice(0, 10)}</lastmod>` : ''
    const imgs = images.slice(0, 50).map((u) => `<image:image><image:loc>${xml(u)}</image:loc></image:image>`).join('')
    return `<url><loc>${xml(absolu(chemin))}</loc>${date}${imgs}</url>`
  })
  return `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">
${lignes.join('\n')}
</urlset>
`
}

// ---------- Pour les assistants d'IA ----------
// Les pages elles-mêmes sont listées ensuite par llmsFormulaires et llmsBlog.
export function llmsTxt() {
  return `# OptiTAB : ressources gratuites de maths et de physique-chimie

> OptiTAB publie en accès libre des exercices de maths corrigés pas à pas, classés par classe et par thème (méthode, étapes du calcul, erreur fréquente à éviter), des formulaires, des tables, des méthodes avec calculateurs, des fiches à imprimer, des activités de maternelle et des fiches de formules de physique-chimie (formules expliquées, tableau périodique, unités du SI). Chaque page a une version texte en Markdown (formules en LaTeX). Les cours complets sont sur la plateforme de cours en ligne sur abonnement, ${vitrineMatieres.map((m) => `en ${m.nomCourt} (${m.portee})`).join(' et ')} : ${chiffresSite.exercicesEnTexte} exercices corrigés pas à pas et le suivi des progrès, avec un aperçu gratuit de chaque chapitre pour tout compte créé. Et des cours particuliers en ligne en ${coursMatieresEnTexte}, ${coursPortee}.

- Accueil des ressources gratuites : ${absolu(RACINE)}
- Exercices de maths corrigés, par classe et par thème : ${absolu(RACINE)}exercices-corriges/
- Formules de physique-chimie : ${absolu(RACINE)}physique-chimie/
- Cours particuliers de maths en ligne : ${SITE}/cours-particuliers
- Tarifs de la plateforme : ${SITE}/tarifs
- Contact : contact@optitab.net

## Informations légales

- Mentions légales (éditeur, directeur de la publication, hébergeurs) : ${SITE}/legal
- Conditions générales de vente (abonnements sans engagement, pass, rétractation, garantie légale) : ${SITE}/cgv
- Conditions générales d’utilisation : ${SITE}/cgu
- Politique de confidentialité (RGPD) : ${SITE}/confidentialite
- Politique de cookies (outils de mesure chargés seulement avec l’accord du visiteur) : ${SITE}/cookies
`
}

// ---------- Anciennes adresses → nouvelles pages ----------
// Cours gratuits retirés le 07/12/2026 (maths et physique-chimie) : chaque ancien
// identifiant (cours, fiche, notion, exercice) mène directement à la page gratuite la
// plus proche (retraits.mjs), sans redirection en chaîne.
export function correspondances(catalogue, retraits) {
  const table = { cours: {}, fiche: {}, notion: {}, exercice: {} }
  for (const ch of [...catalogue.chapitres, ...(catalogue.pc?.chapitres || [])]) {
    const cible = retraits.pageChapitre(ch)
    table.cours[ch.cours.id] = cible
    if (ch.fiche) table.fiche[ch.fiche.id] = cible
    table.notion[ch.notionId] = cible
    for (const ex of ch.exercices) table.exercice[ex.id] = cible
  }
  return table
}
