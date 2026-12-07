// Blog OptiTAB (pages statiques, générées avec les ressources gratuites).
// Les articles sont des fichiers Markdown de frontend/contenu/blog/ : un bloc
// d'informations en JSON entre deux lignes « --- », puis le texte. Chaque
// article devient une page complète (texte, sommaire, FAQ, données
// structurées) lisible par Google et les assistants d'IA sans JavaScript.
// Les articles sont signés par l'équipe pédagogique, sans nom de personne
// (comme Groupe Réussite, Acadomia ou Kartable).
import fs from 'node:fs'
import path from 'node:path'
import { marked } from 'marked'
import { CLASSES } from './classes.mjs'
import { SITE, absolu, appelsAction, blocRecherche, e, filAriane } from './pages.mjs'
import { ORGANISATION, ariane } from './seo.mjs'
import { slugifier } from './catalogue.mjs'
import { chiffresSite, vitrineMatieres, vitrinePrix } from '../../src/config/vitrineContent.js'
import { coursPrixDepart } from '../../src/config/vitrineCoursParticuliers.js'

export const RACINE_BLOG = '/blog/'
export const urlArticle = (a) => `${RACINE_BLOG}${a.slug}/`

// Anciennes adresses du blog (articles retirés le 2026-11-03, catégories,
// étiquettes) : elles mènent à l'accueil du blog.
export const ANCIENNES_ADRESSES = [
  'comment-reviser-bac-maths-efficacement/',
  'erreurs-frequentes-bac-maths/',
  'comment-combler-lacunes-maths-lycee/',
  'categorie/',
  'tag/'
]

const SIGNATURE = 'l’équipe pédagogique OptiTAB'

// ---------- Rubriques et pages de liste ----------
// Chaque rubrique a sa page (/blog/rubrique/<slug>/), découpée en pages de
// PAR_PAGE articles, comme la liste complète (/blog/articles/). Le blog peut
// ainsi compter des milliers d'articles sans qu'aucune page ne s'alourdisse.
// Une rubrique absente de cette liste reçoit quand même sa page (titre = son nom) :
// lui ajouter ici un titre et une description pour le référencement.
export const RUBRIQUES_BLOG = [
  { nom: 'Méthode', slug: 'methode', titre: 'Méthodes pour progresser en maths', description: 'Organiser son travail, réviser un contrôle, calculer vite et juste : des méthodes concrètes pour progresser en maths, du primaire au lycée.' },
  { nom: 'Brevet', slug: 'brevet', titre: 'Réussir le brevet de maths', description: 'Déroulé de l’épreuve, automatismes, planning de révision et exercices corrigés : tout pour préparer sereinement le brevet de maths.' },
  { nom: 'Bac', slug: 'bac', titre: 'Réussir le bac de maths', description: 'Spécialité maths, épreuve anticipée de Première, automatismes : des méthodes et des plannings pour préparer le bac de maths.' },
  { nom: 'Parents', slug: 'parents', titre: 'Accompagner son enfant en maths', description: 'Aider son enfant sans faire à sa place, choisir un soutien adapté, l’encourager au quotidien : des conseils concrets pour les parents.' },
  { nom: 'Orientation', slug: 'orientation', titre: 'Orientation et choix en maths', description: 'Spécialité maths, maths expertes, maths complémentaires : comprendre les options pour bien choisir au lycée.' },
  { nom: 'Primaire', slug: 'primaire', titre: 'Les maths à l’école primaire', description: 'Tables de multiplication, calcul mental, problèmes : des méthodes simples pour accompagner les élèves du CP au CM2.' },
  { nom: 'Conseils', slug: 'conseils', titre: 'Conseils pratiques en maths', description: 'Matériel, outils et bonnes habitudes : des conseils pratiques pour travailler les maths dans de bonnes conditions.' }
]
const PAR_PAGE = 12
// Adresses réservées aux pages du blog : aucun article ne peut les prendre.
const SLUGS_RESERVES = new Set(['rubrique', 'articles', 'page', 'categorie', 'tag', 'recherche.json'])

export const urlRubrique = (r, page = 1) => `${RACINE_BLOG}rubrique/${r.slug}/${page > 1 ? `page/${page}/` : ''}`
export const urlArchive = (page = 1) => `${RACINE_BLOG}articles/${page > 1 ? `page/${page}/` : ''}`

// Rubriques présentes (ordre de RUBRIQUES_BLOG), chacune avec ses articles du plus récent au plus ancien.
export function rubriquesBlog(articles) {
  const connues = new Map(RUBRIQUES_BLOG.map((r) => [r.nom, r]))
  const groupes = new Map()
  for (const a of articles) {
    const nom = a.rubrique || 'Conseils'
    if (!groupes.has(nom)) {
      const r = connues.get(nom) || { nom, slug: slugifier(nom, 40), titre: nom, description: `Les articles du blog OptiTAB consacrés à : ${nom}.` }
      groupes.set(nom, { ...r, articles: [] })
    }
    groupes.get(nom).articles.push(a)
  }
  const rang = (r) => {
    const i = RUBRIQUES_BLOG.findIndex((x) => x.nom === r.nom)
    return i === -1 ? 99 : i
  }
  return [...groupes.values()].sort((x, y) => rang(x) - rang(y))
}

