// Film de démonstration de l'accueil (ordinateur et téléphone), tourné sur la
// véritable interface Vue construite en local, avec un compte élève fictif.
// Aucun appel à l'API de production : toutes les requêtes /api sont servies ici.
//
//   node ./node_modules/vite/bin/vite.js build --outDir scripts/demo-video/.work/build-demo --emptyOutDir
//   node ./node_modules/vite/bin/vite.js preview --outDir scripts/demo-video/.work/build-demo --port 4178 --strictPort --host 127.0.0.1
//   node scripts/demo-video/record-current.mjs desktop|mobile
//   python scripts/demo-video/encode-current.py desktop|mobile
//
// Déroulé (mis à jour le 2026-12-07) : tableau de bord (objectif du jour, XP, notes
// de quiz) ; « Calcul intégral » : schéma du cours, exercice et correction illustrée ;
// passage à la physique-chimie ; « Mouvement dans un champ uniforme » : quiz 1 en
// entier (schéma dans chaque question, correction illustrée), note sur 20, XP gagnés
// et objectif du jour atteint.
import fs from 'node:fs'
import path from 'node:path'
import { chromium } from 'playwright'

const mode = process.argv[2] === 'mobile' ? 'mobile' : 'desktop'
const mobile = mode === 'mobile'
const work = path.resolve('scripts/demo-video/.work/current-' + mode)
fs.rmSync(work, { recursive: true, force: true })
fs.mkdirSync(work, { recursive: true })

// ---------------------------------------------------------------------------
// Contenus : instantanés des chapitres en ligne (cours/format_v1/chantier)
// ---------------------------------------------------------------------------
const images = (list) => (list || []).map((i) => ({ ...i, image: i.url, alt_text: i.alt }))
function loadChapter(folder) {
  const source = path.resolve('cours/format_v1/chantier', folder, 'source_en_ligne')
  const read = (name) => fs.readFileSync(path.join(source, name), 'utf8')
  const meta = JSON.parse(read('meta.json'))
  const stripTitle = (txt) => txt.replace(/^Titre:.*?\r?\n\s*/s, '')
  const course = stripTitle(read(`cours_${meta.cours[0].id}.txt`))
  const sheet = stripTitle(read(`fiche_${meta.fiches[0].id}.txt`))
  const rawExercises = read('exercices.txt').split(/(?:^|\r?\n)=== /).filter(Boolean)
  const exercises = meta.exercices.map((ex) => {
    const block = rawExercises.find((t) => new RegExp(`(?:^|\\n)Id: ${ex.id}(?:\\r?\\n)`).test(t)) || ''
    const parts = block.split(/\r?\n(?:Énoncé|Étapes|Solution):\s*/)
    return { id: ex.id, titre: ex.titre, difficulty: 'easy', instruction: parts[1] || '', etapes: parts[2] || '', solution: parts[3] || '', images: images(ex.images) }
  })
  return { meta, course, sheet, exercises }
}
const maths = loadChapter('terminale/89_calcul-integral')
const physics = loadChapter('terminale-pc/446_mouvement-dans-un-champ-uniforme')
const contenus = new Map([[String(maths.meta.notion), maths], [String(physics.meta.notion), physics]])
// L'onglet Exercices les range par identifiant : position de « Aire entre deux courbes »
const MATHS_EXERCICE = maths.meta.exercices.map((e) => e.id).sort((a, b) => a - b).indexOf(1235)
const PHYSIQUE_QUIZ = JSON.parse(fs.readFileSync(path.resolve('src/data/quiz', `${physics.meta.notion}.json`), 'utf8')).quiz[0]
if (MATHS_EXERCICE < 0 || PHYSIQUE_QUIZ.questions.length !== 5) throw Error('Contenus de démonstration introuvables')

