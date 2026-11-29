// Captures téléphone (390 px) des énoncés des 10 exercices, en complément de controle_apercu.mjs
// (qui ne capture que les deux premiers énoncés). Sortie : captures_refonte/mobile-exNN-enonce.png
import fs from 'node:fs'
import path from 'node:path'
import { createRequire } from 'node:module'
import { fileURLToPath } from 'node:url'
const here = path.dirname(fileURLToPath(import.meta.url))
const require = createRequire(path.resolve(here, '../../../../../package.json'))
const { chromium } = require('playwright-core')
const browser = await chromium.launch({ channel: 'chrome', headless: true })
try {
  const page = await browser.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1 })
  await page.goto('file:///' + path.join(here, 'apercu.html').replaceAll('\\', '/'))
  await page.waitForFunction('window.__ready !== undefined')
  await page.evaluate('window.__ready')
  await page.click('.ap-tab[data-tab="exercices"]')
  await page.addStyleTag({ content: '.ap-top{position:static!important}' })
  const dossier = path.join(here, 'captures_refonte')
  fs.mkdirSync(dossier, { recursive: true })
  const n = await page.$$eval('.ex-card', (c) => c.length)
  for (let k = 0; k < n; k += 1) {
    await page.evaluate((k) => document.querySelectorAll('.ex-card')[k].querySelectorAll('.ex-tab')[0].click(), k)
    await page.waitForFunction((k) => document.querySelectorAll('.ex-card')[k].querySelectorAll('.ex-panel')[0].dataset.typeset === '1', k)
    await page.waitForTimeout(200)
    await page.locator('.ex-card').nth(k).screenshot({ path: path.join(dossier, `mobile-ex${String(k + 1).padStart(2, '0')}-enonce.png`) })
  }
  console.log(`${n} énoncés capturés`)
} catch (error) { console.error(error); process.exitCode = 1 }
finally { await Promise.race([browser.close(), new Promise((resolve) => setTimeout(resolve, 2000))]) }
process.exit(process.exitCode || 0)
