// Contrôle : aucune formule rétrécie sur téléphone.
//
//   node scripts/ressources/controle-formules-telephone.mjs <adresse de la page>
//   (site local lancé : npx vite --port 5199, pages générées dans .ressources-local)
//
// Ouvre la page à 390 px de large, toutes les corrections dépliées, et signale
// chaque formule que la mise en page a dû rétrécir pour la faire tenir (texte
// alors trop petit pour être lu). Remède : écrire le calcul sur plusieurs
// lignes alignées (\begin{aligned} … \end{aligned}) au lieu d'une longue
// chaîne d'égalités sur une seule ligne. Code de sortie 1 s'il en reste.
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
await navigateur.close()
console.log(res.length ? `${res.length} formule(s) rétrécie(s) sur téléphone :` : 'Aucune formule rétrécie sur téléphone.')
for (const x of res) console.log(` ✗ ${x.taille} ${x.bloc ? '(bloc)' : '(dans le texte)'} ${x.texte}`)
process.exit(res.length ? 1 : 0)
