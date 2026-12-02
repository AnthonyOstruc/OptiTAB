<template>
  <div class="es apercu-quiz">
    <!-- ?notes=1 : cartes « Mes quiz » (élève) et « Notes aux quiz » (parent) avec des notes d'exemple -->
    <!-- ?objectif=1 : carte « Objectif du jour » (élève, puis parent / professeur) avec des données d'exemple -->
    <div v-if="route.query.objectif" class="apercu-notes">
      <ObjectifJour :assiduite="objectif" />
      <ObjectifJour :assiduite="objectifAtteint" />
      <ObjectifJour :assiduite="objectif" suivi prenom="Lina" />
    </div>
    <div v-else-if="route.query.notes" class="apercu-notes">
      <QuizNotes :chapitres="exemple" />
      <QuizNotes :chapitres="exemple" parent />
      <QuizNotes :chapitres="[{ id: route.params.notionId, titre: 'Fonction exponentielle' }]" />
    </div>
    <ChapitreQuiz v-else :notion-id="route.params.notionId" />
  </div>
</template>

<script setup>
// Aperçu local d'un quiz (route déclarée seulement en développement) : permet
// de relire et de photographier un quiz du chantier sans compte élève.
import { useRoute } from 'vue-router'
import ChapitreQuiz from '@/components/espace/ChapitreQuiz.vue'
import QuizNotes from '@/components/espace/QuizNotes.vue'
import ObjectifJour from '@/components/espace/ObjectifJour.vue'
import { assiduiteExemple } from '@/config/espace'
import '@/styles/espace.css'

const route = useRoute()
const objectif = assiduiteExemple()
const base = assiduiteExemple()
const objectifAtteint = { ...base, xp_jour: 23, objectif_atteint: true, serie: 5, badges: [], semaine: base.semaine.map((j) => (j.aujourd_hui ? { ...j, xp: 23, atteint: true } : j)) }
const ilYa = (jours) => new Date(Date.now() - jours * 86400000).toISOString()
// Notes d'exemple : titres longs et longues listes « À revoir » (cas réels du 02/12)
const q = (n) => ({ derniere: n, meilleure: n, essais: 1, quand: ilYa(1), a_revoir: [] })
const exemple = [
  { id: 98, titre: 'Équations différentielles', quiz: { derniere: 4, meilleure: 4, essais: 1, quand: ilYa(0.001), a_revoir: ['Modéliser et changer de fonction', 'Méthode d’Euler'], faits: [1], par_quiz: { 1: q(4) } } },
  { id: 85, titre: 'Fonction exponentielle', quiz: { derniere: 16.3, meilleure: 17.5, essais: 3, quand: ilYa(0.1), a_revoir: ['Limites et fonctions $e^{u}$'], faits: [1, 2, 3, 4], par_quiz: { 1: q(20), 2: q(16), 3: q(12), 4: q(17.3) } } },
  { id: 82, titre: 'Limites des fonctions', quiz: { derniere: 11.3, meilleure: 11.3, essais: 1, quand: ilYa(2), a_revoir: ['Limite d’une fonction en l’infini', 'Limite infinie en un réel', 'Fonctions de référence'], faits: [1, 2], par_quiz: { 1: q(8), 2: q(14.6) } } },
  { id: 81, titre: 'Suites : récurrence, limites et convergence', quiz: { derniere: 6.7, meilleure: 6.7, essais: 3, quand: ilYa(5), a_revoir: ['Raisonnement par récurrence', 'Limite d’une suite', 'Opérations sur les limites', 'Suites géométriques', 'Suites monotones et suites $u_{n+1} = f(u_n)$', 'Suite auxiliaire'], faits: [1, 2, 3], par_quiz: { 1: q(4), 2: q(8), 3: q(8) } } }
]
</script>

<style scoped>
.apercu-quiz {
  min-height: 100vh;
  padding: 24px 16px 48px;
  background: var(--es-bg);
}

.apercu-notes {
  display: grid;
  gap: 20px;
  max-width: 420px;
  margin: 0 auto;
}
</style>
