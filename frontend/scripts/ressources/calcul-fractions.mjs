// Calcul pas à pas avec des fractions (page exercices-corriges/fractions-4e).
//
// Le calcul et le rendu du résultat sont écrits UNE fois, dans
// outils/calcul-fractions.js. On exécute ce fichier ici, sans document, pour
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
  vm.runInContext(fs.readFileSync(path.join(ICI, 'outils', 'calcul-fractions.js'), 'utf8'), bac)
  return bac.window.OTFractions
}

// Touches pour le téléphone, dont le clavier n'a ni ×, ni ÷, ni vrai signe moins.
const TOUCHES = [['/', 'barre de fraction'], ['−', 'moins'], ['×', 'fois'], ['÷', 'divisé par'],
  ['(', 'parenthèse ouvrante'], [')', 'parenthèse fermante'], ['²', 'au carré']]

export function calculFractionsHtml() {
  const R = calcul()
  const [, calc] = R.EXEMPLES[0]
  const r = R.construire(calc)
  if (r.erreur) throw new Error(`outil calcul fractions : premier exemple invalide (${r.erreur})`)
  return `<section class="otc sr cr cf" data-outil="calcul-fractions" aria-labelledby="otc-calcul-fractions-titre">
  <div class="otc__tete">
    <p class="otc__kicker">Outil gratuit</p>
    <p class="otc__titre" id="otc-calcul-fractions-titre">Calcul pas à pas avec des fractions</p>
    <p class="otc__intro">Tapez un calcul avec des fractions : l’outil l’effectue étape par étape, dans l’ordre des priorités, et explique chaque opération (même dénominateur, produit, inverse, simplification). Le résultat est donné en fraction irréductible, puis en écriture décimale.</p>
  </div>
  <div class="sr__exemples-bloc"><span class="sr__petit">Exemples</span><div class="sr__exemples">${R.EXEMPLES.map(([lib], i) => `<button type="button" class="sr__exemple" data-cf-exemple="${i}" aria-pressed="${i === 0}">${e(lib)}</button>`).join('')}</div></div>
  <label class="cr__champ"><span class="sr__lib">Votre calcul</span><input class="sr__saisie cr__saisie" type="text" inputmode="text" autocomplete="off" autocapitalize="off" spellcheck="false" data-cf-champ value="${e(calc)}"></label>
  <div class="cr__touches" role="group" aria-label="Signes à insérer dans le calcul">${TOUCHES.map(([t, nom]) => `<button type="button" class="cr__touche" data-cf-touche="${e(t)}" aria-label="Insérer ${e(nom)}">${e(t)}</button>`).join('')}<button type="button" class="cr__touche cr__touche--effacer" data-cf-touche="effacer">Effacer</button></div>
  <p class="sr__aide">Une fraction s’écrit avec / (3/4) ; pour diviser, on tape ÷ ou : (7/8 ÷ 21/4). Au clavier : - pour moins, * ou x pour ×, ^2 ou ² pour un carré ; parenthèses acceptées. Un nombre décimal s’écrit en fraction (0,5 = 1/2).</p>
  <div class="sr__resultat">
    <p class="otc__res-lib">Résultat</p>
    <div data-cf-resultat>${R.resultatHtml(r)}</div>
    <p class="sr__annonce" data-cf-annonce aria-live="polite"></p>
  </div>
</section>`
}
