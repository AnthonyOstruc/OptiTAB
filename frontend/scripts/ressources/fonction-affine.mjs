// Fonction affine passant par deux points (page exercices-corriges/fonctions-3e).
//
// Le calcul et le rendu du résultat sont écrits UNE fois, dans
// outils/fonction-affine.js. On exécute ce fichier ici, sans document, pour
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
  vm.runInContext(fs.readFileSync(path.join(ICI, 'outils', 'fonction-affine.js'), 'utf8'), bac)
  return bac.window.OTAffine
}

export function fonctionAffineHtml() {
  const A = calcul()
  const [, xA, yA, xB, yB, x0, y0] = A.EXEMPLES[0]
  const r = A.construire(xA, yA, xB, yB, x0, y0)
  if (r.erreur) throw new Error(`outil fonction affine : premier exemple invalide (${r.erreur})`)
  const nu = (k, aria, val) => `<input class="sr__saisie fa__saisie" type="text" inputmode="decimal" autocomplete="off" spellcheck="false" data-fa-champ="${k}" value="${e(val)}" aria-label="${e(aria)}">`
  const point = (nom) => `<p class="sr__ligne fa__point"><span class="sr__eq">${nom} (</span>${nu('x' + nom, `Abscisse du point ${nom}`, nom === 'A' ? xA : xB)}<span class="sr__eq">;</span>${nu('y' + nom, `Ordonnée du point ${nom}`, nom === 'A' ? yA : yB)}<span class="sr__eq">)</span></p>`
  const champ = (k, lib, val) => `<label class="sr__champ"><span class="sr__lib">${lib}</span><input class="sr__saisie" type="text" inputmode="decimal" autocomplete="off" spellcheck="false" data-fa-champ="${k}" value="${e(val)}"></label>`
  return `<section class="otc sr fa" data-outil="fonction-affine" aria-labelledby="otc-fonction-affine-titre">
  <div class="otc__tete">
    <p class="otc__kicker">Outil gratuit</p>
    <p class="otc__titre" id="otc-fonction-affine-titre">Fonction affine passant par deux points</p>
    <p class="otc__intro">Tapez les coordonnées de deux points A et B : l’expression <i>f</i>(<i>x</i>) = <i>ax</i> + <i>b</i> s’affiche aussitôt, avec le calcul de <i>a</i> et de <i>b</i> pas à pas, la vérification et la droite tracée. Vous pouvez aussi demander une image et un antécédent.</p>
  </div>
  <div class="sr__exemples-bloc"><span class="sr__petit">Exemples</span><div class="sr__exemples">${A.EXEMPLES.map(([lib], i) => `<button type="button" class="sr__exemple" data-fa-exemple="${i}" aria-pressed="${i === 0}">${e(lib)}</button>`).join('')}</div></div>
  <div class="sr__relation" role="group" aria-label="Coordonnées des deux points">
    ${point('A')}
    ${point('B')}
  </div>
  <div class="sr__options">
    ${champ('x0', 'Image de <span class="sr__sous">(facultatif)</span>', x0)}
    ${champ('y0', 'Antécédent de <span class="sr__sous">(facultatif)</span>', y0)}
  </div>
  <p class="sr__aide">Nombres décimaux avec une virgule ou un point (2,5 ou 2.5), nombres négatifs (−3), fractions (1/3). Les calculs sont faits en valeurs exactes.</p>
  <div class="sr__resultat">
    <p class="otc__res-lib">Résultat</p>
    <div data-fa-resultat>${A.resultatHtml(r, 640)}</div>
    <p class="sr__annonce" data-fa-annonce aria-live="polite"></p>
  </div>
</section>`
}