const ICONES = {
  fleche: '<path d="M5 12h14M13 6l6 6-6 6"/>',
  horloge: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  calendrier: '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
  eclair: '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
  livre: '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M4 20.5A2.5 2.5 0 0 0 6.5 23H20v-5"/>'
}
const icone = (nom, cls = 'rg-ico') => `<svg class="${cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">${ICONES[nom]}</svg>`

const dateLongue = (iso) => new Date(`${iso}T12:00:00`).toLocaleDateString('fr-FR', { day: 'numeric', month: 'long', year: 'numeric' })
const dateCourte = (iso) => new Date(`${iso}T12:00:00`).toLocaleDateString('fr-FR', { day: 'numeric', month: 'short', year: 'numeric' })
const sansBalises = (html) => String(html).replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim()
// Typographie française : espace insécable avant ? ! : ; et à l'intérieur des
// guillemets « … » (jamais de signe seul en début ou en fin de ligne).
// Appliquée au texte seulement, pas aux balises.
const typo = (texte) => String(texte).replace(/ ([?!:;»])/g, ' $1').replace(/« /g, '« ')
const typoHtml = (html) => String(html).split(/(<[^>]+>)/).map((morceau) => (morceau.startsWith('<') ? morceau : typo(morceau))).join('')

// ---------- Faits du site dans les articles ----------
// Prix et chiffres jamais tapés dans un article : on écrit un repère, remplacé à
// la construction par la source unique (src/config/faits.js via vitrineContent.js).
//   {{prix.depart}} 3,99 € · {{prix.pass}} 3,99 € · {{prix.passNom}} pass 1 jour
//   {{prix.abonnement}} 4,99 € · {{prix.periode}} semaine · {{prix.mensuel}} 7,99 €
//   {{prix.coursParticuliers}} 25 € · {{chiffres.chapitres}} · {{chiffres.exercices}}
//   {{chiffres.exercicesEnTexte}} « plus de 4 300 » · {{chiffres.classes}}
//   {{classes.premiere}} CE1 (première classe proposée en maths)
const FAITS_BLOG = {
  'prix.depart': vitrinePrix.depart,
  'prix.pass': vitrinePrix.pass.prix,
  'prix.passNom': vitrinePrix.pass.nom.toLowerCase(),
  'prix.abonnement': vitrinePrix.abonnement.prix,
  'prix.periode': vitrinePrix.abonnement.periode,
  'prix.mensuel': vitrinePrix.mensuel,
  'prix.coursParticuliers': `${coursPrixDepart} €`,
  'chiffres.chapitres': chiffresSite.chapitres,
  'chiffres.exercices': chiffresSite.exercices,
  'chiffres.exercicesEnTexte': chiffresSite.exercicesEnTexte,
  'chiffres.classes': chiffresSite.classes,
  // Première classe proposée en maths (« CE1 »), pour écrire « du CE1 à la Terminale ».
  'classes.premiere': vitrineMatieres[0].premiereClasse
}
export const remplirFaits = (texte, fichier) => texte.replace(/\{\{\s*([\w.]+)\s*\}\}/g, (tout, cle) => {
  if (!(cle in FAITS_BLOG)) throw new Error(`${path.basename(fichier)} : repère inconnu ${tout}`)
  return FAITS_BLOG[cle]
})

// ---------- Lecture des articles ----------

