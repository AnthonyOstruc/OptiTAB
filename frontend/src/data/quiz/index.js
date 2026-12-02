// Quiz des chapitres (onglet « Quiz ») : un fichier <id de la notion>.json par
// chapitre, produit par frontend/cours/format_v1/outils/construire_quiz.py.
// Les figures sont dans public/quiz/<id>/. Chargés seulement à l'ouverture.
const fichiers = import.meta.glob('./*.json')

// Quiz d'un chapitre : 3 quiz de 5 questions + l'épreuve de synthèse (numéros 1 à 4,
// consignes du 2026-12-02). Écrit une seule fois ici pour les cartes et le bulletin.
export const QUIZ_PAR_CHAPITRE = 4

export function aUnQuiz(notionId) {
  return `./${notionId}.json` in fichiers
}

export async function chargerQuiz(notionId) {
  const charger = fichiers[`./${notionId}.json`]
  if (!charger) return null
  const module = await charger()
  return module.default || module
}
