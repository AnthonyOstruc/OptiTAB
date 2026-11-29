// Captures ciblées de la seule finition textuelle3979, sans réauditer les autres vues.
import path from 'node:path'
import { createRequire } from 'node:module'
const here=path.resolve('frontend/cours/format_v1/outils')
const require=createRequire(path.resolve(here,'../../../package.json'))
const {chromium}=require('playwright-core')
const d=path.resolve('frontend/cours/format_v1/chantier/cm2/297_additionner-soustraire-et-multiplier-des-entiers')
const browser=await chromium.launch({channel:'chrome',headless:true})
for(const [name,viewport] of [['mobile',{width:390,height:844}],['desktop',{width:1280,height:900}]]) {
  const page=await browser.newPage({viewport,deviceScaleFactor:1})
  await page.goto('file:///'+path.join(d,'apercu.html').replace(/\\/g,'/'))
  await page.waitForFunction('window.__ready !== undefined')
  await page.evaluate('window.__ready')
  await page.addStyleTag({content:'.ap-top {position:static!important;}'})
  await page.click('.ap-tab[data-tab="exercices"]')
  for(const i of [1,2]) {
    await page.evaluate(i=>document.querySelector('.ex-card[data-id="3979"]').querySelectorAll('.ex-tab')[i].click(),i)
    await page.waitForFunction(i=>document.querySelector('.ex-card[data-id="3979"]').querySelectorAll('.ex-panel')[i].dataset.typeset==='1',i)
    await page.evaluate('MathJax.startup.promise')
    await page.waitForTimeout(150)
    await page.locator('.ex-card[data-id="3979"]').screenshot({path:path.join(d,'captures_finales',`${name}-ex04-${i===1?'etapes':'solution'}.png`)})
  }
  console.log(`${name} : captures3979 étapes et solution renouvelées.`)
  await page.close()
}
await browser.close()
