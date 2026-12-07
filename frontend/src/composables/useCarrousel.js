// Carrousel à glisser des formules d'abonnement (téléphone).
// Le défilement horizontal vient du CSS de chaque composant (scroll-snap) ;
// ici : la carte visible (points de position), aller à une carte, et ouvrir
// sur la formule recommandée. Sur ordinateur la liste ne défile pas : rien ne bouge.
import { nextTick, onBeforeUnmount, ref } from 'vue'

export function useCarrousel() {
  const liste = ref(null)
  const carteVisible = ref(0)
  let attente = 0

  const cartes = () => Array.from(liste.value?.children || [])
  const defile = () => Boolean(liste.value) && liste.value.scrollWidth > liste.value.clientWidth + 1

  // Carte dont le centre est le plus proche du centre de la liste.
  const suivreDefilement = () => {
    if (attente) return
    attente = requestAnimationFrame(() => {
      attente = 0
      const el = liste.value
      if (!el) return
      const centre = el.scrollLeft + el.clientWidth / 2
      let meilleur = 0
      let ecart = Infinity
      cartes().forEach((carte, index) => {
        const d = Math.abs(carte.offsetLeft + carte.offsetWidth / 2 - centre)
        if (d < ecart) {
          ecart = d
          meilleur = index
        }
      })
      carteVisible.value = meilleur
    })
  }

  const allerA = (index, doux = true) => {
    const el = liste.value
    const carte = cartes()[index]
    if (!el || !carte || !defile()) return
    const reduit = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
    el.scrollTo({
      left: carte.offsetLeft - (el.clientWidth - carte.offsetWidth) / 2,
      behavior: doux && !reduit ? 'smooth' : 'auto'
    })
    carteVisible.value = index
  }

  // Ouvre le carrousel sur la carte `index` (la recommandée ; la première s'il
  // n'y en a pas), sans animation. La liste peut garder la position d'un
  // contenu précédent (changement d'onglet) : on la replace toujours.
  const ouvrirSur = async (index) => {
    await nextTick()
    const cible = Math.max(index, 0)
    carteVisible.value = cible
    if (cible === 0 && liste.value) liste.value.scrollLeft = 0
    else allerA(cible, false)
  }

  onBeforeUnmount(() => {
    if (attente) cancelAnimationFrame(attente)
  })

  return { liste, carteVisible, suivreDefilement, allerA, ouvrirSur }
}
