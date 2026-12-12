// Contrôle : aucune formule rétrécie sur téléphone.
//
//   node scripts/ressources/controle-formules-telephone.mjs <adresse de la page>
//   (site local lancé : npx vite --port 5199, pages générées dans .ressources-local)
//
// Ouvre la page à 390 px de large, toutes les corrections dépliées, et signale
// chaque formule que la mise en page a dû rétrécir pour la faire tenir (texte
// alors trop petit pour être lu). Remède : écrire le calcul sur plusieurs
// lignes alignées (\begin{aligned} … \end{aligned}) au lieu d'une longue
// chaîne d'égalités sur une seule ligne. Contrôle aussi, à 390 et à 360 px,
// qu'aucun tableau de signes ou de variations ne dépasse de son cadre (remède :
// le sortir de l'encadré d'étape, nom court en tête de ligne), et qu'aucune
// ponctuation ne se retrouve seule en début de ligne après une formule (la
// formule et son unité remplissaient la ligne ; remède : formule plus courte,
// ou calcul centré sur sa propre ligne), ni aucune formule du texte, avec ce
// qui lui est collé (unité, ponctuation), ne déborde de plus de 4 px sur la
// marge intérieure de son bloc (remède : calcul plus court, ou centré). Code
// de sortie 1 s'il en reste.
import { createRequire } from 'node:module'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const FRONT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..')
const require = createRequire(path.join(FRONT, 'package.json'))
const { chromium } = require('playwright')