// Liste réelle des chapitres de Terminale (maths puis physique-chimie)
const THEMES = {
  42: 'Géométrie dans l’espace', 43: 'Analyse', 44: 'Probabilités', 45: 'Algorithmique', 118: 'Sujets type bac',
  155: 'Nombres complexes', 156: 'Arithmétique', 157: 'Graphes et matrices',
  130: 'Constitution et transformations de la matière', 131: 'Mouvement et interactions', 132: 'Énergie et transferts',
  133: 'Ondes et signaux', 134: 'Mesures et incertitudes'
}
function publishedChapters(level, matiere, matiereId) {
  const dir = path.resolve('cours/format_v1/chantier', level)
  return fs.readdirSync(dir, { withFileTypes: true }).filter((e) => e.isDirectory()).flatMap((e) => {
    const d = path.join(dir, e.name)
    try {
      const state = JSON.parse(fs.readFileSync(path.join(d, 'etat.json'), 'utf8'))
      if (state.statut !== 'importe') return []
      const m = JSON.parse(fs.readFileSync(path.join(d, 'source_en_ligne/meta.json'), 'utf8'))
      return [{ id: m.notion, titre: m.titre, theme: THEMES[m.theme] || matiere, theme_id: m.theme, matiere_id: matiereId, matiere, classe: 'Terminale', exercices: (m.exercices || []).length, acquis: 0, a_revoir: 0, faits: 0 }]
    } catch { return [] }
  }).sort((a, b) => a.id - b.id)
}

// ---------------------------------------------------------------------------
// Compte fictif : une élève de Terminale au milieu de l'année
// ---------------------------------------------------------------------------
// Date du film : un jeudi après-midi, pour que la semaine de l'objectif du jour soit déjà remplie
const maintenant = new Date('2026-12-10T16:40:00+01:00').getTime()
const ilYa = (heures) => new Date(maintenant - heures * 3600000).toISOString()
const profile = { id: 999999, first_name: 'Camille', last_name: 'Martin', email: 'demo@example.invalid', is_active: true, email_verified: true, role: 'student', niveau_pays: { id: 25, nom: 'Terminale' }, pays: { id: 1, nom: 'France' }, xp: 410, level: 6, xp_to_next: 80 }
const chapters = [...publishedChapters('terminale', 'Mathématiques', 1), ...publishedChapters('terminale-pc', 'Physique-chimie', 2)]
for (const id of [maths.meta.notion, physics.meta.notion]) if (!chapters.some((c) => c.id === id)) throw Error(`Chapitre ${id} absent`)
// [faits, acquis, dernière activité en heures]
const PROGRES = { 81: [10, 10, 220], 82: [11, 9, 170], 84: [7, 5, 120], 85: [13, 12, 60], 87: [9, 7, 30], 89: [6, 4, 2], 444: [12, 11, 96], 445: [8, 6, 48] }
const partie = (quiz, n) => quiz.parties?.[n] || ''
const quizMaths = JSON.parse(fs.readFileSync(path.resolve('src/data/quiz/85.json'), 'utf8'))
const quizNotes = {
  85: { 1: [17, 20, 80], 2: [16, 16, 60], 3: [14, 14, 59] },
  89: { 1: [16, 16, 3] },
  444: { 1: [20, 20, 100], 2: [18, 18, 97] },
  445: { 1: [14, 14, 50] }
}
function bilanQuiz(notion, notes) {
  const par = {}
  for (const [num, [derniere, meilleure, h]] of Object.entries(notes)) par[num] = { derniere, meilleure, essais: derniere === meilleure ? 1 : 2, quand: ilYa(h), a_revoir: [] }
  const nums = Object.keys(par)
  const moy = (k) => Math.round((nums.reduce((s, n) => s + par[n][k], 0) / nums.length) * 10) / 10
  const aRevoir = notion === 85 ? [partie(quizMaths, 2)].filter(Boolean) : []
  return { derniere: moy('derniere'), meilleure: moy('meilleure'), essais: nums.length, quand: nums.map((n) => par[n].quand).sort().pop(), a_revoir: aRevoir, faits: nums.map(Number), par_quiz: par }
}
for (const c of chapters) {
  const p = PROGRES[c.id]
  if (p) {
    c.faits = Math.min(p[0], c.exercices)
    c.acquis = Math.min(p[1], c.faits)
    c.a_revoir = c.faits - c.acquis
    c.derniere_activite = ilYa(p[2])
  }
  if (quizNotes[c.id]) c.quiz = bilanQuiz(c.id, quizNotes[c.id])
}
// Statuts des exercices de « Calcul intégral » : 4 acquis, 2 à revoir (comme au tableau de bord)
const STATUTS = [[1231, true], [1232, true], [1233, true], [1234, true], [1236, false], [1238, false]]
  .map(([exercice, est_correct], i) => ({ id: 9000 + i, exercice, est_correct }))
