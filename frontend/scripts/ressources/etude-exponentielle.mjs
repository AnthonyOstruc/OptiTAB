// Étude d'une fonction f(x) = (ax + b)e^(cx) + d (page exercices-corriges/exponentielle-terminale).
//
// Le calcul et le rendu du résultat sont écrits UNE fois, dans
// outils/etude-exponentielle.js. On exécute ce fichier ici, sans document, pour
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
  vm.runInContext(fs.readFileSync(path.join(ICI, 'outils', 'etude-exponentielle.js'), 'utf8'), bac)
  return bac.window.OTExpo
}

export function etudeExponentielleHtml() {
  const X = calcul()
  const [, a, b, c, d, x0] = X.EXEMPLES[0]
  const r = X.construire(a, b, c, d, x0)
  if (r.erreur) throw new Error(`outil étude exponentielle : premier exemple invalide (${r.erreur})`)
  const nu = (k, aria, val) => `<input class="sr__saisie ee__saisie" type="text" inputmode="decimal" autocomplete="off" spellcheck="false" data-ee-champ="${k}" value="${e(val)}" aria-label="${e(aria)}">`
  return `<section class="otc sr ee" data-outil="etude-exponentielle" aria-labelledby="otc-etude-exponentielle-titre">
  <div class="otc__tete">
    <p class="otc__kicker">Outil gratuit</p>
    <p class="otc__titre" id="otc-etude-exponentielle-titre">Étude d’une fonction <i>f</i>(<i>x</i>) = (<i>ax</i> + <i>b</i>)e<sup><i>cx</i></sup> + <i>d</i></p>
    <p class="otc__intro">Choisissez les nombres <i>a</i>, <i>b</i>, <i>c</i> et <i>d</i> : la dérivée s’affiche aussitôt, calculée pas à pas, avec le signe de <i>f</i>′, l’extremum en valeur exacte, les limites justifiées, le tableau de variations, la convexité et la courbe. Vous pouvez aussi demander la tangente en un point.</p>
  </div>
  <div class="sr__exemples-bloc"><span class="sr__petit">Exemples</span><div class="sr__exemples">${X.EXEMPLES.map(([lib], i) => `<button type="button" class="sr__exemple" data-ee-exemple="${i}" aria-pressed="${i === 0}">${e(lib)}</button>`).join('')}</div></div>
  <div class="sr__relation ee__coefs" role="group" aria-label="Nombres a, b, c et d de f(x) = (ax + b)e^(cx) + d">
    ${[['a', 'Nombre a, coefficient de x', a], ['b', 'Nombre b', b], ['c', 'Nombre c, dans l’exposant', c], ['d', 'Nombre d, ajouté à la fin', d]]
      .map(([k, aria, val]) => `<label class="ee__coef"><span class="sr__eq"><i>${k}</i> =</span>${nu(k, aria, val)}</label>`).join('\n    ')}
  </div>
  <div class="sr__options">
    <label class="sr__champ"><span class="sr__lib">Tangente au point d’abscisse <span class="sr__sous">(facultatif)</span></span><input class="sr__saisie" type="text" inputmode="decimal" autocomplete="off" spellcheck="false" data-ee-champ="x0" value="${e(x0)}"></label>
  </div>
  <p class="sr__aide">Nombres décimaux avec une virgule ou un point (0,5 ou 0.5), nombres négatifs (−2), fractions (1/3) ; <i>c</i> doit être différent de 0. Les calculs sont faits en valeurs exactes.</p>
  <div class="sr__resultat">
    <p class="otc__res-lib">Résultat</p>
    <div data-ee-resultat>${X.resultatHtml(r, 640)}</div>
    <p class="sr__annonce" data-ee-annonce aria-live="polite"></p>
  </div>
</section>`
}
