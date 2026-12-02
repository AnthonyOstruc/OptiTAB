// Défilement de l'onglet Quiz : la page du chapitre garde en haut de l'écran la
// barre du site et les onglets (Cours, Fiche, Exercices, Quiz). On amène donc un
// élément JUSTE SOUS les onglets, jamais caché derrière.

// Hauteur occupée en haut de l'écran par ce qui reste collé (barre + onglets).
export function margeHaute() {
  if (typeof document === 'undefined') return 16
  const onglets = document.querySelector('.ch-tabs')
  if (onglets) {
    const haut = parseFloat(getComputedStyle(onglets).top) || 0
    return haut + onglets.offsetHeight + 12
  }
  return 16
}

// Fait défiler pour que `el` commence sous les onglets.
// `seulementSiCache` : ne bouge que si l'élément est hors de la zone visible
// (au-dessus, ou trop bas pour être vu sans défiler).
export function amener(el, { seulementSiCache = false, lisse = true } = {}) {
  if (!el || typeof window === 'undefined') return
  const marge = margeHaute()
  const haut = el.getBoundingClientRect().top
  if (seulementSiCache && haut >= marge - 1 && haut <= window.innerHeight * 0.6) return
  const reduit = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
  window.scrollTo({ top: Math.max(0, window.scrollY + haut - marge), behavior: lisse && !reduit ? 'smooth' : 'auto' })
}
