// Outil « Développer, réduire et vérifier une expression » (page
// exercices-corriges/calcul-litteral-3e, et toute page qui le déclare).
//
// Le calcul et le rendu du résultat sont écrits UNE fois, dans
// outils/developper-reduire.js. On exécute ce fichier ici, sans document, pour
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
  vm.runInContext(fs.readFileSync(path.join(ICI, 'outils', 'developper-reduire.js'), 'utf8'), bac)
  return bac.window.OTDevelopper
}

// niveau « 4e » : sans identités remarquables (vues en 3e) ; nom = clé de l'outil dans OUTILS.
export function developperHtml({ niveau = '', nom = 'developper-reduire' } = {}) {
  const D = calcul()
  const EX = D.exemples(niveau)
  const [, expr, rep] = EX[0]
  const r = D.construire(expr, rep, niveau)
  if (r.erreur) throw new Error(`outil développer : premier exemple invalide (${r.erreur})`)
  const champ = (k, lib, val, place) => `<label class="dr__champ"><span class="dr__lib">${lib}</span><input class="dr__saisie" type="text" inputmode="text" autocomplete="off" autocapitalize="off" spellcheck="false" data-dr-champ="${k}" value="${e(val)}" placeholder="${e(place)}"></label>`
  const quoi = niveau === '4e' ? 'simple et double distributivité, parenthèses précédées d’un signe moins' : 'distributivité, double distributivité, identités remarquables'
  return `<section class="otc dr" data-outil="developper-reduire"${niveau ? ` data-dr-niveau="${e(niveau)}"` : ''} aria-labelledby="otc-${nom}-titre">
  <div class="otc__tete">
    <p class="otc__kicker">Outil gratuit</p>
    <p class="otc__titre" id="otc-${nom}-titre">Développer, réduire et vérifier une expression</p>
    <p class="otc__intro">Tapez une expression avec la lettre <i>x</i> : l’outil la développe et la réduit ligne par ligne, comme au tableau (${quoi}). Tapez aussi votre réponse pour la vérifier, qu’elle soit développée ou factorisée.</p>
  </div>
  <div class="dr__exemples-bloc"><span class="dr__petit">Exemples</span><div class="dr__exemples">${EX.map(([lib], i) => `<button type="button" class="dr__exemple" data-dr-exemple="${i}" aria-pressed="${i === 0}">${e(lib)}</button>`).join('')}</div></div>
  <div class="dr__champs">
    ${champ('expr', 'Expression à développer', expr, 'Exemple : (2x − 1)(x + 4)')}
    ${champ('rep', 'Votre réponse <span class="dr__sous">(facultatif)</span>', rep, 'Votre résultat')}
  </div>
  <p class="dr__aide">Écrivez 2x pour 2 × x, x² ou x^2 pour le carré, et mettez les parenthèses : (2x − 1)(x + 4). Pour les décimaux, une virgule ou un point.</p>
  <div class="dr__resultat">
    <p class="otc__res-lib">Résultat</p>
    <div data-dr-resultat>${D.resultatHtml(r)}</div>
    <p class="dr__annonce" data-dr-annonce aria-live="polite"></p>
  </div>
</section>`
}
