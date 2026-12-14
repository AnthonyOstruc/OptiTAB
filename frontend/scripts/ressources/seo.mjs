// Référencement des ressources gratuites : données structurées (schema.org),
// plan du site avec images, llms.txt pour les IA, correspondance des anciennes adresses.
import { ATOUTS_ACCUEIL, RACINE, SITE, absolu } from './pages.mjs'
// Matières et niveaux des cours particuliers : même liste que la page /cours-particuliers.
import { coursMatieresEnTexte, coursPortee } from '../../src/config/vitrineCoursParticuliers.js'
// Chiffres du site : source unique (faits relevés dans la base).
import { chiffresSite, enListe, vitrineFormules, vitrineMatieres } from '../../src/config/vitrineContent.js'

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

// ---------- Questions fréquentes de l'accueil ----------
// Réponses calculées à partir des pages (classes, matières, étendues, nombre de sujets) :
// mêmes textes sur la page, dans les données structurées et dans la version texte.
// Ce que contient chaque rubrique, dans une phrase (« des formulaires du primaire au supérieur »).
const CONTENU_RUBRIQUE = {
  exercices: 'des exercices corrigés',
  exercicesPC: 'des exercices corrigés',
  superieurMaths: 'des exercices corrigés',
  superieurPhysique: 'des exercices corrigés de physique',
  superieurChimie: 'des exercices corrigés de chimie',
  formulaire: 'des formulaires',
  table: 'des tables',
  methode: 'des méthodes avec calculateurs',
  physique: 'des fiches de formules',
  maternelle: 'des activités illustrées'
}
// Liste dont un élément contient déjà « et » : virgule avant le dernier « et ».
const joindre = (morceaux) => (morceaux.some((x) => / et /.test(x)) && morceaux.length > 1
  ? `${morceaux.slice(0, -1).join(', ')}, et ${morceaux[morceaux.length - 1]}`
  : enListe(morceaux))

export function faqAccueil(blocs) {
  const rub = (cle) => blocs.rubriques.find((r) => r.cle === cle)
  const lien = (cle, texte) => (rub(cle) ? `<a href="${rub(cle).url}">${texte}</a>` : texte)
  const majuscule = (t) => t.charAt(0).toUpperCase() + t.slice(1)
  // « En maths : des exercices corrigés du CE1 à la Terminale, des formulaires et des tables
  // du primaire au supérieur… » (rubriques de même étendue réunies).
  const classes = blocs.matieres.map((m) => {
    const groupes = []
    for (const r of blocs.rubriques.filter((x) => x.matiere === m.cle && CONTENU_RUBRIQUE[x.cle] && x.etendue)) {
      const dernier = groupes[groupes.length - 1]
      if (dernier && dernier.etendue === r.etendue) dernier.noms.push(CONTENU_RUBRIQUE[r.cle])
      else groupes.push({ etendue: r.etendue, noms: [CONTENU_RUBRIQUE[r.cle]] })
    }
    return groupes.length ? `${majuscule(`en ${m.nomCourt}`)} : ${joindre(groupes.map((g) => `${enListe(g.noms)} ${g.etendue}`))}.` : ''
  }).filter(Boolean).join(' ')
  const avecExercices = blocs.matieres.filter((m) => blocs.rubriques.some((r) => r.matiere === m.cle && /^exercices/.test(r.cle)))
  const bac = rub('bac')
  return [
    ['Les ressources OptiTAB sont-elles vraiment gratuites ?',
      'Oui. Les exercices corrigés, les formulaires, les tables, les méthodes avec leurs calculateurs, les fiches à imprimer et les activités de maternelle sont en accès libre, sans inscription ni carte bancaire.'],
    ['Pour quelles classes sont ces ressources ?', classes],
    ['Les exercices suivent-ils le programme officiel ?',
      `Oui. Chaque page d’exercices corrigés est écrite pour une classe précise et suit le programme officiel de l’Éducation nationale, ${avecExercices.map((m) => `en ${m.nomCourt}`).join(' comme ')}. Chaque correction donne la méthode, les étapes du calcul et l’erreur fréquente à éviter.`],
    ['Comment trouver un exercice sur une notion précise ?',
      `Tape la notion dans la case de recherche en haut de cette page : Pythagore, factoriser, loi d’Ohm… Tu peux aussi ouvrir les ${joindre([rub('exercices') && lien('exercices', 'exercices corrigés de maths'), rub('exercicesPC') && lien('exercicesPC', 'exercices corrigés de physique-chimie')].filter(Boolean))} et choisir ta classe : leur case de recherche retrouve une méthode dans chaque exercice.`],
    ['Comment bien utiliser ces ressources ?',
      'Cherche chaque exercice sur ton brouillon avant d’ouvrir la correction détaillée, puis compare étape par étape. Garde le formulaire du thème à côté de toi : chaque formule y est expliquée avec un exemple. Si une méthode te bloque, un prof peut te l’expliquer en cours particulier.'],
    ['Peut-on imprimer les formulaires et les fiches ?',
      `Oui. Chaque formulaire et chaque table a un bouton « Imprimer ». Les ${lien('fiche', 'fiches à imprimer')} sont en PDF, avec leur corrigé.`],
    bac && ['Y a-t-il des sujets de bac de maths corrigés ?',
      `Oui : ${bac.n > 1 ? `${bac.n} ${lien('bac', 'sujets complets de bac de maths')}` : `un ${lien('bac', 'sujet complet de bac de maths')}`} (spécialité, Terminale), au format de l’épreuve, avec le barème sur 20 et un corrigé détaillé question par question.`],
    ['Où trouver les cours complets ?',
      `Sur la plateforme <span class="marque">OptiTAB</span>, ${matieresEtEtendues} : les cours complets, les fiches de révision, ${chiffresSite.exercicesEnTexte} exercices corrigés pas à pas et le suivi des progrès. Avec un compte gratuit : ${minuscule(COMPTE_GRATUIT.texte)} <a href="/tarifs">Voir les formules</a>.`],
    ['Proposez-vous des cours particuliers ?',
      `Oui : des cours particuliers en ligne en ${coursMatieresEnTexte}, ${coursPortee}, avec un professeur expérimenté. <a href="/cours-particuliers">Découvrir les cours particuliers</a>.`]
  ].filter(Boolean)
}

