// Quiz des chapitres (onglet « Quiz ») : un fichier <id de la notion>.json par
// chapitre, produit par frontend/cours/format_v1/outils/construire_quiz.py.
// Les figures sont dans public/quiz/<id>/. Chargés seulement à l'ouverture.
import { CHAPITRES_A_DEUX_QUIZ, CHAPITRES_SANS_EPREUVE } from './deux_quiz.js'

const fichiers = import.meta.glob('./*.json')

// Quiz d'un chapitre : 3 quiz de 5 questions + l'épreuve de synthèse (numéros 1 à 4,
// consignes du 2026-12-02) ; de la 6e au CE1, 2 quiz seulement (numéros 1, 2 et 4 :
// l'épreuve garde le numéro 4) ; du CM2 au CE1, pas d'épreuve (numéros 1 et 2, consigne
// du 2026-12-04). Écrit une seule fois ici pour les cartes et le bulletin.
export const QUIZ_PAR_CHAPITRE = 4
export const EPREUVE_NUMERO = 4
const deuxQuiz = new Set(CHAPITRES_A_DEUX_QUIZ.map(String))
const sansEpreuve = new Set(CHAPITRES_SANS_EPREUVE.map(String))

// Le chapitre finit-il par l'épreuve de synthèse ? (non du CM2 au CE1)
export function aUneEpreuve(notionId) {
  return !sansEpreuve.has(String(notionId))
}

// Numéros des quiz d'un chapitre, épreuve comprise : [1, 2, 3, 4], [1, 2, 4] ou [1, 2]
export function numerosQuiz(notionId) {
  const cours = deuxQuiz.has(String(notionId)) ? [1, 2] : [1, 2, 3]
  return aUneEpreuve(notionId) ? [...cours, EPREUVE_NUMERO] : cours
}

export function aUnQuiz(notionId) {
  return `./${notionId}.json` in fichiers
}

export async function chargerQuiz(notionId) {
  const charger = fichiers[`./${notionId}.json`]
  if (!charger) return null
  const module = await charger()
  return module.default || module
}
