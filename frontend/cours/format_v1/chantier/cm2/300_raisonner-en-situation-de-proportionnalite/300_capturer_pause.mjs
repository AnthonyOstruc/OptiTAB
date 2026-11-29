import path from 'node:path'
import {createRequire} from 'node:module'
import fs from 'node:fs'
const here=path.resolve('frontend/cours/format_v1/outils')
const require=createRequire(path.resolve(here,'../../../package.json'))
const {chromium}=require('playwright-core')
const d=path.resolve('frontend/cours/format_v1/chantier/cm2/300_raisonner-en-situation-de-proportionnalite')
let slot
for(let k=0;k<8&&!slot;k++){
  const f=path.join(here,'.verrous',`chrome_${k}.lock`)
  try{fs.closeSync(fs.openSync(f,'wx'));slot=f}catch{}
}
if(!slot)throw Error('Tous les verrous Chrome sont occupés')
try{
  const browser=await chromium.launch({channel:'chrome',headless:true})
  for(const [label,width,height] of [['mobile',390,844],['desktop',1280,900]]){
    const page=await browser.newPage({viewport:{width,height},deviceScaleFactor:1})
    await page.goto('file:///'+path.join(d,'apercu.html').replace(/\\/g,'/'))
    await page.waitForFunction('window.__ready !== undefined');await page.evaluate('window.__ready')
    await page.addStyleTag({content:'.ap-top {position:static !important}'})
    await page.click('.ap-tab[data-tab="exercices"]')
    await page.evaluate(()=>document.querySelectorAll('.ex-card')[8].querySelectorAll('.ex-tab')[1].click())
    await page.waitForFunction(()=>document.querySelectorAll('.ex-card')[8].querySelectorAll('.ex-panel')[1].dataset.typeset==='1')
    await page.evaluate('MathJax.startup.promise');await page.waitForTimeout(300)
    const card=page.locator('.ex-card').nth(8)
    await card.screenshot({path:path.join(d,'captures_finales',`${label}-ex09-etapes.png`)})
    console.log(`${label} : corrigé de la pause actualisé ; reste et volumes verts`)
    await page.close()
  }
  await browser.close()
}finally{fs.unlinkSync(slot)}
