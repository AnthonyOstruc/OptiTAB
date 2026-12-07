// Calculateur de division euclidienne de polynômes (page
// formulaires/division-euclidienne-polynomes).
//
// Le calcul et le rendu du résultat sont écrits UNE fois, dans
// outils/division-polynomes.js. On exécute ce fichier ici, sans document, pour
// écrire dans la page le résultat du premier exemple : la page est complète
// sans JavaScript (robots, IA) et identique à ce qu'affiche le calculateur.
import fs from 'node:fs'
import path from 'node:path'
import vm from 'node:vm'
import { fileURLToPath } from 'node:url'

const ICI = path.dirname(fileURLToPath(import.meta.url))
const e = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;')

function calcul() {
  const bac = { window: {} }
  vm.createContext(bac)
  vm.runInContext(fs.readFileSync(path.join(ICI, 'outils', 'division-polynomes.js'), 'utf8'), bac)
  return bac.window.OTDivPoly
}

// Touches d'aide à la saisie (surtout pour le téléphone). La touche i n'est
// visible qu'en mode complexe (CSS : [data-mode="reel"] .dp__touche--i).
const TOUCHES = [['X', 'X'], ['X²', 'X^2'], ['X³', 'X^3'], ['^', '^'], ['+', ' + '], ['−', ' - '], ['i', 'i'], ['(', '('], [')', ')'], ['/', '/']]

export function divisionPolynomesHtml() {
  const D = calcul()
  const [, a, b] = D.EXEMPLES.reel[0]
  const r = D.construire(a, b, 'reel')
  const champ = (k, lib, sous, val, ap) => `<div class="dp__champ">
      <label for="dp-${k}"><span class="dp__lettre">${k.toUpperCase()}</span> ${e(lib)} <span class="dp__sous">${e(sous)}</span></label>
      <input id="dp-${k}" class="dp__saisie" type="text" inputmode="text" autocomplete="off" autocapitalize="off" spellcheck="false" data-dp-champ="${k}" value="${e(val)}" aria-describedby="dp-apercu-${k}">
      <p class="dp__apercu" id="dp-apercu-${k}" data-dp-apercu="${k}" aria-live="off"><span class="dp__apercu-lib">Compris :</span> ${ap.html}</p>
    </div>`
  return `<section class="otc dp" data-outil="division-polynomes" data-mode="reel" aria-labelledby="otc-division-polynomes-titre">
  <div class="otc__tete">
    <p class="otc__kicker">Outil gratuit</p>
    <p class="otc__titre" id="otc-division-polynomes-titre">Calculateur de division euclidienne de polynômes</p>
    <p class="otc__intro">Choisissez le type de coefficients, tapez A et B : le quotient, le reste et la division posée s’affichent aussitôt, en valeurs exactes.</p>
  </div>
  <div class="dp__modes" role="radiogroup" aria-label="Type de coefficients" data-dp-modes>
    <button type="button" role="radio" class="dp__mode" data-dp-mode-choix="reel" aria-checked="true" tabindex="0"><strong>Coefficients réels</strong><span>dans <span class="dp__ens">ℝ</span>[X] : 3 ; −0,5 ; 1/2</span></button>
    <button type="button" role="radio" class="dp__mode" data-dp-mode-choix="complexe" aria-checked="false" tabindex="-1"><strong>Coefficients complexes</strong><span>dans <span class="dp__ens">ℂ</span>[X] : i ; 2i ; (1 − i)</span></button>
  </div>
  <div class="dp__exemples-bloc"><span class="dp__petit">Exemples</span><div class="dp__exemples" data-dp-exemples>${D.EXEMPLES.reel.map(([lib], i) => `<button type="button" class="dp__exemple" data-dp-exemple="${i}">${e(lib)}</button>`).join('')}</div></div>
  <div class="dp__champs">
    ${champ('a', 'dividende', 'le polynôme à diviser', a, r.apercuA)}
    ${champ('b', 'diviseur', 'non nul', b, r.apercuB)}
  </div>
  <div class="dp__touches" role="group" aria-label="Touches pour écrire un polynôme">${TOUCHES.map(([lib, val]) => `<button type="button" class="dp__touche${val === 'i' ? ' dp__touche--i' : ''}" data-dp-touche="${e(val)}" aria-label="Insérer ${e(lib === '−' ? 'moins' : lib)}">${e(lib)}</button>`).join('')}<button type="button" class="dp__touche dp__touche--effacer" data-dp-effacer aria-label="Effacer le champ">Effacer</button></div>
  <p class="dp__aide">Écrivez les puissances avec ^ (X^3) ou ³, les fractions avec / (1/2X), la virgule ou le point pour les décimaux. Les parenthèses sont développées : (X − 1)(X + 2) est accepté.</p>
  <div class="dp__resultat">
    <p class="otc__res-lib">Résultat</p>
    <div data-dp-resultat>${D.resultatHtml(r)}</div>
    <p class="dp__annonce" data-dp-annonce aria-live="polite">${e(D.resultatTxt(r))}</p>
  </div>
</section>`
}