function lireArticle(fichier) {
  const source = remplirFaits(fs.readFileSync(fichier, 'utf8').replace(/\r\n/g, '\n'), fichier)
  const m = source.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/)
  if (!m) throw new Error(`${path.basename(fichier)} : bloc d'informations (--- … ---) introuvable`)
  const info = JSON.parse(m[1])
  for (const champ of ['slug', 'titre', 'description', 'publie']) {
    if (!info[champ]) throw new Error(`${path.basename(fichier)} : champ « ${champ} » manquant`)
  }
  const markdown = m[2].trim()

  // Titres de parties : identifiant stable pour le sommaire et les liens directs.
  const titres = []
  const vus = new Set()
  let html = marked.parse(markdown, { gfm: true }).replace(/<h2>([\s\S]*?)<\/h2>/g, (tout, interieur) => {
    let id = slugifier(sansBalises(interieur), 60)
    while (vus.has(id)) id += '-2'
    vus.add(id)
    titres.push({ id, texte: sansBalises(interieur) })
    return `<h2 id="${id}">${interieur}</h2>`
  })
  // Liens sortants : nouvel onglet, sans transmettre de droits (nofollow), sauf
  // les adresses exactes du champ « liensSuivis » (lien accordé à un partenaire,
  // par exemple pour un article invité) : rel="noopener" seulement.
  const suivis = new Set(info.liensSuivis || [])
  const suivisVus = new Set()
  html = html.replace(/<a href="(https?:\/\/(?!www\.optitab\.net)[^"]+)"/g, (tout, href) => {
    if (suivis.has(href)) suivisVus.add(href)
    return `<a href="${href}" target="_blank" rel="${suivis.has(href) ? 'noopener' : 'noopener nofollow'}"`
  })
  for (const href of suivis) {
    if (!suivisVus.has(href)) throw new Error(`${path.basename(fichier)} : « liensSuivis » cite ${href}, absent du texte`)
  }
  // Tableaux comparatifs : chaque cellule reçoit le titre de sa colonne
  // (data-label), affiché devant la valeur quand le tableau passe en fiches
  // empilées sur téléphone (voir .bl-table dans blog.css).
  html = html.replace(/<div class="bl-table"[\s\S]*?<\/table>/g, (bloc) => {
    const titres = [...((bloc.match(/<thead>([\s\S]*?)<\/thead>/) || [])[1] || '').matchAll(/<th\b[^>]*>([\s\S]*?)<\/th>/g)]
      .map((m) => sansBalises(m[1]).replace(/"/g, '&quot;'))
    return bloc.replace(/<tr>([\s\S]*?)<\/tr>/g, (ligne, cellules) => {
      let k = 0
      return `<tr>${cellules.replace(/<(th scope="row"|td)>/g, (o, b) => `<${b} data-label="${titres[k++] || ''}">`)}</tr>`
    })
  })

  const mots = sansBalises(html).split(' ').filter(Boolean).length
  return {
    ...info,
    titre: typo(info.titre),
    modifie: info.modifie || info.publie,
    markdown,
    html: typoHtml(html),
    titres: titres.map((t) => ({ ...t, texte: typo(t.texte) })),
    mots,
    lecture: Math.max(1, Math.round(mots / 220)),
    enBref: (info.enBref || []).map(typo),
    faq: (info.faq || []).map(([q, r]) => [typo(q), typo(r)]),
    lireAussi: info.lireAussi || [],
    classes: (info.liensClasses || []).map((slug) => CLASSES.find((c) => c.slug === slug)).filter(Boolean)
  }
}

export function lireArticles(dossier) {
  if (!fs.existsSync(dossier)) return []
  const articles = fs.readdirSync(dossier)
    .filter((f) => f.endsWith('.md'))
    .map((f) => lireArticle(path.join(dossier, f)))
    .filter((a) => !a.brouillon)
  const slugs = new Set(articles.map((a) => a.slug))
  if (slugs.size !== articles.length) throw new Error('Deux articles ont la même adresse')
  for (const a of articles) if (SLUGS_RESERVES.has(a.slug)) throw new Error(`${a.slug} : adresse réservée aux pages du blog`)
  for (const a of articles) {
    for (const s of a.lireAussi) if (!slugs.has(s)) throw new Error(`${a.slug} : « lireAussi » vers un article inconnu (${s})`)
    for (const [, lien] of a.html.matchAll(/href="\/blog\/([^"/#]+)\/?/g)) {
      if (!slugs.has(lien)) throw new Error(`${a.slug} : lien vers un article inconnu (/blog/${lien}/)`)
    }
  }
  // Ordre : date de publication (plus récent d'abord), puis « ordre » si indiqué.
  articles.sort((a, b) => String(b.publie).localeCompare(String(a.publie)) || (a.ordre ?? 99) - (b.ordre ?? 99))
  // Chaque article connaît sa rubrique (nom, adresse, titre) pour ses liens.
  for (const r of rubriquesBlog(articles)) {
    const info = { nom: r.nom, slug: r.slug, titre: r.titre }
    for (const a of r.articles) a.rub = info
  }
  return articles
}

// ---------- Morceaux de page ----------

function ligneAuteur(a) {
  const date = a.modifie !== a.publie
    ? `Mis à jour le <time datetime="${a.modifie}">${dateLongue(a.modifie)}</time>`
    : `Publié le <time datetime="${a.publie}">${dateLongue(a.publie)}</time>`
  return `<div class="bl-byline">
      <span class="bl-byline__logo" aria-hidden="true"><img src="/favicon-48.png" alt="" width="26" height="26"></span>
      <div>
        <p class="bl-byline__nom">Par ${SIGNATURE}</p>
        <p class="bl-byline__meta"><span>${icone('calendrier')}${date}</span><span>${icone('horloge')}${a.lecture} min de lecture</span></p>
      </div>
    </div>`
}

// Article de l'école primaire (toutes ses classes liées sont en primaire) : les
// encadrés renvoient vers les outils gratuits du primaire, sinon vers les exercices
// corrigés (les cours de maths gratuits sont retirés depuis le 07/12/2026).
const RACINE_RESSOURCES = '/ressources-gratuites/'
const HUB_EXERCICES = `${RACINE_RESSOURCES}exercices-corriges/`
const primaire = (a) => a.classes.length > 0 && a.classes.every((c) => c.cycle === 'primaire')
const OUTILS_PRIMAIRE = [
  ['operations/', 'Poser les opérations'],
  ['tables/table-de-multiplication/', 'Table de multiplication'],
  ['methodes/lire-l-heure/', 'Lire l’heure'],
  ['fiches-a-imprimer/', 'Fiches à imprimer']
]

// Encadré d'action placé au milieu de l'article, avant la 3e partie.
function encartMilieu(a) {
  const [titre, texte, lien, bouton] = primaire(a)
    ? ['Des outils gratuits pour l’école primaire', 'Poser les opérations pas à pas, la table de multiplication, lire l’heure et des fiches à imprimer avec leur corrigé.', RACINE_RESSOURCES, 'Voir les ressources gratuites']
    : ['Entraînez-vous sur de vrais exercices', 'Des exercices de maths corrigés pas à pas, classés par classe et par thème : la méthode, les étapes du calcul et l’erreur fréquente à éviter.', HUB_EXERCICES, 'Voir les exercices corrigés']
  return `<aside class="bl-pause" aria-label="Ressources gratuites OptiTAB">
  <div>
    <p class="bl-pause__titre">${titre}</p>
    <p>${texte}</p>
  </div>
  <a class="rg-btn rg-btn--primary" href="${lien}" data-cta-name="free_resources" data-cta-location="blog_article_milieu">${bouton} ${icone('fleche')}</a>
</aside>`
}

function avecEncart(html, a) {
  let n = 0
  return html.replace(/<h2 /g, (tout) => (++n === 3 ? `${encartMilieu(a)}\n<h2 ` : tout))
}

function sommaire(a) {
  if (a.titres.length < 3) return ''
  const [question, texte, lien, bouton] = primaire(a)
    ? ['Besoin d’une fiche ?', 'Des opérations à poser et des fiches gratuites à imprimer.', RACINE_RESSOURCES, 'Voir les ressources']
    : ['Une méthode qui bloque ?', 'Des exercices corrigés pas à pas, gratuits.', HUB_EXERCICES, 'Voir les exercices']
  return `<aside class="rg-toc bl-toc" aria-label="Sommaire de l’article">
    <details class="rg-toc__box" open><summary>Sommaire</summary><ol>${a.titres.map((t) => `<li><a href="#${t.id}">${e(t.texte)}</a></li>`).join('')}${a.faq.length ? '<li><a href="#questions-frequentes">Questions fréquentes</a></li>' : ''}</ol></details>
    <div class="bl-toc__cta">
      <p><strong>${question}</strong> ${texte}</p>
      <a href="${lien}" data-cta-name="free_resources" data-cta-location="blog_sommaire">${bouton} ${icone('fleche')}</a>
    </div>
  </aside>`
}

// Bas de l'article : les exercices corrigés des classes de l'article (toutes les pages
// s'il n'y en a pas), ou les outils du primaire. exercices = donneesAccueil().exercices.
function blocExercices(a, exercices) {
  if (primaire(a)) {
    return `<section class="bl-classes" aria-labelledby="bl-classes-titre">
    <h2 id="bl-classes-titre">Outils de maths gratuits pour l’école primaire</h2>
    <p>Des méthodes pas à pas et des fiches à imprimer avec leur corrigé, sans inscription.</p>
    <ul>${OUTILS_PRIMAIRE.map(([chemin, titre]) => `<li><a href="${RACINE_RESSOURCES}${chemin}">${icone('livre')}${e(titre)}</a></li>`).join('')}<li><a href="${RACINE_RESSOURCES}" class="bl-classes__tout">Toutes les ressources ${icone('fleche')}</a></li></ul>
  </section>`
  }
  const classes = exercices?.classes || []
  if (!classes.length) return ''
  const slugs = new Set(a.classes.map((c) => c.slug))
  const choisies = classes.filter((c) => slugs.has(c.cle))
  const pages = (choisies.length ? choisies : classes).flatMap((c) => c.pages.map((p) => ({ ...p, classe: /^\d/.test(c.cle) ? c.cle : c.titre })))
  return `<section class="bl-classes" aria-labelledby="bl-classes-titre">
    <h2 id="bl-classes-titre">Exercices de maths corrigés gratuits</h2>
    <p>Par classe et par thème : la méthode, les étapes du calcul et l’erreur fréquente à éviter.</p>
    <ul>${pages.slice(0, 8).map((p) => `<li><a href="${p.url}">${icone('livre')}${e(p.titre)} (${e(p.classe)})</a></li>`).join('')}<li><a href="${exercices.url}" class="bl-classes__tout">Tous les exercices corrigés ${icone('fleche')}</a></li></ul>
  </section>`
}

function blocFaq(a) {
  if (!a.faq.length) return ''
  return `<section class="rg-faq bl-faq" aria-labelledby="questions-frequentes">
    <h2 id="questions-frequentes">Questions fréquentes</h2>
    ${a.faq.map(([q, r]) => `<details class="rg-faq__item"><summary>${e(q)}</summary><p>${e(r)}</p></details>`).join('\n    ')}
  </section>`
}

// Carte d'article : toute la carte mène à l'article (lien du titre étendu en CSS).
function carte(a, { une = false, niveauTitre = 3 } = {}) {
  return `<article class="bl-card${une ? ' bl-card--une' : ''}">
    ${a.image ? `<div class="bl-card__img"><img src="${a.image}" alt="" width="1200" height="630"${une ? ' fetchpriority="high"' : ' loading="lazy" decoding="async"'}></div>` : ''}
    <div class="bl-card__body">
      <p class="bl-card__rubrique">${e(a.rub?.nom || a.rubrique || 'Conseils')}</p>
      <h${niveauTitre} class="bl-card__titre"><a class="bl-card__lien" href="${urlArticle(a)}">${e(a.titre)}</a></h${niveauTitre}>
      <p class="bl-card__desc">${e(a.description)}</p>
      <p class="bl-card__meta">${icone('calendrier')}<time datetime="${a.modifie}">${dateCourte(a.modifie)}</time>${icone('horloge')}<span>${a.lecture} min de lecture</span></p>
      ${une ? `<span class="rg-btn rg-btn--primary bl-card__cta" aria-hidden="true">Lire l’article ${icone('fleche')}</span>` : ''}
    </div>
  </article>`
}

// Rubriques : une rangée de pastilles, qui passe à la ligne (jamais de défilement caché).
function navRubriques(rubs, total, actif) {
  const lien = (href, texte, cle, n) => `<li><a href="${href}"${actif === cle ? ' aria-current="page"' : ''}>${e(texte)}${n !== undefined ? ` <span>${n}</span>` : ''}</a></li>`
  return `<nav class="bl-rubs" aria-label="Rubriques du blog"><ul>
      ${lien(RACINE_BLOG, 'À la une', 'accueil')}
      ${lien(urlArchive(), 'Tous les articles', 'tous', total)}
      ${rubs.map((r) => lien(urlRubrique(r), r.nom, r.slug, r.articles.length)).join('\n      ')}
    </ul></nav>`
}

// Recherche dans les articles (titres, descriptions, mots-clés), chargée au premier usage.
const rechercheBlog = () => blocRecherche({
  index: `${RACINE_BLOG}recherche.json`,
  libelle: 'Rechercher un article du blog',
  placeholder: 'Brevet, fractions, calcul mental…',
  vide: 'Aucun article ne correspond. Essayez un autre mot ou une rubrique.'
})

// Pagination : Précédent, 1 … 4 5 6 … 20, Suivant (des liens simples, lisibles par Google).
function pagination(page, total, url) {
  if (total <= 1) return ''
  const numeros = [...new Set([1, total, page - 1, page, page + 1])].filter((n) => n >= 1 && n <= total).sort((x, y) => x - y)
  const items = []
  let avant = 0
  for (const n of numeros) {
    if (n - avant > 1) items.push('<li class="bl-pages__trou" aria-hidden="true">…</li>')
    items.push(n === page ? `<li><span aria-current="page">${n}</span></li>` : `<li><a href="${url(n)}">${n}</a></li>`)
    avant = n
  }
  return `<nav class="bl-pages" aria-label="Pages de la liste"><ul>
    ${page > 1 ? `<li class="bl-pages__sens"><a href="${url(page - 1)}" rel="prev">← Précédent</a></li>` : ''}
    ${items.join('')}
    ${page < total ? `<li class="bl-pages__sens"><a href="${url(page + 1)}" rel="next">Suivant →</a></li>` : ''}
  </ul></nav>`
}

// « D'autres articles pourraient vous intéresser » : ceux choisis dans
// « lireAussi », complétés à tour de rôle par les articles qui suivent dans la
// liste : chaque article est ainsi proposé par plusieurs autres (avant, les
// mêmes revenaient partout et certains n'étaient liés que depuis l'accueil du blog).
function suggestions(a, articles) {
  const choisis = a.lireAussi.map((s) => articles.find((x) => x.slug === s)).filter(Boolean)
  const i = articles.indexOf(a)
  const suivants = articles.map((_, k) => articles[(i + 1 + k) % articles.length]).filter((x) => x.slug !== a.slug && !choisis.includes(x))
  // D'abord ceux choisis, puis ceux de la même rubrique, puis les autres.
  const autres = [...suivants.filter((x) => x.rub?.slug === a.rub?.slug), ...suivants.filter((x) => x.rub?.slug !== a.rub?.slug)]
  const liste = [...choisis, ...autres].slice(0, 3)
  if (!liste.length) return ''
  return `<section class="bl-suggestions" aria-labelledby="bl-suggestions-titre">
  <div class="rg-wrap">
    <h2 id="bl-suggestions-titre">D’autres articles pourraient vous intéresser</h2>
    <div class="bl-grille">${liste.map((x) => carte(x)).join('')}</div>
  </div>
</section>`
}

// ---------- Pages ----------

export function pageArticle(a, articles, exercices) {
  return `<header class="rg-chap bl-head">
  <div class="rg-wrap">
    ${filAriane(arianeArticle(a))}
    <p class="rg-kicker"><a class="bl-kicker-lien" href="${urlRubrique(a.rub)}">${e(a.rub.nom)}</a></p>
    <h1 class="rg-h1 bl-h1">${e(a.titre)}</h1>
    ${a.chapo ? `<p class="rg-lead bl-chapo">${e(a.chapo)}</p>` : ''}
    ${ligneAuteur(a)}
  </div>
</header>
<div class="rg-wrap rg-reading${a.titres.length >= 3 ? ' rg-reading--toc' : ''}">
  ${sommaire(a)}
  <article class="rg-doc bl-article">
    ${a.image ? `<figure class="bl-cover"><img src="${a.image}" alt="${e(a.imageAlt || a.titre)}" width="1200" height="630" fetchpriority="high"></figure>` : ''}
    ${a.enBref.length ? `<section class="bl-bref" aria-label="En bref"><p class="bl-bref__titre">${icone('eclair')} L’essentiel</p><ul>${a.enBref.map((x) => `<li>${e(x)}</li>`).join('')}</ul></section>` : ''}
    <div class="bl-prose">
${avecEncart(a.html, a)}
    </div>
    <section class="bl-fin" aria-label="Passer à l’action">
      <p class="bl-fin__titre">Prêt à progresser en maths ?</p>
      <p>Commencez gratuitement : un compte gratuit ouvre un aperçu de chaque chapitre, et les exercices corrigés, formulaires et fiches des ressources gratuites sont en libre accès. Quand vous voulez aller plus loin, l’abonnement ouvre toute la classe : cours, fiches, tous les exercices corrigés et le suivi des progrès.</p>
      <div class="bl-fin__actions">
        <a class="rg-btn rg-btn--primary" href="/?compte=inscription" data-cta-name="signup" data-cta-location="blog_article_fin">Créer mon compte gratuit ${icone('fleche')}</a>
        <a class="rg-btn rg-btn--ghost" href="/tarifs" data-cta-name="pricing" data-cta-location="blog_article_fin">Voir les formules</a>
      </div>
      <p class="bl-fin__rassurance">Sans carte bancaire · Sans engagement · Ordinateur, tablette et téléphone</p>
    </section>
    ${blocFaq(a)}
    ${blocExercices(a, exercices)}
  </article>
</div>
${suggestions(a, articles)}
<div class="rg-wrap">${appelsAction('blog_article')}</div>`
}

const arianeArticle = (a) => [['Accueil', '/'], ['Blog', RACINE_BLOG], [a.rub.nom, urlRubrique(a.rub)], [a.titreCourt || a.titre, urlArticle(a)]]

function enteteBlog({ ariane, kicker, titre, lead, rubs, total, actif }) {
  return `<header class="rg-chap bl-head bl-head--blog">
  <div class="rg-wrap">
    ${filAriane(ariane)}
    <p class="rg-kicker">${kicker}</p>
    <h1 class="rg-h1">${e(titre)}</h1>
    ${lead ? `<p class="rg-lead">${e(lead)}</p>` : ''}
    ${rechercheBlog()}
    ${navRubriques(rubs, total, actif)}
  </div>
</header>`
}

export function pageBlog(articles, exercices) {
  const rubs = rubriquesBlog(articles)
  const une = articles.find((a) => a.une) || articles[0]
  const derniers = articles.filter((a) => a !== une).slice(0, 6)
  return `${enteteBlog({
    ariane: [['Accueil', '/'], ['Blog', RACINE_BLOG]],
    kicker: 'Le blog <span class="marque">OptiTAB</span>',
    titre: 'Conseils et méthodes pour progresser en maths',
    lead: 'Travailler un chapitre, préparer le brevet ou le bac, choisir un cours particulier, accompagner son enfant : des conseils concrets, écrits par des professeurs de maths.',
    rubs, total: articles.length, actif: 'accueil'
  })}
<div class="rg-wrap bl-liste">
  ${une ? `<section aria-label="À la une">${carte(une, { une: true, niveauTitre: 2 })}</section>` : '<p class="bl-vide">Les premiers articles arrivent bientôt.</p>'}
  ${derniers.length ? `<section class="bl-sec" aria-labelledby="bl-derniers">
    <div class="bl-sec__tete"><h2 id="bl-derniers">Derniers articles</h2><a href="${urlArchive()}">Tous les articles ${icone('fleche')}</a></div>
    <div class="bl-grille">${derniers.map((a) => carte(a)).join('')}</div>
  </section>` : ''}
  ${rubs.length > 1 ? `<section class="bl-sec" aria-labelledby="bl-rubriques">
    <div class="bl-sec__tete"><h2 id="bl-rubriques">Explorer par rubrique</h2></div>
    <div class="bl-rubcards">${rubs.map((r) => `<article class="bl-rubcard">
      <h3><a href="${urlRubrique(r)}">${e(r.titre)}</a></h3>
      <p>${e(r.description)}</p>
      <ul>${r.articles.slice(0, 3).map((a) => `<li><a href="${urlArticle(a)}">${e(a.titre)}</a></li>`).join('')}</ul>
      <a class="bl-rubcard__tout" href="${urlRubrique(r)}">${r.articles.length > 1 ? `Les ${r.articles.length} articles` : 'Voir l’article'} ${icone('fleche')}</a>
    </article>`).join('')}</div>
  </section>` : ''}
  ${blocExercices({ classes: [] }, exercices)}
</div>
<div class="rg-wrap">${appelsAction('blog_accueil')}</div>`
}

// Pages de liste : toutes les pages de « Tous les articles » et de chaque rubrique.
// Renvoie { chemin, titre, description, contenu, jsonld, page } pour chacune.
export function pagesListes(articles) {
  const rubs = rubriquesBlog(articles)
  const pages = []
  const listes = [
    { cle: 'tous', titre: 'Tous les articles du blog', description: 'Tous les articles du blog OptiTAB : méthodes de travail, brevet, bac, orientation et conseils aux parents pour progresser en maths.', lead: 'Du plus récent au plus ancien.', articles, url: urlArchive, ariane: [['Accueil', '/'], ['Blog', RACINE_BLOG], ['Tous les articles', urlArchive()]] },
    ...rubs.map((r) => ({ cle: r.slug, titre: r.titre, description: r.description, lead: r.description, articles: r.articles, url: (n) => urlRubrique(r, n), ariane: [['Accueil', '/'], ['Blog', RACINE_BLOG], [r.nom, urlRubrique(r)]], kicker: e(r.nom) }))
  ]
  for (const liste of listes) {
    const total = Math.max(1, Math.ceil(liste.articles.length / PAR_PAGE))
    for (let page = 1; page <= total; page++) {
      const morceau = liste.articles.slice((page - 1) * PAR_PAGE, page * PAR_PAGE)
      const suffixe = page > 1 ? ` (page ${page})` : ''
      const chemin = liste.url(page)
      pages.push({
        chemin,
        page,
        titre: `${liste.titre}${suffixe}`,
        description: page > 1 ? `${liste.description} Page ${page} sur ${total}.` : liste.description,
        contenu: `${enteteBlog({
          ariane: page > 1 ? [...liste.ariane, [`Page ${page}`, chemin]] : liste.ariane,
          kicker: liste.kicker || 'Le blog <span class="marque">OptiTAB</span>',
          titre: `${liste.titre}${suffixe}`,
          lead: page === 1 ? liste.lead : '',
          rubs, total: articles.length, actif: liste.cle
        })}
<div class="rg-wrap bl-liste">
  <p class="bl-compte">${liste.articles.length} article${liste.articles.length > 1 ? 's' : ''}${total > 1 ? ` · page ${page} sur ${total}` : ''}</p>
  <div class="bl-grille">${morceau.map((a) => carte(a, { niveauTitre: 2 })).join('')}</div>
  ${pagination(page, total, liste.url)}
</div>
<div class="rg-wrap">${appelsAction(`blog_${liste.cle}`)}</div>`,
        jsonld: jsonldListe({ titre: `${liste.titre}${suffixe}`, description: liste.description, chemin, articles: morceau, ariane: page > 1 ? [...liste.ariane, [`Page ${page}`, chemin]] : liste.ariane })
      })
    }
  }
  return pages
}

// Index de la recherche du blog : [titre, rubrique, adresse, mots en plus]. Volontairement
// court (titre + 5 mots-clés, sans la description) : il reste léger même avec des
// milliers d'articles, et n'est chargé qu'au premier usage de la case.
export function indexRechercheBlog(articles) {
  return articles.map((a) => [a.titre, a.rub?.nom || 'Blog', urlArticle(a), (a.motsCles || []).slice(0, 5).join(' ')])
}

// ---------- Référencement ----------

const ORGA = { '@type': 'EducationalOrganization', '@id': ORGANISATION['@id'], name: ORGANISATION.name, url: ORGANISATION.url, logo: ORGANISATION.logo }
const AUTEUR = { '@type': 'Organization', name: 'Équipe pédagogique OptiTAB', url: `${SITE}/`, parentOrganization: { '@id': ORGANISATION['@id'] } }

export function jsonldArticle(a) {
  const url = absolu(urlArticle(a))
  return [
    {
      '@context': 'https://schema.org',
      '@type': 'BlogPosting',
      '@id': `${url}#article`,
      headline: a.titre.length > 110 ? a.titreSeo || a.titre.slice(0, 110) : a.titre,
      description: a.description,
      image: a.image ? [absolu(a.image)] : undefined,
      datePublished: `${a.publie}T08:00:00+01:00`,
      dateModified: `${a.modifie}T08:00:00+01:00`,
      author: AUTEUR,
      publisher: ORGA,
      mainEntityOfPage: { '@type': 'WebPage', '@id': url },
      isPartOf: { '@type': 'Blog', '@id': `${absolu(RACINE_BLOG)}#blog`, name: 'Le blog OptiTAB' },
      articleSection: a.rub?.nom || a.rubrique || 'Conseils',
      keywords: (a.motsCles || []).join(', '),
      wordCount: a.mots,
      timeRequired: `PT${a.lecture}M`,
      inLanguage: 'fr-FR',
      isAccessibleForFree: true
    },
    a.faq.length ? {
      '@context': 'https://schema.org',
      '@type': 'FAQPage',
      mainEntity: a.faq.map(([q, r]) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: r } }))
    } : null,
    ariane(arianeArticle(a))
  ].filter(Boolean)
}

