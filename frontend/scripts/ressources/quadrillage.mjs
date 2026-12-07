// Outil « Aire et périmètre sur quadrillage » (page exercices-corriges/
// perimetres-aires-6e, et toute page qui le déclare).
//
// Le calcul et le rendu sont écrits UNE fois, dans outils/quadrillage.js. On
// exécute ce fichier ici, sans document, pour écrire dans la page la première
// figure et son résultat : la page est complète sans JavaScript.
import fs from 'node:fs'
import path from 'node:path'
import vm from 'node:vm'
import { fileURLToPath } from 'node:url'

const ICI = path.dirname(fileURLToPath(import.meta.url))
const e = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;')

function calcul() {
  const bac = { window: {} }
  vm.createContext(bac)
  vm.runInContext(fs.readFileSync(path.join(ICI, 'outils', 'quadrillage.js'), 'utf8'), bac)
  return bac.window.OTQuadrillage
}

export function quadrillageHtml() {
  const Q = calcul()
  const [, cases] = Q.EXEMPLES[0]
  const r = Q.calculer(cases)
  const plein = new Set(cases)
  const lignes = []
  for (let y = 0; y < Q.LIGNES; y++) {
    const c = []
    for (let x = 0; x < Q.COLS; x++) {
      const k = `${x},${y}`
      c.push(`<button type="button" class="${Q.classes(r, k)}" data-qd-case="${k}" aria-pressed="${plein.has(k)}" aria-label="Carreau colonne ${x + 1}, ligne ${y + 1}" tabindex="${x === 0 && y === 0 ? 0 : -1}"></button>`)
    }
    lignes.push(c.join(''))
  }
  return `<section class="otc qd" data-outil="quadrillage" aria-labelledby="otc-quadrillage-titre">
  <div class="otc__tete">
    <p class="otc__kicker">Outil gratuit</p>
    <p class="otc__titre" id="otc-quadrillage-titre">Aire et périmètre sur quadrillage</p>
    <p class="otc__intro">Cliquez sur les carreaux pour dessiner une figure : son aire et son périmètre s’affichent aussitôt. Défi : avec 12 carreaux, trouvez la figure qui a le plus petit périmètre, puis celle qui a le plus grand.</p>
  </div>
  <div class="qd__exemples-bloc"><span class="qd__petit">Figures toutes prêtes</span><div class="qd__exemples">${Q.EXEMPLES.map(([lib], i) => `<button type="button" class="qd__exemple" data-qd-exemple="${i}" aria-pressed="${i === 0}">${e(lib)}</button>`).join('')}</div></div>
  <div class="qd__corps">
    <div class="qd__grille" data-qd-grille role="group" aria-label="Quadrillage de ${Q.COLS} carreaux sur ${Q.LIGNES} : cliquez sur un carreau pour le colorier ou l’effacer ; flèches du clavier pour se déplacer">${lignes.join('')}</div>
    <div class="qd__resultat">
      <p class="otc__res-lib">Résultat</p>
      <div data-qd-resultat>${Q.resultatHtml(r)}</div>
      <p class="qd__legende"><span class="qd__trait" aria-hidden="true"></span>En bleu foncé, le contour : chaque côté de carreau compte pour 1 dans le périmètre.</p>
      <p class="qd__annonce" data-qd-annonce aria-live="polite"></p>
    </div>
  </div>
</section>`
}
