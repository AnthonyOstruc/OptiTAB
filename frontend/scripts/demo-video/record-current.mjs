// Captures de la véritable interface Vue avec des données locales de démonstration.
// Aucun appel à l'API de production : toutes les requêtes /api sont interceptées.
import fs from 'node:fs'
import path from 'node:path'
import { chromium } from 'playwright'

const mode = process.argv[2] === 'mobile' ? 'mobile' : 'desktop'
const mobile = mode === 'mobile'
const work = path.resolve('scripts/demo-video/.work/current-' + mode)
fs.mkdirSync(work, { recursive: true })
const images = list => (list || []).map(i => ({ ...i, image: i.url, alt_text: i.alt }))
function loadChapter(folder, theme, matiere, matiereId) {
  const source = path.resolve('cours/format_v1/chantier', folder, 'source_en_ligne')
  const read = name => fs.readFileSync(path.join(source, name), 'utf8')
  const meta = JSON.parse(read('meta.json'))
  const stripTitle = txt => txt.replace(/^Titre:.*?\r?\n\s*/s, '')
  const course = stripTitle(read(`cours_${meta.cours[0].id}.txt`))
  const sheet = stripTitle(read(`fiche_${meta.fiches[0].id}.txt`))
  const rawExercises = read('exercices.txt').split(/(?:^|\r?\n)=== /).filter(Boolean)
  const exercises = meta.exercices.map((ex, i) => {
    const block = rawExercises.find(t => new RegExp(`(?:^|\\n)Id: ${ex.id}(?:\\r?\\n)`).test(t)) || ''
    const parts = block.split(/\r?\n(?:Énoncé|Étapes|Solution):\s*/)
    return { id:ex.id, titre:ex.titre, difficulty:'easy', instruction:parts[1] || '', etapes:parts[2] || '', solution:parts[3] || '', images:images(ex.images) }
  })
  return { meta, course, sheet, exercises, chapter:{ id:meta.notion, titre:meta.titre, theme, theme_id:meta.theme, matiere_id:matiereId, matiere, classe:'Terminale', exercices:exercises.length, acquis:0, a_revoir:0, faits:0 } }
}
const maths = loadChapter('terminale/179_probabilites-conditionnelles-et-independance', 'Probabilités', 'Mathématiques', 1)
const physics = loadChapter('terminale-pc/445_deuxieme-loi-de-newton', 'Mouvement et interactions', 'Physique-chimie', 2)
// Toutes les notices proviennent des instantanés déjà importés ; le compte et
// la progression sont fictifs, mais la liste ne réduit pas le site à deux cours.
function publishedChapters(level, matiere, matiereId, labels) {
  const dir = path.resolve('cours/format_v1/chantier', level)
  return fs.readdirSync(dir, {withFileTypes:true}).filter(e => e.isDirectory()).flatMap(e => {
    const d = path.join(dir, e.name)
    try {
      const state = JSON.parse(fs.readFileSync(path.join(d, 'etat.json'), 'utf8'))
      if (state.statut !== 'importe') return []
      const m = JSON.parse(fs.readFileSync(path.join(d, 'source_en_ligne/meta.json'), 'utf8'))
      return [{id:m.notion, titre:m.titre, theme:labels[m.theme] || matiere, theme_id:m.theme, matiere_id:matiereId, matiere, classe:'Terminale', exercices:(m.exercices || []).length, acquis:0, a_revoir:0, faits:0}]
    } catch { return [] }
  }).sort((a,b) => a.id-b.id)
}
const chapters = [
  ...publishedChapters('terminale', 'Mathématiques', 1, {42:'Géométrie dans l’espace',43:'Analyse',44:'Probabilités',45:'Algorithmique',118:'Sujets type bac',155:'Nombres complexes',156:'Arithmétique',157:'Graphes et matrices'}),
  ...publishedChapters('terminale-pc', 'Physique-chimie', 2, {130:'Constitution et transformations de la matière',131:'Mouvement et interactions',132:'Énergie et transferts',133:'Ondes et signaux',134:'Mesures et incertitudes'})
]
if (!chapters.some(c => c.id === 179) || !chapters.some(c => c.id === 445)) throw Error('Chapitres de démonstration absents')
const profile = { id: 999999, first_name: 'Camille', last_name: 'Martin', email: 'demo@example.invalid', is_active: true, email_verified: true, role: 'student', niveau_pays: { id: 25, nom: 'Terminale' }, pays: { id: 1, nom: 'France' } }
const browser = await chromium.launch({ channel: 'chrome', headless: true })
const context = await browser.newContext({ viewport: mobile ? {width:390,height:844} : {width:1280,height:800}, deviceScaleFactor: 1, isMobile: mobile, hasTouch: mobile, recordVideo: { dir: work, size: mobile ? {width:390,height:844} : {width:1280,height:800} } })
await context.addInitScript(() => {
  const payload = btoa(JSON.stringify({ exp: Math.floor(Date.now()/1000) + 86400 }))
  localStorage.setItem('access_token', 'demo.' + payload + '.signature')
  localStorage.setItem('optitab_cookie_consent_v1', JSON.stringify({ analytics:'denied', marketing:'denied', expiresAt: Date.now()+1e10 }))
})
await context.route('**/api/**', async route => {
  const u = new URL(route.request().url()); const p = u.pathname
  if (!p.startsWith('/api/')) return route.continue()
  let data = []
  if (p === '/api/users/me/') data = { success:true, data:profile }
  else if (p === '/api/users/me/progression/') data = { success:true, data:{ chapitres:chapters } }
  else if (p === '/api/cours/cours/') {
    const item = u.searchParams.get('notion') === String(physics.meta.notion) ? physics : maths
    data = [{ id:item.meta.cours[0].id, titre:item.meta.titre, contenu:item.course, images:images(item.meta.cours[0].images) }]
  }
  else if (p === '/api/sheets/') {
    const item = u.searchParams.get('notion') === String(physics.meta.notion) ? physics : maths
    data = [{ id:item.meta.fiches[0].id, summary:item.sheet, images:[] }]
  }
  else if (p === `/api/sheets/${maths.meta.fiches[0].id}/`) data = { id:maths.meta.fiches[0].id, summary:maths.sheet, images:images(maths.meta.fiches[0].images) }
  else if (p === `/api/sheets/${physics.meta.fiches[0].id}/`) data = { id:physics.meta.fiches[0].id, summary:physics.sheet, images:images(physics.meta.fiches[0].images) }
  else if (p === '/api/exercices/') data = u.searchParams.get('notion') === String(physics.meta.notion) ? physics.exercises : maths.exercises
  else if (p.includes('subscription') || p.includes('billing')) data = { has_access:true, has_manual_access:true, has_manual_access_global:true }
  await route.fulfill({status:200, contentType:'application/json', body:JSON.stringify(data)})
})
const page = await context.newPage()
page.on('pageerror', e => console.log('PAGE ERROR', e.message))
const videoStart = Date.now()
await page.goto('http://127.0.0.1:4178/chapitre/179', {waitUntil:'domcontentloaded'})
try { await page.getByRole('heading', {name:maths.meta.titre}).first().waitFor({timeout:30000}) }
catch (e) { await page.screenshot({path:path.join(work,'erreur.png')}); console.log('PAGE', page.url(), (await page.locator('body').innerText()).slice(0, 1500)); throw e }
// Précharge les véritables onglets pour éviter les écrans vides pendant le film.
await page.waitForTimeout(2200)
await page.getByRole('tab', {name:'Fiche'}).click()
await page.waitForTimeout(1500)
await page.getByRole('tab', {name:/Exercices/}).click()
await page.locator('.cx-dot').nth(6).click()
await page.locator('.exercice-card button').filter({hasText:'Étapes'}).first().waitFor()
await page.locator('.exercice-card button').filter({hasText:'Étapes'}).first().click()
await page.waitForTimeout(1600)
await page.locator('.exercice-card button').filter({hasText:'Énoncé'}).first().click()
await page.getByRole('tab', {name:'Cours'}).click()
await page.waitForTimeout(600)
await page.evaluate(() => window.scrollTo(0, 0))
await page.waitForTimeout(600)