// Pages de liste : une collection, avec seulement les articles de la page.
function jsonldListe({ titre, description, chemin, articles, ariane: chemins }) {
  const url = absolu(chemin)
  return [
    {
      '@context': 'https://schema.org',
      '@type': 'CollectionPage',
      '@id': `${url}#page`,
      name: titre,
      description,
      url,
      inLanguage: 'fr-FR',
      isPartOf: { '@type': 'Blog', '@id': `${absolu(RACINE_BLOG)}#blog`, name: 'Le blog OptiTAB' },
      publisher: ORGA,
      mainEntity: {
        '@type': 'ItemList',
        numberOfItems: articles.length,
        itemListElement: articles.map((a, i) => ({ '@type': 'ListItem', position: i + 1, url: absolu(urlArticle(a)), name: a.titre }))
      }
    },
    ariane(chemins)
  ]
}

export function jsonldBlog(articles) {
  return [
    { '@context': 'https://schema.org', ...ORGANISATION },
    {
      '@context': 'https://schema.org',
      '@type': 'Blog',
      '@id': `${absolu(RACINE_BLOG)}#blog`,
      name: 'Le blog OptiTAB',
      description: 'Conseils et méthodes pour progresser en maths, du collège au lycée.',
      url: absolu(RACINE_BLOG),
      inLanguage: 'fr-FR',
      publisher: ORGA,
      // Seulement les articles affichés sur l'accueil (à la une + derniers) : la
      // page reste légère même avec des milliers d'articles.
      blogPost: [articles.find((a) => a.une) || articles[0], ...articles.filter((a) => a !== (articles.find((x) => x.une) || articles[0])).slice(0, 6)].filter(Boolean).map((a) => ({
        '@type': 'BlogPosting',
        headline: a.titre,
        url: absolu(urlArticle(a)),
        datePublished: `${a.publie}T08:00:00+01:00`,
        dateModified: `${a.modifie}T08:00:00+01:00`,
        image: a.image ? absolu(a.image) : undefined,
        author: { '@type': 'Organization', name: AUTEUR.name }
      }))
    },
    ariane([['Accueil', '/'], ['Blog', RACINE_BLOG]])
  ]
}

