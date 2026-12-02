import { ref, nextTick } from 'vue'
import { fetchUserGamification, updateUserXP } from '@/api/users'
import { useUserStore } from '@/stores/user'
import { useNotificationStore } from '@/stores/notifications'
import { calculateUserLevel } from '@/composables/useLevel'

// État global pour les notifications XP
const showXpNotification = ref(false)
const xpGained = ref(0)
const xpMessage = ref('')

/**
 * Composable pour gérer le système d'XP
 */
export function useXP() {
  const userStore = useUserStore()
  const notificationStore = useNotificationStore()

  /**
   * Affiche une notification XP
   */
  function showXpGain(xp = 0, message = 'XP gagné !') {
    xpGained.value = xp
    xpMessage.value = message
    showXpNotification.value = true
  }

  /**
   * Masque la notification XP
   */
  function hideXpNotification() {
    showXpNotification.value = false
    xpGained.value = 0
    xpMessage.value = ''
  }

  /**
   * Rafraîchit les données de gamification de l'utilisateur
   */
  async function refreshUserXP(skipStoreUpdate = false) {
    try {
      const response = await fetchUserGamification()
      // Supporte les deux formats possibles: { success, data: {...} } ou directement {...}
      const payload = response?.data?.data || response?.data || null
      if (payload) {
        const oldXp = Number(userStore.xp || 0)

        // Lire en toute sécurité, sinon conserver les valeurs actuelles
        const newXp = Number(payload.xp ?? userStore.xp ?? 0)
        const levelFromApi = payload.level
        const xpToNextFromApi = payload.xp_to_next ?? payload.next_level_xp ?? null

        // Calculer le niveau avec la même logique que le backend si non fourni
        const computed = calculateUserLevel(newXp)
        const newLevel = Number(levelFromApi ?? computed.level)
        const newXpToNext = Number(xpToNextFromApi ?? computed.xp_to_next)

        // Mettre à jour le store seulement si demandé (éviter d'écraser une mise à jour instantanée)
        if (!skipStoreUpdate) {
          userStore.xp = newXp
          userStore.level = newLevel
          userStore.xp_to_next = newXpToNext
        }

        // Calculer les XP gagnés
        const gainedXp = newXp - oldXp

        console.log('🎮 XP rafraîchis:', {
          oldXp,
          newXp,
          gainedXp,
          level: newLevel,
          xp_to_next: newXpToNext,
          skipStoreUpdate
        })

        return {
          success: true,
          gainedXp,
          newXp,
          newLevel,
          newXpToNext
        }
      }
    } catch (error) {
      console.warn('⚠️ Erreur lors du rafraîchissement des XP:', error)
      return {
        success: false,
        error
      }
    }
  }

  /**
   * Gain d'XP d'un mini-jeu (ex. Math Run). Le serveur fixe le montant et le
   * plafond du jour (backend/users/xp.py) : on affiche ce qu'il a réellement
   * compté, jamais une estimation (au-delà du plafond, il renvoie 0).
   * Le premier argument est gardé pour la compatibilité ; il n'est plus envoyé.
   */
  async function updateUserXPInstantly(_xpDelta, reason = 'math_run') {
    const oldXp = Number(userStore.xp || 0)
    const oldLevel = Number(userStore.level || 0)
    try {
      const response = await updateUserXP({ reason })
      const d = response?.data?.data || {}
      const newXp = Number(d.new_xp ?? oldXp)
      const calcule = calculateUserLevel(newXp)
      const newLevel = Number(d.level ?? calcule.level)
      const newXpToNext = Number(d.xp_to_next ?? calcule.xp_to_next)
      userStore.xp = newXp
      userStore.level = newLevel
      userStore.xp_to_next = newXpToNext
      await nextTick()
      const levelUp = newLevel > oldLevel
      if (levelUp) notificationStore.notifyLevelUp(newLevel, newXp, newXpToNext)
      return { success: true, xpGained: Number(d.xp_gained || 0), oldXp, newXp, oldLevel, newLevel, levelUp }
    } catch (error) {
      console.warn('⚠️ XP du jeu non enregistrés :', error)
      return { success: false, xpGained: 0, oldXp, newXp: oldXp, oldLevel, newLevel: oldLevel, levelUp: false }
    }
  }

  /**
   * Fin d'un quiz : les XP ont déjà été comptés par le serveur à l'envoi du
   * résultat ; on relit seulement le total pour mettre l'affichage à jour.
   */
  async function handleQuizCompletion(quizId, xpDelta, attempt = 1, quizTitle = 'Quiz') {
    const oldLevel = Number(userStore.level || 0)
    if (xpDelta > 0) notificationStore.notifyXPGained(xpDelta, quizTitle, attempt)
    const result = await refreshUserXP(false)
    if (result?.success && result.newLevel > oldLevel) {
      notificationStore.notifyLevelUp(result.newLevel, result.newXp, result.newXpToNext)
    }
    return result || { success: false, gainedXp: 0 }
  }

  return {
    // État réactif
    showXpNotification,
    xpGained,
    xpMessage,

    // Méthodes
    showXpGain,
    hideXpNotification,
    refreshUserXP,
    updateUserXPInstantly,
    handleQuizCompletion
  }
}