const texteSansBalises = (html) => String(html).replace(/<[^>]+>/g, '')
// Texte d'une réponse en Markdown : liens [texte](adresse absolue), balises retirées.
const enMarkdown = (html) => String(html)
  .replace(/<a href="([^"]+)">([^<]+)<\/a>/g, (_, href, texte) => `[${texte}](${href.startsWith('/') ? SITE + href : href})`)
  .replace(/<[^>]+>/g, '')
// Espaces insécables ramenés à des espaces simples (données structurées, version texte).
const simple = (texte) => String(texte).replace(/\s+/g, ' ')

export function ariane(etapes) {
  return {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: etapes.map(([nom, href], i) => ({ '@type': 'ListItem', position: i + 1, name: nom, item: absolu(href) }))
  }
}

// Fil d'Ariane de l'accueil des ressources (page et données structurées).
export const ARIANE_ACCUEIL = [['Accueil', '/'], ['Ressources gratuites', RACINE]]

// blocs = donneesAccueil() (formulaires.mjs) ; faq = faqAccueil(blocs), visible sur la page.
// La page est une collection dont l'élément principal est la liste des rubriques.
export function jsonldAccueil(blocs, faq) {
  const url = absolu(RACINE)
  return [
    { '@context': 'https://schema.org', ...ORGANISATION },
    {
      '@context': 'https://schema.org',
      '@type': 'CollectionPage',
      '@id': `${url}#collection`,
      name: blocs.titre,
      description: blocs.description,
      abstract: simple(blocs.chapo),
      url,
      inLanguage: 'fr-FR',
      isAccessibleForFree: true,
      ...(blocs.modifie ? { dateModified: blocs.modifie } : {}),
      about: blocs.matieres.map((m) => ({ '@type': 'Thing', name: m.nom })),
      audience: { '@type': 'EducationalAudience', educationalRole: 'student' },
      publisher: EDITEUR,
      isPartOf: { '@type': 'WebSite', '@id': `${SITE}/#website`, name: 'OptiTAB', url: `${SITE}/` },
      breadcrumb: { '@id': `${url}#ariane` },
      mainEntity: {
        '@type': 'ItemList',
        '@id': `${url}#rubriques`,
        name: 'Rubriques des ressources gratuites',
        numberOfItems: blocs.rubriques.length,
        itemListElement: blocs.rubriques.map((r, i) => ({
          '@type': 'ListItem',
          position: i + 1,
          name: simple(r.titre),
          description: simple(`${r.texte} ${r.compte}${r.etendue ? `, ${r.etendue}` : ''}.`),
          url: absolu(r.url)
        }))
      }
    },
    {
      '@context': 'https://schema.org',
      '@type': 'FAQPage',
      mainEntity: faq.map(([q, r]) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: texteSansBalises(r) } }))
    },
    { ...ariane(ARIANE_ACCUEIL), '@id': `${url}#ariane` }
  ]
}