// Curseur et repère tactile sont des éléments visuels ; les clics utilisent les
// vrais boutons de l'application. Les défilements sont calculés à chaque image.
await page.addStyleTag({content:`
  html { scroll-behavior: auto !important; }
  #demo-pointer {position:fixed; left:0; top:0; z-index:2147483646; pointer-events:none;
    width:24px; height:30px; filter:drop-shadow(0 2px 2px #0005);}
  .demo-pulse {position:fixed; z-index:2147483645; width:36px; height:36px;
    margin:-18px 0 0 -18px; border:2px solid #2859c9; border-radius:50%;
    background:#4b78dc33; pointer-events:none; animation:pulse .55s ease-out forwards}
  @keyframes pulse {from{transform:scale(.35);opacity:1}to{transform:scale(1.5);opacity:0}}
`})
if (!mobile) await page.evaluate(() => {
  const pointer = document.createElement('div'); pointer.id = 'demo-pointer'
  pointer.innerHTML = '<svg width="24" height="30" viewBox="0 0 24 30"><path d="M3 2v22l5-5 4 9 3-1.5-4-8h8z" fill="#112344" stroke="white" stroke-width="1.5" stroke-linejoin="round"/></svg>'
  pointer.style.transform = 'translate(1120px, 470px)'; document.body.append(pointer)
})
let cursor = { x:1120, y:470 }
async function moveTo(locator) {
  const box = await locator.boundingBox()
  if (!box) throw Error('Bouton introuvable')
  const to = {x:box.x + box.width/2, y:box.y + box.height/2}
  if (!mobile) {
    await page.evaluate(({from,to}) => new Promise(resolve => {
      const start = performance.now(), el = document.querySelector('#demo-pointer')
      const step = now => { const p=Math.min(1,(now-start)/600), e=p*p*(3-2*p)
        el.style.transform=`translate(${from.x+(to.x-from.x)*e}px,${from.y+(to.y-from.y)*e}px)`
        if(p<1) requestAnimationFrame(step); else resolve() }
      requestAnimationFrame(step)
    }), {from:cursor,to})
    cursor = to
  }
  await page.evaluate(({x,y}) => {
    const p=document.createElement('div'); p.className='demo-pulse'; p.style.left=x+'px'; p.style.top=y+'px'
    document.body.append(p); setTimeout(()=>p.remove(),650)
  }, to)
  await page.waitForTimeout(130)
  await locator.click({force:true})
}
async function smoothScroll(distance, duration=2100) {
  await page.evaluate(({distance,duration}) => new Promise(resolve => {
    const start=performance.now(), from=window.scrollY
    const step=now => { const p=Math.min(1,(now-start)/duration), e=p*p*(3-2*p)
      window.scrollTo(0,from+distance*e)
      if(p<1) requestAnimationFrame(step); else resolve() }
    requestAnimationFrame(step)
  }), {distance,duration})
}
async function showElement(locator, margin=180, duration=2600) {
  await locator.waitFor({state:'attached',timeout:15000})
  const desired = await locator.evaluate((el, margin) => el.getBoundingClientRect().top + window.scrollY - margin, margin)
  const current = await page.evaluate(() => window.scrollY)
  await smoothScroll(desired-current, Math.round(duration * .8))
  await locator.evaluate(async el => {
    if (el.tagName !== 'IMG') return
    if (!el.complete) await new Promise((resolve, reject) => { el.addEventListener('load', resolve, {once:true}); el.addEventListener('error', reject, {once:true}); setTimeout(reject, 8000) })
    if (!el.naturalWidth) throw Error('Schéma indisponible')
  })
}
const pause = ms => page.waitForTimeout(ms)
const screenshot = name => page.screenshot({path:path.join(work, `${name}.png`)})

