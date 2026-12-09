// Calculateur de suite arithmétique ou géométrique (page exercices-corriges/suites-premiere).
//
// Le calcul et le rendu du résultat sont écrits UNE fois, dans
// outils/suite-arith-geo.js. On exécute ce fichier ici, sans document, pour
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
  vm.runInContext(fs.readFileSync(path.join(ICI, 'outils', 'suite-arith-geo.js'), 'utf8'), bac)
  return bac.window.OTArithGeo
}

export function suiteArithGeoHtml() {
  const A = calcul()
  const [, mode, type, champs] = A.EXEMPLES[0]
  // Valeurs de départ du mode « deux termes » : celles du premier exemple de ce mode.
  const deux = A.EXEMPLES.find((x) => x[1] === 'deux')[3]
  const v = { ...deux, ...champs }
  if (mode !== 'raison' || type !== 'arith') throw new Error('calculateur de suites : le premier exemple doit être « arithmétique, premier terme et raison »')
  const r = A.construire(mode, type, v)
  if (r.erreur) throw new Error(`calculateur de suites : premier exemple invalide (${r.erreur})`)
  const champ = (k, aria, cls = 'sr__saisie sr__saisie--eq', mode = 'decimal') =>
    `<input class="${cls}" type="text" inputmode="${mode}" autocomplete="off" spellcheck="false" data-ag-champ="${k}" value="${e(v[k])}" aria-label="${e(aria)}">`
  const rang = (k, aria) => champ(k, aria, 'sr__saisie ag__rang', 'numeric')
  const opt = (attr, val, lib, actif) => `<button type="button" class="ag__opt" ${attr}="${val}" aria-pressed="${actif}">${lib}</button>`
  return `<section class="otc sr ag" data-outil="suite-arith-geo" data-ag-type="${type}" data-ag-mode="${mode}" aria-labelledby="otc-suite-arith-geo-titre">
  <div class="otc__tete">
    <p class="otc__kicker">Outil gratuit</p>
    <p class="otc__titre" id="otc-suite-arith-geo-titre">Calculateur de suite arithmétique ou géométrique</p>
    <p class="otc__intro">Choisissez le type de suite, puis entrez le premier terme et la raison, ou deux termes de la suite : le calculateur donne le terme général, le terme de rang n, la somme des termes, la raison et le sens de variation, avec chaque calcul détaillé. Les résultats sont exacts, fractions comprises.</p>
  </div>
  <div class="sr__exemples-bloc"><span class="sr__petit">Exemples</span><div class="sr__exemples">${A.EXEMPLES.map(([lib], i) => `<button type="button" class="sr__exemple" data-ag-exemple="${i}" aria-pressed="${i === 0}">${e(lib)}</button>`).join('')}</div></div>
  <div class="ag__choix-bloc">
    <div class="ag__choix" role="group" aria-label="Type de suite">${opt('data-ag-type', 'arith', 'Arithmétique', type === 'arith')}${opt('data-ag-type', 'geo', 'Géométrique', type === 'geo')}</div>
    <div class="ag__choix" role="group" aria-label="Ce que vous connaissez">${opt('data-ag-mode', 'raison', 'Premier terme et raison', mode === 'raison')}${opt('data-ag-mode', 'deux', 'Deux termes connus', mode === 'deux')}</div>
  </div>
  <div class="ag__groupe" data-ag-groupe="raison"${mode === 'raison' ? '' : ' hidden'}>
    <p class="sr__ligne"><span class="ag__lib">Premier terme</span><span class="ag__u"><i>u</i><select class="ag__indice" data-ag-champ="p" aria-label="Rang du premier terme : 0 ou 1"><option value="0"${v.p === '0' ? ' selected' : ''}>0</option><option value="1"${v.p === '1' ? ' selected' : ''}>1</option></select></span><span class="sr__eq">=</span>${champ('u', 'Valeur du premier terme')}</p>
    <p class="sr__ligne"><span class="sr__eq">Raison <i data-ag-lettre>${type === 'geo' ? 'q' : 'r'}</i> =</span>${champ('r', 'Raison de la suite')}</p>
    <p class="sr__ligne"><span class="sr__eq">Rang <i>n</i> =</span>${champ('n', 'Rang n du terme et de la somme', 'sr__saisie sr__saisie--eq', 'numeric')}</p>
  </div>
  <div class="ag__groupe" data-ag-groupe="deux"${mode === 'deux' ? '' : ' hidden'}>
    <p class="sr__ligne"><span class="ag__lib">Un terme connu</span><span class="ag__u"><i>u</i>${rang('i', 'Rang du premier terme connu')}</span><span class="sr__eq">=</span>${champ('ui', 'Valeur du premier terme connu')}</p>
    <p class="sr__ligne"><span class="ag__lib">Un autre terme connu</span><span class="ag__u"><i>u</i>${rang('j', 'Rang du second terme connu')}</span><span class="sr__eq">=</span>${champ('uj', 'Valeur du second terme connu')}</p>
  </div>
  <p class="sr__aide">Nombres décimaux avec une virgule ou un point (1,04 ou 1.04 ; au plus 6 décimales), nombres négatifs (−2,5), fractions (1/3). Une hausse de 4 % correspond à une raison q = 1,04 ; une baisse de 20 % à q = 0,8.</p>
  <div class="sr__resultat">
    <p class="otc__res-lib">Résultat</p>
    <div data-ag-resultat>${A.resultatHtml(r, 640)}</div>
    <p class="sr__annonce" data-ag-annonce aria-live="polite"></p>
  </div>
</section>`
}