const URL = process.argv[2]
if (!URL) {
  console.error('Usage : node scripts/ressources/controle-formules-telephone.mjs <adresse de la page>')
  process.exit(2)
}
const navigateur = await chromium.launch()
const page = await navigateur.newPage({ viewport: { width: 390, height: 900 } })
const reponse = await page.goto(URL, { waitUntil: 'networkidle' })
if (!reponse || reponse.status() !== 200) {
  console.error(`Page introuvable (${reponse ? reponse.status() : 'aucune réponse'}) : ${URL}`)
  await navigateur.close()
  process.exit(2)
}
await page.waitForTimeout(1200)
await page.evaluate(() => document.querySelectorAll('details').forEach((d) => { d.open = true }))
await page.waitForTimeout(2500)
const res = await page.evaluate(() => {
  const out = []
  for (const m of document.querySelectorAll('mjx-container')) {
    const svg = m.querySelector('svg')
    if (!svg || !m.getClientRects().length) continue
    const sonde = document.createElement('span')
    sonde.style.cssText = 'display:inline-block;height:10ex;width:0'
    m.parentElement.appendChild(sonde)
    const ex = sonde.getBoundingClientRect().height / 10
    sonde.remove()
    const attendu = parseFloat(svg.getAttribute('height')) * ex
    const vrai = svg.getBoundingClientRect().height
    const texte = (m.querySelector('mjx-assistive-mml') || m).textContent.replace(/\s+/g, ' ').slice(0, 80)
    if (attendu && vrai < attendu * 0.9) out.push({ taille: Math.round((100 * vrai) / attendu) + ' %', bloc: m.getAttribute('display') === 'true', texte })
  }
  return out
})
// Tableaux de signes et de variations : le bord droit de chacun reste dans son cadre.
// Ponctuation : jamais « , . ; : ! ? ) » seule en début de ligne, rejetée après une formule.
const tableaux = []
const ponctuations = []
const debords = []
for (const largeur of [390, 360]) {
  await page.setViewportSize({ width: largeur, height: 900 })
  await page.waitForTimeout(600)
  const t = await page.evaluate(() => [...document.querySelectorAll('.otm-tv')].filter((x) => x.getClientRects().length).map((x) => {
    let cadre = x.parentElement
    while (cadre && cadre !== document.body && getComputedStyle(cadre).overflowX === 'visible') cadre = cadre.parentElement
    const droite = Math.min((cadre || document.body).getBoundingClientRect().right, window.innerWidth)
    return { depasse: Math.round(x.getBoundingClientRect().right - droite), texte: x.innerText.replace(/\s+/g, ' ').slice(0, 60) }
  }))
  for (const x of t) if (x.depasse > 0) tableaux.push({ ...x, largeur })
  const p = await page.evaluate(() => {
    const out = []
    const marche = document.createTreeWalker(document.querySelector('main') || document.body, NodeFilter.SHOW_TEXT)
    let n
    while ((n = marche.nextNode())) {
      if (n.parentElement.closest('mjx-container, script, style') || !n.parentElement.getClientRects().length) continue
      const t = n.textContent
      for (let i = 0; i < t.length; i++) {
        if (!/[,.;:!?)]/.test(t[i])) continue
        const r = document.createRange()
        r.setStart(n, i)
        r.setEnd(n, i + 1)
        const rc = r.getClientRects()[0]
        if (!rc || rc.width === 0) continue
        let prec = null
        if (i > 0 && !/\s/.test(t[i - 1])) {
          const r2 = document.createRange()
          r2.setStart(n, i - 1)
          r2.setEnd(n, i)
          prec = r2.getClientRects()[0]
        } else if (i === 0) {
          const avant = n.previousSibling
          if (avant && avant.nodeType === 1) { const rs = avant.getClientRects(); prec = rs[rs.length - 1] }
        }
        if (prec && rc.top > prec.bottom - 2) out.push(`…${(n.previousSibling?.textContent || t.slice(Math.max(0, i - 25), i)).slice(-25)}⟦${t.slice(i, i + 25)}⟧`)
      }
    }
    return out
  })
  for (const texte of p) ponctuations.push({ largeur, texte })
  // Formule du texte (et unité ou ponctuation collée par une espace insécable) qui sort du bloc.
  const d = await page.evaluate(() => {
    const out = []
    const bloc = (el) => { let b = el.parentElement; while (b && getComputedStyle(b).display.startsWith('inline')) b = b.parentElement; return b }
    for (const m of document.querySelectorAll('mjx-container:not([display="true"])')) {
      const b = bloc(m)
      if (!b || !m.getClientRects().length || b.closest('.otm-scroll, table')) continue
      const droite = b.getBoundingClientRect().right - parseFloat(getComputedStyle(b).paddingRight)
      let fin = m.getBoundingClientRect().right
      const suite = m.nextSibling
      if (suite && suite.nodeType === 3) {
        const colle = suite.textContent.match(/^[\u00a0\u202f]*[^\s\u00a0\u202f]*/)[0]
        if (colle.length) {
          const r = document.createRange()
          r.setStart(suite, 0)
          r.setEnd(suite, colle.length)
          const rs = r.getClientRects()
          if (rs.length) fin = Math.max(fin, rs[rs.length - 1].right)
        }
      }
      const parent = m.parentElement
      if (getComputedStyle(parent).whiteSpace === 'nowrap') fin = Math.max(fin, parent.getBoundingClientRect().right)
      if (fin - droite > 4) out.push({ depasse: Math.round(fin - droite), texte: (getComputedStyle(parent).whiteSpace === 'nowrap' ? parent : m).textContent.replace(/\s+/g, ' ').slice(0, 70) })
    }
    return out
  })
  for (const x of d) debords.push({ ...x, largeur })
}
await navigateur.close()
console.log(res.length ? `${res.length} formule(s) rétrécie(s) sur téléphone :` : 'Aucune formule rétrécie sur téléphone.')
for (const x of res) console.log(` ✗ ${x.taille} ${x.bloc ? '(bloc)' : '(dans le texte)'} ${x.texte}`)
console.log(tableaux.length ? `${tableaux.length} tableau(x) qui dépasse(nt) :` : 'Aucun tableau de signes ou de variations ne dépasse.')
for (const x of tableaux) console.log(` ✗ ${x.depasse} px de trop à ${x.largeur} px : ${x.texte}`)
console.log(ponctuations.length ? `${ponctuations.length} ponctuation(s) seule(s) en début de ligne :` : 'Aucune ponctuation seule en début de ligne.')
for (const x of ponctuations) console.log(` ✗ à ${x.largeur} px : ${x.texte}`)
console.log(debords.length ? `${debords.length} formule(s) qui débordent de leur bloc :` : 'Aucune formule ne déborde de son bloc.')
for (const x of debords) console.log(` ✗ ${x.depasse} px de trop à ${x.largeur} px : ${x.texte}`)
process.exit(res.length || tableaux.length || ponctuations.length || debords.length ? 1 : 0)
