import { computed, reactive } from 'vue'
import { donnerExercices } from '@/api/professeur'
import { pluriel } from '@/utils/espaceFormat'

// Espace professeur : exercices cochés « À faire » pour un élève. Le choix est
// gardé d'une page à l'autre (tableau de bord de l'élève ↔ ses chapitres), puis
// envoyé en une fois.
const etats = new Map()
const minuteurs = new Map()

export function useChoixExercices(eleveId) {
  const cle = String(eleveId)
  if (!etats.has(cle)) {
    etats.set(cle, reactive({ choisis: [], message: '', envoi: false, ok: '', erreur: '', version: 0 }))
  }
  const etat = etats.get(cle)
  const ids = computed(() => etat.choisis.map((c) => c.id))

  function basculer(ex) {
    etat.ok = ''
    etat.erreur = ''
    etat.choisis = ids.value.includes(ex.id) ? etat.choisis.filter((c) => c.id !== ex.id) : [...etat.choisis, ex]
  }

  function vider() {
    etat.choisis = []
  }

  async function envoyer(prenom = '') {
    if (!etat.choisis.length || etat.envoi) return false
    etat.envoi = true
    etat.erreur = ''
    try {
      const res = await donnerExercices(cle, ids.value, etat.message)
      const n = res?.data?.data?.nombre || etat.choisis.length
      const sansMail = res?.data?.data?.email_envoye === false
      etat.ok = `${pluriel(n, 'exercice envoyé', 'exercices envoyés')} à ${prenom || 'l’élève'}${sansMail ? ' (notification sur le site ; l’e-mail n’a pas pu partir)' : ''}.`
      etat.choisis = []
      etat.message = ''
      etat.version += 1
      clearTimeout(minuteurs.get(cle))
      // Si l'e-mail n'est pas parti, le message reste affiché : il faut le voir.
      if (!sansMail) minuteurs.set(cle, setTimeout(() => { etat.ok = '' }, 6000))
      return true
    } catch (e) {
      etat.erreur = e?.response?.data?.message || 'L’envoi n’a pas abouti. Vérifiez votre connexion puis réessayez.'
      return false
    } finally {
      etat.envoi = false
    }
  }

  return { etat, ids, basculer, vider, envoyer }
}
