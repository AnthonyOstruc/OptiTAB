// Génère les pages statiques des ressources gratuites (lancé après « vite
// build », voir « postbuild » dans package.json). Chaque page contient tout
// son texte, ses formules (SVG + MathML) et ses figures : Google et les
// assistants d'IA la lisent sans exécuter de JavaScript.
//
//   node scripts/ressources/generer.mjs [--sortie dossier] [--classes 3e,terminale] [--limite 3]
//
// Source : l'export public vérifié dans contenu/ressources/. La construction
// ne contacte pas le backend. Actualisation explicite : npm run ressources:actualiser.
import crypto from 'node:crypto'
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { lireInstantane } from './instantane.mjs'
import { composerFormules, feuilleMathJax, preparerRendu } from './rendu.mjs'
import { RACINE, absolu, gabarit, pageAccueil, pageRedirection, urlClasse, urlMarkdown } from './pages.mjs'
import {
  ANCIENNES_ADRESSES, RACINE_BLOG, indexRechercheBlog, jsonldArticle, jsonldBlog, lireArticles, llmsBlog,
  markdownArticle, metaArticle, pageArticle, pageBlog, pagesListes, urlArticle
} from './blog.mjs'
import {
  RUBRIQUES, donneesAccueil, figuresAPublier, jsonldFormulaire, jsonldFormulaires,
  lireFormulaires, llmsFormulaires, markdownFormulaire, pageFormulaire, pageFormulaires, rendreFormulaire, urlFormulaire
} from './formulaires.mjs'
import { correspondances, faqAccueil, jsonldAccueil, llmsTxt, markdownAccueil, planDuSite } from './seo.mjs'
import { HUB_EXERCICES, adressesChapitre, preparerRetraits } from './retraits.mjs'

const ICI = path.dirname(fileURLToPath(import.meta.url))
const FRONT = path.resolve(ICI, '..', '..')

const args = process.argv.slice(2)
const option = (nom, defaut) => {
  const i = args.indexOf(`--${nom}`)
  return i >= 0 ? args[i + 1] : defaut
}
const SORTIE = path.resolve(option('sortie', path.join(FRONT, 'dist')))
const FILTRE_CLASSES = option('classes', '') ? option('classes').split(',') : null
const LIMITE = Number(option('limite', 0)) || 0
const FORMULAIRES_SEULS = args.includes('--formulaires-seuls')

const debut = Date.now()
const journal = (...m) => console.log('[ressources]', ...m)

function ecrire(chemin, contenu) {
  const cible = path.join(SORTIE, chemin.replace(/^\/+/, ''))
  fs.mkdirSync(path.dirname(cible), { recursive: true })
  fs.writeFileSync(cible, contenu)
}
const ecrirePage = (url, html) => ecrire(`${url}index.html`, html)

