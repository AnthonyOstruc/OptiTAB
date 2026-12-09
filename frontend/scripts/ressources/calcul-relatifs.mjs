// Calcul pas à pas avec des nombres relatifs (page exercices-corriges/nombres-relatifs-4e).
//
// Le calcul et le rendu du résultat sont écrits UNE fois, dans
// outils/calcul-relatifs.js. On exécute ce fichier ici, sans document, pour
// écrire dans la page le résultat du premier exemple : la page est complète
// sans JavaScript (robots, IA) et identique à ce qu'affiche l'outil.
import fs from 'node:fs'
import path from 'node:path'
import vm from 'node:vm'
import { fileURLToPath } from 'node:url'

const ICI = path.dirname(fileURLToPath(import.meta.url))
const e = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;')

function calcul() {
  const bac = { window: {} }
  vm.createContext(bac)
  vm.runInContext(fs.readFileSync(path.join(ICI, 'outils', 'calcul-relatifs.js'), 'utf8'), bac)
  return bac.window.OTRelatifs
}

// Touches pour le téléphone, dont le clavier n'a ni ×, ni ÷, ni vrai signe moins.
const TOUCHES = [['−', 'moins'], ['×', 'fois'], ['÷', 'divisé par'], ['(', 'parenthèse ouvrante'], [')', 'parenthèse fermante'],
  ['[', 'crochet ouvrant'], [']', 'crochet fermant'], ['²', 'au carré'], ['³', 'au cube']]

export function calculRelatifsHtml() {
  const R = calcul()
  const [, calc] = R.EXEMPLES[0]
  const r = R.construire(calc)
  if (r.erreur) throw new Error(`outil calcul relatifs : premier exemple invalide (${r.erreur})`)
  return `<section class="otc sr cr" data-outil="calcul-relatifs" aria-labelledby="otc-calcul-relatifs-titre">
  <div class="otc__tete">
    <p class="otc__kicker">Outil gratuit</p>
    <p class="otc__titre" id="otc-calcul-relatifs-titre">Calcul pas à pas avec des nombres relatifs</p>
    <p class="otc__intro">Tapez un calcul avec des nombres positifs et négatifs : l’outil l’effectue étape par étape, dans l’ordre des priorités, et explique chaque opération (règle des signes, somme de deux relatifs, soustraction, puissance). Les résultats sont exacts : un quotient qui ne tombe pas juste reste une fraction.</p>
  </div>
  <div class="sr__exemples-bloc"><span class="sr__petit">Exemples</span><div class="sr__exemples">${R.EXEMPLES.map(([lib], i) => `<button type="button" class="sr__exemple" data-cr-exemple="${i}" aria-pressed="${i === 0}">${e(lib)}</button>`).join('')}</div></div>
  <label class="cr__champ"><span class="sr__lib">Votre calcul</span><input class="sr__saisie cr__saisie" type="text" inputmode="text" autocomplete="off" autocapitalize="off" spellcheck="false" data-cr-champ value="${e(calc)}"></label>
  <div class="cr__touches" role="group" aria-label="Signes à insérer dans le calcul">${TOUCHES.map(([t, nom]) => `<button type="button" class="cr__touche" data-cr-touche="${e(t)}" aria-label="Insérer ${e(nom)}">${e(t)}</button>`).join('')}<button type="button" class="cr__touche cr__touche--effacer" data-cr-touche="effacer">Effacer</button></div>
  <p class="sr__aide">Au clavier : - pour moins, * ou x pour ×, / ou : pour ÷, ^ pour une puissance (^2 ou ²). Virgule ou point pour les décimaux (2,5). Parenthèses et crochets acceptés.</p>
  <div class="sr__resultat">
    <p class="otc__res-lib">Résultat</p>
    <div data-cr-resultat>${R.resultatHtml(r)}</div>
    <p class="sr__annonce" data-cr-annonce aria-live="polite"></p>
  </div>
</section>`
}
