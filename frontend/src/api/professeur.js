import apiClient from './client'

// Espace professeur (administrateurs et comptes autorisés par un administrateur).

// Élèves, les plus récemment actifs d'abord. `q` : nom, prénom ou e-mail.
export const getEleves = (q = '') => apiClient.get('/api/users/prof/eleves/', { params: q ? { q } : {} })

// Exercices d'un chapitre avec le statut de l'élève pour chacun.
export const getChapitreEleve = (eleveId, notionId) =>
  apiClient.get(`/api/users/prof/eleves/${eleveId}/chapitres/${notionId}/`)

// Fixe le statut d'un exercice pour un élève : 'acquired', 'not_acquired' ou null (efface).
export const setStatutEleve = (eleveId, exerciceId, status) =>
  apiClient.put(`/api/users/prof/eleves/${eleveId}/exercices/${exerciceId}/statut/`, { status })

// Administrateur : comptes ayant l'espace professeur.
export const getAccesProfesseurs = () => apiClient.get('/api/users/prof/acces/')
export const ouvrirAccesProfesseur = (email) => apiClient.post('/api/users/prof/acces/', { email })
export const retirerAccesProfesseur = (userId) => apiClient.delete(`/api/users/prof/acces/${userId}/`)

// Donne des exercices à faire à un élève (notification sur le site + e-mail).
export const donnerExercices = (eleveId, exerciceIds, message = '') =>
  apiClient.post(`/api/users/prof/eleves/${eleveId}/devoirs/`, { exercice_ids: exerciceIds, message })

// Retire un exercice de la liste « à faire » de l'élève.
export const retirerExerciceAFaire = (eleveId, exerciceId) =>
  apiClient.delete(`/api/users/prof/eleves/${eleveId}/devoirs/${exerciceId}/`)

// Exercices donnés à un élève : { devoirs: [...], restants }.
export const getDevoirsEleve = (eleveId) => apiClient.get(`/api/users/prof/eleves/${eleveId}/devoirs/`)

// Un exercice complet (énoncé, corrigé, figures), pour le lire avant de le donner.
export const getExerciceProf = (exerciceId) => apiClient.get(`/api/users/prof/exercices/${exerciceId}/`)
