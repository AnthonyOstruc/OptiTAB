/**
 * Cours particuliers déclarés par le professeur.
 *
 * Le professeur tient un carnet d'élèves (nom, e-mail du payeur, tarif) et
 * déclare chaque cours ; le payeur reçoit le bilan et le lien /paiement/<code>.
 */
import apiClient from './client'

const PROF = '/api/subscriptions/prof'
const PUBLIC = '/api/subscriptions/lesson-payment/cours'

// ---------- Carnet d'élèves ----------
export const getElevesParticuliers = () => apiClient.get(`${PROF}/eleves-particuliers/`)
/** @param {{ nom: string, email: string, tarif_horaire: string|number }} eleve */
export const ajouterEleveParticulier = (eleve) => apiClient.post(`${PROF}/eleves-particuliers/`, eleve)
export const modifierEleveParticulier = (id, eleve) => apiClient.patch(`${PROF}/eleves-particuliers/${id}/`, eleve)
export const retirerEleveParticulier = (id) => apiClient.delete(`${PROF}/eleves-particuliers/${id}/`)

// ---------- Cours déclarés ----------
export const getCoursParticuliers = () => apiClient.get(`${PROF}/cours-particuliers/`)
/**
 * @param {{ eleve_id: number, date: string, heure: string, duree_minutes: number,
 *   bilan?: string, montant?: string|number, envoyer?: boolean }} cours
 *   date « AAAA-MM-JJ », heure « HH:MM » ; montant vide = durée × tarif.
 */
export const declarerCours = (cours) => apiClient.post(`${PROF}/cours-particuliers/`, cours)
export const modifierCours = (id, cours) => apiClient.patch(`${PROF}/cours-particuliers/${id}/`, cours)
export const envoyerCours = (id) => apiClient.post(`${PROF}/cours-particuliers/${id}/envoyer/`)
export const annulerCours = (id) => apiClient.post(`${PROF}/cours-particuliers/${id}/annuler/`)

// ---------- Payeur (sans compte) ----------
export const getCoursAPayer = (code) => apiClient.get(`${PUBLIC}/${encodeURIComponent(code)}/`)
export const payerCours = (code) => apiClient.post(`${PUBLIC}/${encodeURIComponent(code)}/payer/`)
