import { computed, ref, watch } from 'vue'

// Matière ouverte (Maths / Physique-chimie…) des pages Chapitres et Bulletin.
// Le choix est gardé dans le navigateur et partagé entre les deux pages : on
// retrouve la même matière après une actualisation ou en passant de l'une à l'autre.
const CLE_MATIERE = 'optitab:espace:matiere'

function lireMatiere() {
  try {
    const v = Number(localStorage.getItem(CLE_MATIERE))
    return Number.isFinite(v) && v > 0 ? v : null
  } catch {
    return null
  }
}

// chapitres : ref ou computed d'une liste de chapitres { matiere_id, matiere }.
// Renvoie les matières dans l'ordre du programme et la matière courante
// (modifiable, à brancher sur OngletsMatieres avec v-model).
export function useMatiereActive(chapitres) {
  const choisie = ref(lireMatiere())
  watch(choisie, (id) => {
    try {
      if (id) localStorage.setItem(CLE_MATIERE, String(id))
    } catch {
      /* stockage indisponible (navigation privée) : on garde juste le choix en mémoire */
    }
  })

  const matieres = computed(() => {
    const vues = new Map()
    ;(chapitres.value || []).forEach((c) => {
      if (!vues.has(c.matiere_id)) vues.set(c.matiere_id, { id: c.matiere_id, nom: c.matiere })
    })
    return [...vues.values()]
  })

  // Par défaut : Mathématiques (sinon la première matière de la liste).
  const matiereParDefaut = computed(() => {
    const maths = matieres.value.find((m) => /math/i.test(m.nom || ''))
    return (maths || matieres.value[0])?.id ?? null
  })

  const matiereCourante = computed({
    get: () => (matieres.value.some((m) => m.id === choisie.value) ? choisie.value : matiereParDefaut.value),
    set: (id) => {
      choisie.value = id
    }
  })

  return { matieres, matiereCourante }
}