// Balises propres aux articles (réseaux sociaux, date de publication).
export function metaArticle(a) {
  return [
    `<meta property="article:published_time" content="${a.publie}T08:00:00+01:00">`,
    `<meta property="article:modified_time" content="${a.modifie}T08:00:00+01:00">`,
    `<meta property="article:section" content="${e(a.rub?.nom || a.rubrique || 'Conseils')}">`,
    a.image ? `<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta property="og:image:alt" content="${e(a.imageAlt || a.titre)}">` : ''
  ].filter(Boolean).join('\n') + '\n'
}

// Version texte (Markdown) pour les assistants d'IA : les blocs HTML de
// l'article (schéma, encadrés, listes à cocher, « lire aussi ») deviennent du texte.
export function markdownArticle(a) {
  const corps = a.markdown
    .replace(/<figure class="bl-cycle"[\s\S]*?<\/figure>/g, (bloc) => {
      const titre = sansBalises((bloc.match(/<figcaption[^>]*>([\s\S]*?)<\/figcaption>/) || [])[1] || '')
      const etapes = [...bloc.matchAll(/<li>([\s\S]*?)<\/li>/g)].map((m, i) => {
        const nom = sansBalises((m[1].match(/<strong>([\s\S]*?)<\/strong>/) || [])[1] || '')
        const texte = sansBalises(m[1].replace(/<span class="bl-cycle__num">[\s\S]*?<\/span>|<strong>[\s\S]*?<\/strong>/g, ''))
        return `${i + 1}. **${nom}** : ${texte}`
      })
      const boucle = sansBalises((bloc.match(/<p class="bl-cycle__boucle">([\s\S]*?)<\/p>/) || [])[1] || '')
      return `**${titre}**\n\n${etapes.join('\n')}${boucle ? `\n\n${boucle}` : ''}`
    })
    .replace(/<aside class="bl-encart">([\s\S]*?)<\/aside>/g, (tout, interieur) => {
      const titre = sansBalises((interieur.match(/<p class="bl-encart__titre">([\s\S]*?)<\/p>/) || [])[1] || '')
      const texte = sansBalises(interieur.replace(/<p class="bl-encart__titre">[\s\S]*?<\/p>/, ''))
      return `> **${titre}** : ${texte}`
    })
    .replace(/<ul class="bl-check">([\s\S]*?)<\/ul>/g, (tout, interieur) => [...interieur.matchAll(/<li>([\s\S]*?)<\/li>/g)]
      .map((m) => `- ${m[1].replace(/<strong>([\s\S]*?)<\/strong>/g, '**$1**').replace(/<[^>]+>/g, '')}`).join('\n'))
    .replace(/<p class="bl-lire">([\s\S]*?)<\/p>/g, (tout, interieur) => `*${interieur.replace(/<a href="([^"]+)">([\s\S]*?)<\/a>/g, '[$2]($1)').replace(/<[^>]+>/g, '')}*`)
    .replace(/\]\(\//g, `](${SITE}/`)
  return `# ${a.titre}

> ${a.description}

Par ${SIGNATURE}. Publié le ${dateLongue(a.publie)}${a.modifie !== a.publie ? `, mis à jour le ${dateLongue(a.modifie)}` : ''}. Source : ${absolu(urlArticle(a))}

## L’essentiel

${a.enBref.map((x) => `- ${x}`).join('\n')}

${corps}
${a.faq.length ? `\n## Questions fréquentes\n\n${a.faq.map(([q, r]) => `### ${q}\n\n${r}`).join('\n\n')}\n` : ''}`
}

export function llmsBlog(articles) {
  if (!articles.length) return ''
  const rubs = rubriquesBlog(articles)
  const recents = articles.slice(0, 200)
  return `\n## Blog (conseils et méthodes)\n\n- [Le blog OptiTAB](${absolu(RACINE_BLOG)})\n- [Tous les articles](${absolu(urlArchive())})\n${rubs.map((r) => `- [${r.titre}](${absolu(urlRubrique(r))}) : ${r.description}`).join('\n')}\n\n### Articles${articles.length > recents.length ? ` (les ${recents.length} plus récents)` : ''}\n\n${recents.map((a) => `- [${a.titre}](${absolu(urlArticle(a))}) : ${a.description} Version texte : ${absolu(urlArticle(a))}index.md`).join('\n')}\n`
}
