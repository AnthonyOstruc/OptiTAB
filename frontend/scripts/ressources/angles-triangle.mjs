// Outil « Calculer les angles d'un triangle » (page exercices-corriges/
// angles-5e, et toute page qui le déclare).
//
// Le calcul et le rendu sont écrits UNE fois, dans outils/angles-triangle.js.
// On exécute ce fichier ici, sans document, pour écrire dans la page le premier
// cas et son résultat (dessin compris) : la page est complète sans JavaScript.
import fs from 'node:fs'
import path from 'node:path'
import vm from 'node:vm'
import { fileURLToPath } from 'node:url'

const ICI = path.dirname(fileURLToPath(import.meta.url))
const e = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;')

function calcul() {
  const bac = { window: {} }
  vm.createContext(bac)
  vm.runInContext(fs.readFileSync(path.join(ICI, 'outils', 'angles-triangle.js'), 'utf8'), bac)
  return bac.window.OTAngles
}

const champ = (k, lib, val) => `<label class="at__champ"><span class="at__lib">${lib}</span><span class="at__saisie-bloc"><input class="at__saisie" type="text" inputmode="decimal" autocomplete="off" data-at-k="${k}" value="${e(val)}"><span class="at__unite" aria-hidden="true">°</span></span></label>`

export function anglesTriangleHtml() {
  const A = calcul()
  const D = A.DEPART
  const r = A.calculer('deux', D.deux)
  if (!r.angles) throw new Error('outil angles : premier cas invalide')
  const panneaux = {
    deux: `${champ('a', 'Angle A', D.deux.a)}${champ('b', 'Angle B', D.deux.b)}`,
    isocele: `<label class="at__champ at__champ--choix"><span class="at__lib">Je connais</span><select class="at__saisie at__choix" data-at-k="quoi"><option value="sommet" selected>l’angle au sommet A</option><option value="base">un angle à la base, en B</option></select></label>${champ('a', 'Sa mesure', D.isocele.a)}`,
    rectangle: `<p class="at__fixe">Triangle rectangle en A : angle A = 90°.</p>${champ('a', 'Angle B (aigu)', D.rectangle.a)}`
  }
  return `<section class="otc at" data-outil="angles-triangle" aria-labelledby="otc-angles-triangle-titre">
  <div class="otc__tete">
    <p class="otc__kicker">Outil gratuit</p>
    <p class="otc__titre" id="otc-angles-triangle-titre">Calculer les angles d’un triangle</p>
    <p class="otc__intro">Choisissez votre cas et tapez les mesures connues : l’outil calcule l’angle qui manque, écrit le calcul, donne la nature du triangle et le dessine avec ses angles.</p>
  </div>
  <div class="at__onglets" role="tablist" aria-label="Ce que l’on connaît">${A.MODES.map(([m, lib], i) => `<button type="button" role="tab" class="at__onglet" data-at-mode="${m}" id="at-o-${m}" aria-controls="at-p-${m}" aria-selected="${i === 0}" tabindex="${i === 0 ? 0 : -1}">${e(lib)}</button>`).join('')}</div>
  ${A.MODES.map(([m], i) => `<div class="at__panneau" data-at-panneau="${m}" id="at-p-${m}" role="tabpanel" aria-labelledby="at-o-${m}"${i ? ' hidden' : ''}>${panneaux[m]}</div>`).join('\n  ')}
  <div class="at__resultat">
    <p class="otc__res-lib">Résultat</p>
    <div data-at-resultat>${A.resultatHtml(r)}</div>
    <p class="at__annonce" data-at-annonce aria-live="polite"></p>
  </div>
</section>`
}