// Mesure d'audience (consentement + Google Tag Manager), reprise telle quelle
// du index.html construit par Vite pour rester identique au reste du site.
function suiviDuSite() {
  const fichier = path.join(SORTIE, 'index.html')
  if (!fs.existsSync(fichier)) return { suivi: '', suiviCorps: '' }
  const html = fs.readFileSync(fichier, 'utf8')
  const scripts = html.match(/<script>[\s\S]*?<\/script>/g) || []
  const consentement = scripts.find((s) => s.includes('optitab_cookie_consent_v1')) || ''
  const gtm = scripts.find((s) => s.includes('googletagmanager.com/gtm.js')) || ''
  const noscript = (html.match(/<noscript><iframe src="https:\/\/www\.googletagmanager\.com[\s\S]*?<\/noscript>/) || [''])[0]
  if (gtm.includes('%VITE_GTM_ID%')) return { suivi: consentement, suiviCorps: '' }
  return { suivi: [consentement, gtm].filter(Boolean).join('\n'), suiviCorps: noscript }
}

function feuilleDeStyle() {
  const parties = [
    fs.readFileSync(path.join(ICI, 'ressources.css'), 'utf8'),
    fs.readFileSync(path.join(ICI, 'blog.css'), 'utf8'),
    fs.readFileSync(path.join(ICI, 'formulaires.css'), 'utf8'),
    fs.readFileSync(path.join(ICI, 'exercices.css'), 'utf8'),
    '/* Contenus de cours (styles du site) */',
    fs.readFileSync(path.join(FRONT, 'src/styles/scientific-content.css'), 'utf8'),
    fs.readFileSync(path.join(FRONT, 'src/styles/optitab-doc.css'), 'utf8'),
    '/* Formules (MathJax) */',
    feuilleMathJax()
  ]
  const css = parties.join('\n')
  const empreinte = crypto.createHash('sha1').update(css).digest('hex').slice(0, 10)
  const chemin = `${RACINE}assets/ressources.${empreinte}.css`
  ecrire(chemin, css)
  return chemin
}

let totalFormules = 0
const latexRestant = []
function finaliser(url, page) {
  const { html, formules } = composerFormules(page.contenu)
  totalFormules += formules
  // Contrôle : aucune formule ne doit rester en LaTeX brut dans le texte affiché.
  const texte = html.replace(/<(pre|code|script|style)[\s\S]*?<\/\1>/gi, '').replace(/<[^>]+>/g, ' ')
  const restes = texte.match(/\\\(|\\\[|\$\$|\$[^$\s][^$<]{0,80}\$/g)
  if (restes) latexRestant.push(`${url} : ${restes.slice(0, 2).join(' | ')}`)
  ecrirePage(url, gabarit({ ...page, contenu: html, chemin: url }))
}

async function main() {
  const { catalogue, manifeste } = lireInstantane()
  journal(`catalogue public local du ${manifeste.genereLe}, vérifié ; aucun appel au backend`)
  // Formulaires et tables (contenu/formulaires/, contenu/tables/) : lus avant
  // tout filtre, leurs liens vers les chapitres sont vérifiés sur le catalogue complet.
  const formulaires = Object.entries(RUBRIQUES).flatMap(([categorie, r]) => (
    lireFormulaires(path.join(FRONT, 'contenu', r.dossier), catalogue, categorie)))
  // Exercices corrigés par classe : pied de page de toutes les pages, bas des articles du blog.
  catalogue.exercicesCorriges = donneesAccueil(formulaires).exercices
  if (FILTRE_CLASSES || LIMITE) {
    const filtrer = (classes) => classes
      .filter((c) => !FILTRE_CLASSES || FILTRE_CLASSES.includes(c.slug))
      .map((c) => {
        if (!LIMITE) return c
        const garder = new Set(c.chapitres.slice(0, LIMITE))
        return { ...c, chapitres: c.chapitres.filter((ch) => garder.has(ch)), themes: c.themes.map((t) => ({ ...t, chapitres: t.chapitres.filter((ch) => garder.has(ch)) })).filter((t) => t.chapitres.length) }
      })
    catalogue.classes = filtrer(catalogue.classes)
    catalogue.chapitres = catalogue.classes.flatMap((c) => c.chapitres)
    catalogue.pc.classes = filtrer(catalogue.pc.classes)
    catalogue.pc.chapitres = catalogue.pc.classes.flatMap((c) => c.chapitres)
  }
  if (!catalogue.chapitres.length) throw new Error('Aucun chapitre gratuit lu : construction arrêtée.')
  journal(`anciens cours gratuits à rediriger : maths ${catalogue.classes.length} classes et ${catalogue.chapitres.length} chapitres, physique-chimie ${catalogue.pc.classes.length} classes et ${catalogue.pc.chapitres.length} chapitres`)

  await preparerRendu()
  const ctx = { css: feuilleDeStyle(), ...suiviDuSite() }
  const plan = []

  // Aperçu rapide (--formulaires-seuls) : seulement les pages des formulaires,
  // sans toucher aux autres pages, au plan du site ni à llms.txt.
  if (FORMULAIRES_SEULS) {
    genererFormulaires(formulaires, catalogue, ctx, plan)
    journal(`formulaires seuls : ${formulaires.length} page(s), ${totalFormules} formules, en ${Math.round((Date.now() - debut) / 1000)} s → ${SORTIE}`)
    if (latexRestant.length) latexRestant.forEach((l) => journal('ATTENTION LaTeX non composé :', l))
    return
  }

  // Accueil des ressources : titre, description, introduction, chiffres, classes et date
  // calculés à partir des pages (donneesAccueil) ; même contenu dans sa version texte.
  const accueil = donneesAccueil(formulaires)
  const faqAccueilPage = faqAccueil(accueil)
  finaliser(RACINE, {
    titre: accueil.titre,
    description: accueil.description,
    contenu: pageAccueil(faqAccueilPage, accueil),
    catalogue, ctx,
    markdown: `${RACINE}index.md`,
    jsonld: jsonldAccueil(accueil, faqAccueilPage)
  })
  ecrire(`${RACINE}index.md`, markdownAccueil(accueil, faqAccueilPage))
  plan.unshift({ chemin: RACINE, modifie: accueil.modifie })

  // Index de la recherche de l'accueil : [titre, rubrique, adresse, mots en plus].
  const index = formulaires.map((f) => [f.titre, RUBRIQUES[f.categorie || 'formulaire']?.court || 'Formulaire', urlFormulaire(f), [f.resume, f.theme, ...f.motsCles].filter(Boolean).join(' ')])
  ecrire(`${RACINE}recherche.json`, JSON.stringify(index))

  // Anciennes pages d'accueil des ressources : la liste des exercices corrigés ou l'accueil.
  ecrirePage(`${RACINE}exercices/`, pageRedirection(HUB_EXERCICES, 'Exercices corrigés de maths'))
  for (const ancien of ['cours/', 'syntheses/', 'maths/']) ecrirePage(`${RACINE}${ancien}`, pageRedirection(RACINE))
  // Pages déplacées (champ « anciennesAdresses ») : chaque ancienne adresse renvoie
  // vers la nouvelle (exercices de physique-chimie, rubrique à part depuis le 11/12/2026).
  const adressesActuelles = new Set(formulaires.map(urlFormulaire))
  for (const f of formulaires) {
    for (const ancienne of f.anciennesAdresses || []) {
      if (!/^\/ressources-gratuites\/.+\/$/.test(ancienne) || adressesActuelles.has(ancienne)) throw new Error(`${f.categorie} ${f.slug} : ancienne adresse invalide ou encore utilisée (${ancienne})`)
      ecrirePage(ancienne, pageRedirection(urlFormulaire(f), f.titreCourt))
      ecrire(`${ancienne}index.md`, `# ${f.titre}\n\nCette page a changé d’adresse : [${f.titre}](${absolu(urlFormulaire(f))})\n`)
    }
  }
  // Cours gratuits retirés le 07/12/2026, en maths puis en physique-chimie (et le CP,
  // retiré le 01/12/2026) : chaque ancienne page (classe, cours, fiche, exercices) renvoie
  // vers la page gratuite la plus proche (règles dans retraits.mjs) ; sa version texte (index.md) l'indique.
  const retraits = preparerRetraits(formulaires, { chapitresPc: FILTRE_CLASSES || LIMITE ? undefined : catalogue.pc.chapitres })
  const matiereDe = (classe) => (classe.matiere?.slug === 'physique-chimie' ? 'physique-chimie' : 'maths')
  const versionTexte = (titre, classe, cible) => `# ${titre}\n\nCette page de cours de ${matiereDe(classe)} n’est plus en accès libre sur OptiTAB. Page gratuite la plus proche : [${retraits.nom(cible)}](${absolu(cible)})\n`
  const nbRedirections = { maths: 0, 'physique-chimie': 0 }
  for (const classe of [...catalogue.classes, ...catalogue.retirees, ...catalogue.pc.classes]) {
    const matiere = matiereDe(classe)
    const cible = retraits.pageClasse(classe)
    ecrirePage(urlClasse(classe), pageRedirection(cible, retraits.nom(cible)))
    ecrire(`${urlClasse(classe)}index.md`, versionTexte(`Ancienne page ${matiere === 'maths' ? 'des maths' : 'de physique-chimie'} de ${classe.court}`, classe, cible))
    nbRedirections[matiere]++
    for (const ch of classe.chapitres) {
      const cibleCh = retraits.pageChapitre(ch)
      const page = pageRedirection(cibleCh, retraits.nom(cibleCh))
      for (const url of adressesChapitre(ch)) ecrirePage(url, page)
      ecrire(urlMarkdown(ch), versionTexte(`${ch.titre} (${matiere} ${classe.court})`, classe, cibleCh))
      nbRedirections[matiere] += 3
    }
  }
  journal(`cours gratuits retirés : ${nbRedirections.maths} anciennes adresses de maths et ${nbRedirections['physique-chimie']} de physique-chimie redirigées`)
  // Anciennes adresses de cours, fiches et exercices (lues par l'application).
  ecrire(`${RACINE}redirections.json`, JSON.stringify(correspondances(catalogue, retraits)))

  // Blog (articles écrits dans contenu/blog/) : son propre plan du site (sitemap-blog.xml),
  // pour suivre son indexation à part dans la Search Console.
  const planBlog = []
  const articles = lireArticles(path.join(FRONT, 'contenu', 'blog'))
  for (const a of articles) {
    const url = urlArticle(a)
    ecrirePage(url, gabarit({
      titre: a.titreSeo || a.titre,
      description: a.description,
      chemin: url,
      contenu: pageArticle(a, articles, catalogue.exercicesCorriges),
      catalogue, ctx, type: 'article',
      image: a.image ? absolu(a.image) : undefined,
      markdown: `${url}index.md`,
      motsCles: (a.motsCles || []).join(', '),
      meta: metaArticle(a),
      jsonld: jsonldArticle(a)
    }))
    ecrire(`${url}index.md`, markdownArticle(a))
    planBlog.push({ chemin: url, modifie: a.modifie, images: a.image ? [absolu(a.image)] : [] })
  }
  ecrirePage(RACINE_BLOG, gabarit({
    titre: 'Blog : conseils et méthodes pour progresser en maths',
    description: 'Conseils concrets pour progresser en maths du collège au lycée : méthodes de travail, brevet, bac, aide aux parents. Écrit par un professeur de maths.',
    chemin: RACINE_BLOG,
    contenu: pageBlog(articles, catalogue.exercicesCorriges),
    catalogue, ctx,
    image: articles[0]?.image ? absolu(articles[0].image) : undefined,
    jsonld: jsonldBlog(articles)
  }))
  planBlog.unshift({ chemin: RACINE_BLOG, modifie: articles[0]?.modifie })
  // Listes découpées en pages : « Tous les articles » et une par rubrique. Seule
  // la première page de chaque liste va dans le plan du site (les suivantes sont
  // reliées par la pagination).
  const listes = pagesListes(articles)
  for (const l of listes) {
    ecrirePage(l.chemin, gabarit({ titre: l.titre, description: l.description, chemin: l.chemin, contenu: l.contenu, catalogue, ctx, jsonld: l.jsonld }))
    if (l.page === 1) planBlog.push({ chemin: l.chemin, modifie: articles[0]?.modifie })
  }
  ecrire(`${RACINE_BLOG}recherche.json`, JSON.stringify(indexRechercheBlog(articles)))
  for (const ancien of ANCIENNES_ADRESSES) ecrirePage(`${RACINE_BLOG}${ancien}`, pageRedirection(RACINE_BLOG, 'Blog'))
  journal(`blog : ${articles.length} article(s), ${listes.length} page(s) de liste`)

  // Formulaires de maths
  genererFormulaires(formulaires, catalogue, ctx, plan)
  journal(`formulaires et tables : ${formulaires.length}`)

  // Date de l'accueil des ressources (plan du site, page, données structurées) : celle de
  // la page la plus récente qu'il présente (accueil.modifie), pas la date de construction,
  // sinon Google ne se fie plus aux dates du plan.
  ecrire('sitemap-ressources.xml', planDuSite(plan))
  ecrire('sitemap-blog.xml', planDuSite(planBlog))
  ecrire('llms.txt', llmsTxt(accueil) + llmsFormulaires(formulaires) + llmsBlog(articles))
  retirerAnciennesAdresses()

  journal(`${plan.length} pages de ressources et ${planBlog.length} pages du blog dans les plans du site, ${totalFormules} formules composées, en ${Math.round((Date.now() - debut) / 1000)} s → ${SORTIE}`)
  if (latexRestant.length) {
    journal(`ATTENTION : LaTeX non composé sur ${latexRestant.length} page(s) :`)
    latexRestant.slice(0, 15).forEach((l) => journal('   ', l))
  }
}

// Pages des formulaires (contenu/formulaires/) et page qui les liste.
function genererFormulaires(formulaires, catalogue, ctx, plan) {
  const titresParPage = new Map()
  for (const f of formulaires) {
    const url = urlFormulaire(f)
    const rendu = rendreFormulaire(f)
    titresParPage.set(`${f.categorie}/${f.slug}`, rendu.titres)
    for (const [source, adresse] of figuresAPublier(f)) ecrire(adresse, fs.readFileSync(source))
    finaliser(url, {
      titre: f.titreSeo || f.titre,
      description: f.description,
      contenu: pageFormulaire(f, rendu, formulaires),
      catalogue, ctx, type: 'article',
      // Image de partage : la vignette (figure la plus parlante), sinon la première figure.
      image: f.figures.length ? absolu(figuresAPublier(f)[Math.max(0, f.figures.findIndex((fig) => fig.nom === f.vignette))][1]) : undefined,
      markdown: `${url}index.md`,
      motsCles: f.motsCles.join(', '),
      jsonld: jsonldFormulaire(f, rendu.titres)
    })
    ecrire(`${url}index.md`, markdownFormulaire(f, formulaires))
    plan.push({ chemin: url, modifie: f.modifie, images: figuresAPublier(f).map(([, adresse]) => absolu(adresse)) })
  }
  // Une page de liste par rubrique (formulaires, tables).
  for (const [categorie, r] of Object.entries(RUBRIQUES)) {
    const liste = formulaires.filter((f) => f.categorie === categorie)
    if (!liste.length) continue
    finaliser(r.racine, {
      titre: r.titreSeo,
      description: r.description,
      contenu: pageFormulaires(liste, categorie, '', titresParPage),
      catalogue, ctx,
      jsonld: jsonldFormulaires(liste, categorie)
    })
    plan.splice(1, 0, { chemin: r.racine, modifie: liste.map((f) => f.modifie).sort().pop() })
  }
}

// Les anciennes adresses des ressources gratuites quittent les plans du site
// généraux : les nouvelles pages sont dans sitemap-ressources.xml, le blog dans sitemap-blog.xml.
function retirerAnciennesAdresses() {
  for (const nom of ['sitemap.xml']) {
    const fichier = path.join(SORTIE, nom)
    if (!fs.existsSync(fichier)) continue
    const xml = fs.readFileSync(fichier, 'utf8')
    const nettoye = xml.replace(/\s*<url>(?:(?!<\/url>)[\s\S])*?\/(?:ressources-gratuites|blog)(?:(?!<\/url>)[\s\S])*?<\/url>/g, '')
    if (nettoye !== xml) fs.writeFileSync(fichier, nettoye)
  }
}

main().catch((erreur) => {
  console.error('[ressources] ÉCHEC :', erreur?.stack || erreur)
  process.exit(1)
})
