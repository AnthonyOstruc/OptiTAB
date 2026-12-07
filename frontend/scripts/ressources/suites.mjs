// Simulateur de suite récurrente u(n+1) = a × u(n) + b (page
// exercices-corriges/suites-terminale).
//
// Le calcul et le rendu du résultat sont écrits UNE fois, dans
// outils/suite-recurrente.js. On exécute ce fichier ici, sans document, pour
// écrire dans la page le résultat du premier exemple : la page est complète
// sans JavaScript (robots, IA) et identique à ce qu'affiche le simulateur.
import fs from 'node:fs'
import path from 'node:path'
import vm from 'node:vm'
import { fileURLToPath } from 'node:url'

const ICI = path.dirname(fileURLToPath(import.meta.url))
const e = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;')

function calcul() {
  const bac = { window: {} }
  vm.createContext(bac)
  vm.runInContext(fs.readFileSync(path.join(ICI, 'outils', 'suite-recurrente.js'), 'utf8'), bac)
  return bac.window.OTSuite
}

export function suiteRecurrenteHtml() {
  const S = calcul()
  const [, u0, a, b, seuil, nb] = S.EXEMPLES[0]
  const r = S.construire(u0, a, b, seuil, nb)
  if (r.erreur) throw new Error(`simulateur de suite : premier exemple invalide (${r.erreur})`)
  const champ = (k, lib, val, mode = 'decimal') => `<label class="sr__champ"><span class="sr__lib">${lib}</span><input class="sr__saisie" type="text" inputmode="${mode}" autocomplete="off" spellcheck="false" data-sr-champ="${k}" value="${e(val)}"></label>`
  // Champ dans la relation : sans étiquette visible (la relation se lit d'une traite).
  const nu = (k, aria, val) => `<input class="sr__saisie sr__saisie--eq" type="text" inputmode="decimal" autocomplete="off" spellcheck="false" data-sr-champ="${k}" value="${e(val)}" aria-label="${e(aria)}">`
  return `<section class="otc sr" data-outil="suite-recurrente" aria-labelledby="otc-suite-recurrente-titre">
  <div class="otc__tete">
    <p class="otc__kicker">Outil gratuit</p>
    <p class="otc__titre" id="otc-suite-recurrente-titre">Simulateur de suite récurrente</p>
    <p class="otc__intro">Tapez le premier terme et la relation de récurrence u<sub>n+1</sub> = a × u<sub>n</sub> + b : la nature de la suite, sa formule explicite, sa limite, ses termes et le rang du seuil s’affichent aussitôt, avec le programme Python.</p>
  </div>
  <div class="sr__exemples-bloc"><span class="sr__petit">Exemples</span><div class="sr__exemples">${S.EXEMPLES.map(([lib], i) => `<button type="button" class="sr__exemple" data-sr-exemple="${i}" aria-pressed="${i === 0}">${e(lib)}</button>`).join('')}</div></div>
  <div class="sr__relation" role="group" aria-label="Définition de la suite">
    <p class="sr__ligne"><span class="sr__eq"><i>u</i><sub>0</sub> =</span>${nu('u0', 'Premier terme u0', u0)}</p>
    <p class="sr__ligne"><span class="sr__eq"><i>u</i><sub><i>n</i>+1</sub> =</span>${nu('a', 'Coefficient a', a)}<span class="sr__eq">× <i>u</i><sub><i>n</i></sub> +</span>${nu('b', 'Constante b', b)}</p>
  </div>
  <div class="sr__options">
    ${champ('seuil', 'Seuil <span class="sr__sous">(facultatif)</span>', seuil)}
    ${champ('nb', 'Termes affichés', nb, 'numeric')}
  </div>
  <p class="sr__aide">Nombres décimaux avec une virgule ou un point (0,9 ou 0.9), nombres négatifs (−0,5), fractions (1/3). Pour une suite arithmétique, prenez a = 1 ; pour une suite géométrique, b = 0.</p>
  <div class="sr__resultat">
    <p class="otc__res-lib">Résultat</p>
    <div data-sr-resultat>${S.resultatHtml(r, 640)}</div>
    <p class="sr__annonce" data-sr-annonce aria-live="polite"></p>
  </div>
</section>`
}