// Version texte (Markdown) de l'accueil, pour les assistants d'IA : les mêmes blocs que la page.
export function markdownAccueil(blocs, faq) {
  const croissant = (classes) => [...classes].sort((a, b) => a.rang - b.rang)
  const majuscule = (t) => t.charAt(0).toUpperCase() + t.slice(1)
  const nom = (cle) => majuscule(blocs.matieres.find((m) => m.cle === cle)?.nomCourt || cle)
  const parClasse = (bloc, cle) => (bloc.classes.length
    ? `\n### ${nom(cle)}\n\n${croissant(bloc.classes).map((c) => `- **${c.libelle}** ([toutes les pages](${absolu(c.url)})) : ${c.pages.map((p) => `[${simple(p.titre)}](${absolu(p.url)})`).join(', ')}`).join('\n')}\n`
    : '')
  const maternelle = blocs.maternelle.sections.length
    ? `\n### Maternelle\n\n${blocs.maternelle.sections.map((s) => `- [${s.titre}](${absolu(s.url)}) : ${s.meta}`).join('\n')}\n`
    : ''
  return `# ${simple(blocs.titre)}

> ${simple(blocs.description)}

${simple(blocs.chapo)}

${ATOUTS_ACCUEIL.map((a) => `- ${a}`).join('\n')}${blocs.modifie ? `\n- Mis à jour le ${simple(blocs.modifieTexte)}` : ''}

Source : ${absolu(RACINE)}

## Toutes les rubriques

${blocs.rubriques.map((r) => `- [${simple(r.titre)}](${absolu(r.url)}) : ${simple(r.compte)}${r.etendue ? `, ${r.etendue}` : ''}. ${simple(r.texte)}`).join('\n')}

## Exercices corrigés par classe
${parClasse(blocs.exercices, 'maths')}${parClasse(blocs.exercicesPC, 'physique-chimie')}${maternelle}
## Les plus recherchées

${blocs.acces.map((a) => `- [${simple(a.titre)}](${absolu(a.url)})`).join('\n')}

## Questions fréquentes

${faq.map(([q, r]) => `### ${simple(q)}\n\n${simple(enMarkdown(r))}`).join('\n\n')}
`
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
// En tête : la même présentation que l'accueil des ressources (blocs = donneesAccueil()),
// ses rubriques et le choix de la classe. Les pages elles-mêmes sont listées ensuite par
// llmsFormulaires et llmsBlog.
export function llmsTxt(blocs) {
  const croissant = (classes) => [...classes].sort((a, b) => a.rang - b.rang)
  const parClasse = (bloc, nom) => (bloc.classes.length
    ? `- ${nom} : ${croissant(bloc.classes).map((c) => `[${c.libelle}](${absolu(c.url)})`).join(', ')}\n`
    : '')
  const nom = (cle) => {
    const m = blocs.matieres.find((x) => x.cle === cle)
    return m ? m.nomCourt.charAt(0).toUpperCase() + m.nomCourt.slice(1) : cle
  }
  return `# OptiTAB : ${simple(blocs.titre).charAt(0).toLowerCase()}${simple(blocs.titre).slice(1)}

> ${simple(blocs.chapo)} Chaque correction donne la méthode, les étapes du calcul et l’erreur fréquente à éviter. Chaque page a une version texte en Markdown (formules en LaTeX). Les cours complets sont sur la plateforme de cours en ligne sur abonnement, ${vitrineMatieres.map((m) => `en ${m.nomCourt} (${m.portee})`).join(' et ')} : ${chiffresSite.exercicesEnTexte} exercices corrigés pas à pas et le suivi des progrès, avec un aperçu gratuit de chaque chapitre pour tout compte créé. Et des cours particuliers en ligne en ${coursMatieresEnTexte}, ${coursPortee}.

- Accueil des ressources gratuites : ${absolu(RACINE)} (version texte : ${absolu(RACINE)}index.md)${blocs.modifie ? `, mis à jour le ${simple(blocs.modifieTexte)}` : ''}
- Cours particuliers en ligne : ${SITE}/cours-particuliers
- Tarifs de la plateforme : ${SITE}/tarifs
- Contact : contact@optitab.net

## Rubriques des ressources gratuites

${blocs.rubriques.map((r) => `- [${simple(r.titre)}](${absolu(r.url)}) : ${simple(r.compte)}${r.etendue ? `, ${r.etendue}` : ''}. ${simple(r.texte)}`).join('\n')}

## Exercices corrigés par classe

${parClasse(blocs.exercices, nom('maths'))}${parClasse(blocs.exercicesPC, nom('physique-chimie'))}${blocs.maternelle.sections.length ? `- Maternelle : ${blocs.maternelle.sections.map((s) => `[${s.titre}](${absolu(s.url)})`).join(', ')}\n` : ''}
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