const start = (Date.now() - videoStart) / 1000
// Mathématiques : cours illustré, fiche, puis énoncé et corrigé d'un exercice.
await pause(850)
await showElement(page.locator('.cc-article img').first(), mobile ? 240 : 210, 3400)
await pause(1000)
await screenshot('01-maths-cours')
await moveTo(page.getByRole('tab', {name:'Fiche'}))
await pause(600)
await showElement(page.locator('.cf-article img').first(), mobile ? 250 : 210, 2400)
await pause(1100)
await screenshot('02-maths-fiche')
await moveTo(page.getByRole('tab', {name:/Exercices/}))
await pause(800)
await showElement(page.locator('.problem-content img').first(), mobile ? 330 : 310, 2200)
await pause(1000)
await screenshot('03-maths-enonce')
const steps = page.locator('.exercice-card button').filter({hasText:'Étapes'}).first()
await showElement(steps, mobile ? 180 : 190, 1400)
await moveTo(steps)
await pause(600)
await showElement(page.locator('.steps-content img').first(), mobile ? 360 : 310, 2400)
await pause(1200)
await screenshot('04-maths-correction')

// Changement réel de matière depuis la liste des chapitres.
const nav = mobile ? page.locator('.es-tabbar a[href="/chapitres"]') : page.locator('.es-side__nav a[href="/chapitres"]')
await moveTo(nav.first())
await page.getByRole('tab', {name:'Physique-chimie'}).waitFor({timeout:15000})
await pause(650)
await moveTo(page.getByRole('tab', {name:'Physique-chimie'}))
await pause(700)
await screenshot('05-changement-matiere')
const physicsLink = page.locator('.ec-row__main').filter({hasText:physics.meta.titre}).first()
await showElement(physicsLink, mobile ? 350 : 300, 3400)
await pause(450)
await moveTo(physicsLink)
await page.getByRole('heading', {name:physics.meta.titre}).first().waitFor({timeout:15000})
await pause(700)