const titreExo = (chap, id) => chap.meta.exercices.find((e) => e.id === id)?.titre || ''
const aRevoir = [
  { exercice_id: 1236, exercice: titreExo(maths, 1236), notion_id: 89, notion: 'Calcul intégral', quand: ilYa(3) },
  { exercice_id: 1238, exercice: titreExo(maths, 1238), notion_id: 89, notion: 'Calcul intégral', quand: ilYa(4) },
  { exercice_id: null, exercice: 'Entraînement - Fonction composée et dérivée', notion_id: 87, notion: 'Dérivation et convexité', quand: ilYa(30) },
  { exercice_id: null, exercice: 'Problème - Le pendule qui s’amortit', notion_id: 445, notion: 'Deuxième loi de Newton', quand: ilYa(48) }
].filter((x) => x.exercice)

// Objectif du jour : 4 jours de série, 12 XP aujourd'hui sur 20, niveau 6
function assiduite(xpJour) {
  const today = new Date(maintenant)
  const lundi = new Date(today)
  lundi.setDate(today.getDate() - ((today.getDay() + 6) % 7))
  const iso = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`
  const semaine = Array.from({ length: 7 }, (_, i) => {
    const d = new Date(lundi)
    d.setDate(lundi.getDate() + i)
    const passe = iso(d) < iso(today)
    const auj = iso(d) === iso(today)
    const xp = passe ? [26, 22, 31, 24, 28, 23][i % 6] : auj ? xpJour : 0
    return { jour: iso(d), xp, atteint: (passe && xp >= 20) || (auj && xpJour >= 20), aujourd_hui: auj, futur: iso(d) > iso(today) }
  })
  const xpTotal = 410 + (xpJour - 12)
  return {
    objectif: 20, xp_jour: xpJour, objectif_atteint: xpJour >= 20, serie: xpJour >= 20 ? 5 : 4, meilleure_serie: 9, joker_disponible: true,
    semaine, jours_atteints_semaine: semaine.filter((j) => j.atteint).length, xp_semaine: semaine.reduce((t, j) => t + j.xp, 0),
    niveau: { numero: 6, nom: 'Confirmé', xp: xpTotal, xp_debut: 360, xp_suivant: 490, xp_restants: 490 - xpTotal, progression: Math.round(((xpTotal - 360) / 130) * 100) },
    badges: [
      { cle: 'chapitre:81', type: 'chapitre', titre: 'Chapitre maîtrisé', detail: 'Limites et convergence des suites' },
      { cle: 'serie:7', type: 'serie', titre: 'Série de 7 jours', detail: 'Objectif du jour atteint 7 jours de suite' }
    ],
    chapitres_maitrises: 1
  }
}
let xpJour = 12
const progression = () => ({
  niveau: 'Terminale', chapitres: chapters, a_revoir: aRevoir, assiduite: assiduite(xpJour),
  derniere_activite: { notion_id: 89, notion: 'Calcul intégral', exercice_id: 1235, quand: ilYa(2) }
})
const tendance = [4, 3, 5, 2, 4, 3, 0].map((total, i) => ({ date: new Date(maintenant - (6 - i) * 86400000).toISOString().slice(0, 10), total, correct: Math.max(0, total - (i % 3 === 0 ? 1 : 0)) }))
const overview = { metrics: { done_total: 66, acquired_count: 54, not_acquired_count: 12, weekly_done: 21, weekly_goal: 20, weekly_progress: 100 }, weekly_trend: tendance, last_activities: [], by_matieres: [] }

// ---------------------------------------------------------------------------
// Navigateur
// ---------------------------------------------------------------------------
const taille = mobile ? { width: 390, height: 844 } : { width: 1280, height: 800 }
const browser = await chromium.launch({ channel: 'chrome', headless: true })
const context = await browser.newContext({ viewport: taille, deviceScaleFactor: 1, isMobile: mobile, hasTouch: mobile, locale: 'fr-FR', timezoneId: 'Europe/Paris', recordVideo: { dir: work, size: taille } })
await context.clock.setSystemTime(maintenant)
await context.addInitScript(() => {
  const payload = btoa(JSON.stringify({ exp: Math.floor(Date.now() / 1000) + 86400 }))
  localStorage.setItem('access_token', 'demo.' + payload + '.signature')
  localStorage.setItem('optitab_cookie_consent_v1', JSON.stringify({ analytics: 'denied', marketing: 'denied', expiresAt: Date.now() + 1e10 }))
  // Tirages reproductibles (ordre des réponses du quiz, félicitations)
  let graine = 20261207
  Math.random = () => {
    graine = (graine + 0x6d2b79f5) | 0
    let t = Math.imul(graine ^ (graine >>> 15), 1 | graine)
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296
  }
})
const inconnues = new Set()
await context.route('**/api/**', async (route) => {
  const req = route.request()
  const u = new URL(req.url())
  const p = u.pathname
  if (!p.startsWith('/api/')) return route.continue()
  const notion = u.searchParams.get('notion')
  const item = contenus.get(notion) || maths
  const ok = (data) => ({ success: true, data })
  let data = []
  if (p === '/api/users/me/') data = ok(profile)
  else if (p === '/api/users/me/progression/') data = ok(progression())
  else if (p === '/api/users/me/overview/') data = ok(overview)
  else if (p === '/api/users/me/parent-invitations/') data = ok({ invitations: [] })
  else if (p === '/api/users/me/devoirs/') data = ok([])
  else if (p === '/api/users/me/daily-login/') data = ok({ login_streak: 4 })
  else if (p === '/api/users/me/quiz-resultats/' && req.method() === 'POST') {
    const envoi = req.postDataJSON()
    const note = Math.round((20 * envoi.bonnes / envoi.total) * 10) / 10
    const c = chapters.find((x) => x.id === Number(envoi.notion))
    const notes = { ...(quizNotes[envoi.notion] || {}), [envoi.quiz]: [note, note, 0] }
    quizNotes[envoi.notion] = notes
    if (c) c.quiz = bilanQuiz(c.id, notes)
    const gagnes = 2 * envoi.bonnes + (envoi.bonnes === envoi.total ? 5 : 0)
    const avant = xpJour
    xpJour += gagnes
    const bonus = avant < 20 && xpJour >= 20 ? 5 : 0
    xpJour += bonus
    const niv = assiduite(xpJour).niveau
    data = ok({ id: 1, quiz: envoi.quiz, note, quand: new Date().toISOString(), premier: true, progres: false, xp_gagnes: gagnes, bonus_objectif: bonus, objectif_atteint: bonus > 0, xp: niv.xp, level: 6, niveau_nom: 'Confirmé', xp_to_next: niv.xp_restants, badge: null })
  }
  else if (p === '/api/cours/cours/') data = [{ id: item.meta.cours[0].id, titre: item.meta.titre, contenu: item.course, images: images(item.meta.cours[0].images) }]
  else if (p === '/api/sheets/') data = [{ id: item.meta.fiches[0].id, summary: item.sheet, images: [] }]
  else if (/^\/api\/sheets\/\d+\/$/.test(p)) {
    const chap = [maths, physics].find((x) => p === `/api/sheets/${x.meta.fiches[0].id}/`) || maths
    data = { id: chap.meta.fiches[0].id, summary: chap.sheet, images: images(chap.meta.fiches[0].images) }
  }
  else if (p === '/api/exercices/') data = item.exercises
  else if (p === '/api/suivis/status/') data = STATUTS
  else if (p.includes('subscription') || p.includes('billing')) data = { has_access: true, has_manual_access: true, has_manual_access_global: true }
  else if (!['/api/quiz/quiz/', '/api/users/notifications/', '/api/users/preferences/', '/api/matieres/user_matieres/', '/api/subscriptions/plans/'].includes(p)) inconnues.add(`${req.method()} ${p}`)
  await route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(data) })
})

const page = await context.newPage()
page.on('pageerror', (e) => console.log('PAGE ERROR', e.message))
const videoStart = Date.now()
const base = 'http://127.0.0.1:4178'

// Préchargement hors champ (coupé au montage) : les deux chapitres et leurs onglets,
// pour que le film n'affiche jamais d'écran vide ni de formule en cours de rendu.
for (const chap of [physics, maths]) {
  await page.goto(`${base}/chapitre/${chap.meta.notion}`, { waitUntil: 'domcontentloaded' })
  await page.getByRole('heading', { name: chap.meta.titre }).first().waitFor({ timeout: 30000 })
  await page.waitForTimeout(1800)
  for (const onglet of ['Fiche', /Exercices/, 'Quiz', 'Cours']) {
    await page.getByRole('tab', { name: onglet }).click()
    await page.waitForTimeout(1300)
  }
}
await page.goto(`${base}/dashboard`, { waitUntil: 'domcontentloaded' })
await page.locator('.ae-hero__title').waitFor({ timeout: 30000 })
await page.waitForTimeout(2500)
await page.evaluate(() => window.scrollTo(0, 0))

// Curseur et repère tactile : uniquement visuels, les clics passent par les vrais boutons.
await page.addStyleTag({ content: `
  html { scroll-behavior: auto !important; }
  #demo-pointer {position:fixed; left:0; top:0; z-index:2147483646; pointer-events:none; width:24px; height:30px; filter:drop-shadow(0 2px 2px #0005);}
  .demo-pulse {position:fixed; z-index:2147483645; width:36px; height:36px; margin:-18px 0 0 -18px; border:2px solid #2859c9; border-radius:50%; background:#4b78dc33; pointer-events:none; animation:demo-pulse .55s ease-out forwards}
  @keyframes demo-pulse {from{transform:scale(.35);opacity:1}to{transform:scale(1.5);opacity:0}}
` })
const installerCurseur = () => page.evaluate((pos) => {
  if (document.querySelector('#demo-pointer')) return
  const pointer = document.createElement('div')
  pointer.id = 'demo-pointer'
  pointer.innerHTML = '<svg width="24" height="30" viewBox="0 0 24 30"><path d="M3 2v22l5-5 4 9 3-1.5-4-8h8z" fill="#112344" stroke="white" stroke-width="1.5" stroke-linejoin="round"/></svg>'
  pointer.style.transform = `translate(${pos.x}px, ${pos.y}px)`
  document.body.append(pointer)
}, cursor)
let cursor = { x: 1110, y: 520 }
if (!mobile) await installerCurseur()

const pause = (ms) => page.waitForTimeout(ms)
const temps = []
const screenshot = async (name) => {
  temps.push(`${name} ${((Date.now() - videoStart) / 1000 - start).toFixed(1)} s`)
  await page.screenshot({ path: path.join(work, `${name}.png`) })
}
async function moveTo(locator, { clic = true, duree = 560 } = {}) {
  await locator.waitFor({ state: 'visible', timeout: 15000 })
  const box = await locator.boundingBox()
  if (!box) throw Error('Bouton introuvable')
  const to = { x: box.x + box.width / 2, y: box.y + box.height / 2 }
  if (!mobile) {
    await page.evaluate(({ from, to, duree }) => new Promise((resolve) => {
      const start = performance.now()
      const el = document.querySelector('#demo-pointer')
      const step = (now) => {
        const p = Math.min(1, (now - start) / duree)
        const e = p * p * (3 - 2 * p)
        el.style.transform = `translate(${from.x + (to.x - from.x) * e}px,${from.y + (to.y - from.y) * e}px)`
        if (p < 1) requestAnimationFrame(step); else resolve()
      }
      requestAnimationFrame(step)
    }), { from: cursor, to, duree })
    cursor = to
  }
  if (!clic) return
  await page.evaluate(({ x, y }) => {
    const p = document.createElement('div')
    p.className = 'demo-pulse'
    p.style.left = x + 'px'
    p.style.top = y + 'px'
    document.body.append(p)
    setTimeout(() => p.remove(), 650)
  }, to)
  await pause(120)
  await locator.click({ force: true })
}
async function smoothScroll(distance, duration = 1600) {
  if (Math.abs(distance) < 2) return
  await page.evaluate(({ distance, duration }) => new Promise((resolve) => {
    const start = performance.now()
    const from = window.scrollY
    const step = (now) => {
      const p = Math.min(1, (now - start) / duration)
      const e = p * p * (3 - 2 * p)
      window.scrollTo(0, from + distance * e)
      if (p < 1) requestAnimationFrame(step); else resolve()
    }
    requestAnimationFrame(step)
  }), { distance, duration })
}
// Amène un élément à `margin` pixels du haut de l'écran ; une image doit être chargée.
async function showElement(locator, margin = 180, duration = 2000) {
  await locator.waitFor({ state: 'attached', timeout: 15000 })
  await locator.evaluate(async (el) => {
    if (el.tagName !== 'IMG') return
    el.loading = 'eager'
    if (!el.complete) await new Promise((resolve, reject) => { el.addEventListener('load', resolve, { once: true }); el.addEventListener('error', reject, { once: true }); setTimeout(reject, 10000) })
    if (!el.naturalWidth) throw Error('Schéma indisponible')
  })
  const { desired, max } = await locator.evaluate((el, margin) => ({
    desired: el.getBoundingClientRect().top + window.scrollY - margin,
    max: document.documentElement.scrollHeight - window.innerHeight
  }), margin)
  const current = await page.evaluate(() => window.scrollY)
  await smoothScroll(Math.max(0, Math.min(desired, max)) - current, duration)
}
// Fait défiler juste ce qu'il faut pour que tout l'élément soit visible (bas compris).
const BARRE_BAS = mobile ? 64 : 0 // barre d'onglets du téléphone
async function revealBottom(locator, marge = 24, duration = 1000) {
  const bas = await locator.evaluate((el) => el.getBoundingClientRect().bottom)
  const hauteur = await page.evaluate(() => window.innerHeight)
  const depasse = bas + marge + BARRE_BAS - hauteur
  if (depasse > 0) await smoothScroll(depasse, duration)
}

const start = (Date.now() - videoStart) / 1000

// 1. Tableau de bord : reprendre, objectif du jour, programme, notes de quiz
await pause(2300)
await screenshot('01-accueil')
if (mobile) {
  await showElement(page.locator('.ae-week').first(), 70, 1500)
  await pause(1400)
  await screenshot('02-objectif')
  await showElement(page.locator('.ae-hero').first(), 70, 1100)
  await pause(200)
} else {
  await moveTo(page.locator('.ae-week .es-h2, .ae-week h2').first(), { clic: false, duree: 700 })
  await pause(500)
  await showElement(page.locator('.ae-prog').first(), 90, 1600)
  await pause(1500)
  await screenshot('02-programme')
  await smoothScroll(-(await page.evaluate(() => window.scrollY)), 1100)
  await pause(150)
}
await moveTo(page.locator('.ae-hero__actions a').filter({ hasText: 'Revoir le cours' }).first())
await page.getByRole('heading', { name: maths.meta.titre }).first().waitFor({ timeout: 15000 })
await pause(800)

// 2. Calcul intégral : un schéma du cours, puis un exercice et sa correction illustrée
await showElement(page.locator('.cc-article img').first(), mobile ? 200 : 170, 2000)
await pause(1300)
await screenshot('03-maths-cours')
await moveTo(page.getByRole('tab', { name: /Exercices/ }))
await page.locator('.cx-dot').first().waitFor({ timeout: 15000 })
await pause(350)
await moveTo(page.locator('.cx-dot').nth(MATHS_EXERCICE), { duree: 450 })
await page.locator('.exercice-card').filter({ hasText: 'Aire entre deux courbes' }).first().waitFor({ timeout: 10000 })
await pause(1100)
await screenshot('04-maths-enonce')
const steps = page.locator('.exercice-card button').filter({ hasText: 'Étapes' }).first()
await moveTo(steps)
await pause(400)
await showElement(page.locator('.steps-content img').first(), mobile ? 250 : 220, 2300)
await pause(1500)
await screenshot('05-maths-correction')

// 3. Changement de matière depuis la liste des chapitres
const nav = mobile ? page.locator('.es-tabbar a[href="/chapitres"]') : page.locator('.es-side__nav a[href="/chapitres"]')
await moveTo(nav.first())
await page.getByRole('tab', { name: 'Physique-chimie' }).waitFor({ timeout: 15000 })
await pause(450)
await moveTo(page.getByRole('tab', { name: 'Physique-chimie' }))
await pause(550)
await screenshot('06-physique-liste')
const physicsLink = page.locator('.ec-row__main').filter({ hasText: physics.meta.titre }).first()
await showElement(physicsLink, mobile ? 330 : 300, 1800)
await pause(250)
await moveTo(physicsLink)
await page.getByRole('heading', { name: physics.meta.titre }).first().waitFor({ timeout: 15000 })
await pause(700)

// 4. Physique : le quiz 1 en entier (un schéma dans chaque question, correction illustrée)
await moveTo(page.getByRole('tab', { name: 'Quiz' }))
await page.locator('.cq-quiz__go').first().waitFor({ timeout: 15000 })
await pause(300)
await showElement(page.locator('.cq-intro').first(), mobile ? 120 : 140, 700)
await pause(1500)
await screenshot('07-quiz-liste')
const commencer = page.locator('.cq-quiz__go').first()
await revealBottom(commencer, 40, 600)
await moveTo(commencer)
const question = () => page.locator('.qq').last()
async function repondre(numero) {
  const q = PHYSIQUE_QUIZ.questions[numero - 1]
  const detaillee = numero <= 2 // les deux premières : correction lue jusqu'au schéma
  const carte = question()
  await carte.locator('.qq-num').filter({ hasText: `Question ${numero}` }).waitFor({ timeout: 15000 })
  await pause(200)
  if (q.figure) await showElement(carte.locator('.qq-fig img').first(), mobile ? 170 : 150, 800)
  else await showElement(carte, mobile ? 70 : 90, 700)
  await pause(detaillee ? 1300 : 800)
  if (q.type === 'vf') {
    const choix = carte.locator('.qq-option--vf').filter({ hasText: q.reponse ? 'Vrai' : 'Faux' })
    await revealBottom(choix, 30, 500)
    await moveTo(choix)
  } else if (q.type === 'qcm') {
    const choix = carte.locator(`.qq-option[data-k="${q.bonne}"]`)
    await revealBottom(choix, 30, 600)
    await moveTo(choix)
  } else if (q.type === 'saisie') {
    const champ = carte.locator('.qq-champ input')
    await revealBottom(carte.locator('.qq-saisie'), 30, 600)
    await moveTo(champ)
    await champ.pressSequentially(String(q.reponses[0]).replace('.', ','), { delay: 150 })
    await pause(450)
  } else if (q.type === 'associer') {
    await revealBottom(carte.locator('.qq-assoc'), 20, 800)
    for (let i = 0; i < q.gauche.length; i += 1) {
      await moveTo(carte.locator('.qq-ligne').nth(i).locator(`.qq-lettre-btn[data-k="${i}"]`), { duree: 330 })
      await pause(120)
    }
  }
  await pause(300)
  const valider = carte.locator('.qq-actions button').filter({ hasText: 'Valider' })
  await revealBottom(valider, 20, 500)
  await moveTo(valider, { duree: 450 })
  await carte.locator('.qq-correction').waitFor({ timeout: 10000 })
  await pause(350)
  // Le verdict, puis (questions 1 et 2) l'explication jusqu'au schéma corrigé
  await showElement(carte.locator('.qq-verdict'), mobile ? 150 : 170, 800)
  await pause(detaillee ? 600 : 900)
  if (detaillee && q.figure_corrige) {
    await revealBottom(carte.locator('.qq-correction .qq-fig'), 20, 1500)
    await pause(1500)
  }
  await screenshot(`1${numero}-quiz-q${numero}`)
  // Après la question 3, le montage passe directement au résultat (questions 4 et 5
  // coupées) : le fondu enchaîné se fait sur la correction encore immobile, AVANT le clic
  // sur « Question suivante » (sinon la question 4 apparaît en transparence).
  if (numero === 3) {
    coupe.debut = (Date.now() - videoStart) / 1000
    await pause(1000)
  }
  const suivant = carte.locator('.qq-actions button').last()
  await revealBottom(suivant, 20, detaillee ? 600 : 900)
  await moveTo(suivant, { duree: 450 })
}
const coupe = { debut: null, fin: null }
for (let n = 1; n <= 5; n += 1) await repondre(n)

// 5. Résultat : note sur 20, XP gagnés, objectif du jour atteint, bilan par partie
await page.locator('.cq-fin__badges').waitFor({ timeout: 15000 })
await showElement(page.locator('.cq-fin').first(), mobile ? 70 : 90, 700)
await pause(300)
coupe.fin = (Date.now() - videoStart) / 1000
if (!mobile) await moveTo(page.locator('.cq-fin__titre'), { clic: false, duree: 700 })
await pause(2800)
await screenshot('16-quiz-resultat')

const duration = (Date.now() - videoStart) / 1000 - start
const video = page.video()
await context.close()
const result = { source: await video.path(), start, duration, coupes: [coupe] }
fs.writeFileSync(path.join(work, 'timing.json'), JSON.stringify(result, null, 2))
if (inconnues.size) console.log('API non simulées :', [...inconnues].join(', '))
console.log(temps.join(String.fromCharCode(10)))
console.log('VIDEO', JSON.stringify(result))
// Le navigateur se ferme avec le programme (browser.close() reste parfois bloqué ici)
process.exit(0)
