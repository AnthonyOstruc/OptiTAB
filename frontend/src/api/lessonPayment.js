/**
 * API Versements ponctuels — cours particuliers.
 *
 * Le professeur envoie le lien /paiement, la personne saisit le montant
 * convenu et règle par carte. Aucun compte requis.
 */
import apiClient from './client'

const BASE = '/api/subscriptions/lesson-payment'

/** Bornes de montant appliquées par le serveur (min, max, devise). */
export function getLessonPaymentConfig() {
  return apiClient.get(`${BASE}/config/`)
}

/**
 * Crée la session Stripe et renvoie l'URL de paiement.
 * @param {{ amount: string|number, payer_name: string, email: string,
 *   date_cours: string, heure_cours: string, label?: string }} payload
 *   date_cours au format AAAA-MM-JJ, heure_cours au format HH:MM ;
 *   label = précision libre ajoutée après la date du cours.
 */
export function createLessonPaymentSession(payload) {
  return apiClient.post(`${BASE}/create-session/`, payload)
}

/** État d'un versement, pour la page de confirmation (`recu` = jeton du reçu, une fois payé). */
export function getLessonPaymentStatus(sessionId) {
  return apiClient.get(`${BASE}/status/`, { params: { session_id: sessionId } })
}

/** Reçu OptiTAB d'un versement payé, pour la page /paiement/recu/<jeton>. */
export function getRecuVersement(jeton) {
  return apiClient.get(`${BASE}/recu/${encodeURIComponent(jeton)}/`)
}

/** Adresse du même reçu en PDF : un simple lien, le navigateur le télécharge. */
export function urlRecuPdf(jeton) {
  return `${apiClient.defaults.baseURL || ''}${BASE}/recu/${encodeURIComponent(jeton)}/pdf/`
}