// Physique : schéma du cours, fiche, puis exercice de mécanique illustré.
await showElement(page.locator('.cc-article img').first(), mobile ? 230 : 200, 3400)
await pause(1000)
await screenshot('06-physique-cours')
await moveTo(page.getByRole('tab', {name:'Fiche'}))
await pause(700)
await showElement(page.locator('.cf-article img').first(), mobile ? 290 : 250, 3000)
await pause(1000)
await screenshot('07-physique-fiche')
await moveTo(page.getByRole('tab', {name:/Exercices/}))
await page.locator('.cx-dot').first().waitFor({timeout:15000})
await pause(650)
await moveTo(page.locator('.cx-dot').first())
await pause(700)
await showElement(page.locator('.problem-content img').first(), mobile ? 330 : 300, 2600)
await pause(1000)
await screenshot('08-physique-enonce')
const physicsSteps = page.locator('.exercice-card button').filter({hasText:'Étapes'}).first()
await showElement(physicsSteps, mobile ? 180 : 190, 1400)
await moveTo(physicsSteps)
await pause(700)
await showElement(page.locator('.steps-content img').first(), mobile ? 360 : 300, 2400)
await pause(1400)
await screenshot('09-physique-correction')
const duration = (Date.now() - videoStart) / 1000 - start
const video = page.video()
await context.close()
const result = { source:await video.path(), start, duration }
fs.writeFileSync(path.join(work, 'timing.json'), JSON.stringify(result, null, 2))
console.log('VIDEO', JSON.stringify(result))
await browser.close()
