// Calculateur de produit scalaire et d'angle (page exercices-corriges/produit-scalaire-premiere).
//
// Le calcul et le rendu du résultat sont écrits UNE fois, dans
// outils/produit-scalaire.js. On exécute ce fichier ici, sans document, pour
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
  vm.runInContext(fs.readFileSync(path.join(ICI, 'outils', 'produit-scalaire.js'), 'utf8'), bac)
  return bac.window.OTScalaire
}

export function produitScalaireHtml() {
  const S = calcul()
  const [, mode, champs] = S.EXEMPLES[0]
  // Valeurs de départ du mode « trois points » : celles du premier exemple de ce mode.
  const points = S.EXEMPLES.find((x) => x[1] === 'points')[2]
  const v = { ...points, ...champs }
  if (mode !== 'vecteurs') throw new Error('calculateur de produit scalaire : le premier exemple doit être en mode « deux vecteurs »')
  const r = S.construire(mode, v)
  if (r.erreur) throw new Error(`calculateur de produit scalaire : premier exemple invalide (${r.erreur})`)
  const champ = (k, aria) =>
    `<input class="sr__saisie sr__saisie--eq ps__saisie" type="text" inputmode="text" autocomplete="off" spellcheck="false" data-ps-champ="${k}" value="${e(v[k])}" aria-label="${e(aria)}">`
  const couple = (nom, k, quoi) => `<p class="sr__ligne ps__ligne"><span class="sr__eq ps__nom">${nom}</span><span class="ps__par">(</span>${champ(k + 'x', `Abscisse ${quoi}`)}<span class="ps__par">;</span>${champ(k + 'y', `Ordonnée ${quoi}`)}<span class="ps__par">)</span></p>`
  const opt = (val, lib) => `<button type="button" class="ag__opt" data-ps-mode-bouton="${val}" aria-pressed="${mode === val}">${lib}</button>`
  return `<section class="otc sr ag ps" data-outil="produit-scalaire" data-ps-mode="${mode}" aria-labelledby="otc-produit-scalaire-titre">
  <div class="otc__tete">
    <p class="otc__kicker">Outil gratuit</p>
    <p class="otc__titre" id="otc-produit-scalaire-titre">Calculateur de produit scalaire et d’angle</p>
    <p class="otc__intro">Entrez les coordonnées de deux vecteurs, ou de trois points A, B et C, dans un repère orthonormé : le calculateur donne le produit scalaire, les normes, le cosinus et la mesure de l’angle, avec chaque calcul détaillé et un schéma. Les valeurs sont exactes, racines carrées comprises.</p>
  </div>
  <div class="sr__exemples-bloc"><span class="sr__petit">Exemples</span><div class="sr__exemples">${S.EXEMPLES.map(([lib], i) => `<button type="button" class="sr__exemple" data-ps-exemple="${i}" aria-pressed="${i === 0}">${e(lib)}</button>`).join('')}</div></div>
  <div class="ag__choix-bloc">
    <div class="ag__choix" role="group" aria-label="Ce que vous connaissez">${opt('vecteurs', 'Deux vecteurs')}${opt('points', 'Trois points A, B, C')}</div>
  </div>
  <div class="ag__groupe" data-ps-groupe="vecteurs"${mode === 'vecteurs' ? '' : ' hidden'}>
    ${couple('<span class="ps__v">u</span>', 'u', 'du vecteur u')}
    ${couple('<span class="ps__v">v</span>', 'v', 'du vecteur v')}
  </div>
  <div class="ag__groupe" data-ps-groupe="points"${mode === 'points' ? '' : ' hidden'}>
    ${couple('<i>A</i>', 'a', 'du point A')}
    ${couple('<i>B</i>', 'b', 'du point B')}
    ${couple('<i>C</i>', 'c', 'du point C')}
  </div>
  <p class="sr__aide">Entiers, décimaux (2,5 ou 2.5 ; au plus 2 décimales) ou fractions (1/3), entre −100 et 100. Avec trois points, le calculateur étudie les vecteurs AB et AC, donc l’angle BAC.</p>
  <div class="sr__resultat">
    <p class="otc__res-lib">Résultat</p>
    <div data-ps-resultat>${S.resultatHtml(r)}</div>
    <p class="sr__annonce" data-ps-annonce aria-live="polite"></p>
  </div>
</section>`
}
