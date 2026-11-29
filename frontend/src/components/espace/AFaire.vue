<template>
  <section v-if="devoirs.length" id="a-faire" class="es-card af" aria-labelledby="af-titre">
    <header class="af-head">
      <span class="af-head__icon" aria-hidden="true"><ClipboardDocumentCheckIcon /></span>
      <div>
        <h2 id="af-titre" class="es-h2">À faire</h2>
        <p>
          <template v-if="restants">{{ professeur ? `${professeur} t’a donné` : 'Ton professeur t’a donné' }} {{ pluriel(restants, 'exercice') }} à faire.</template>
          <template v-else>Tout est fait, bravo&nbsp;! Ton professeur verra ton travail.</template>
        </p>
      </div>
      <span v-if="devoirs.length > 1" class="af-head__count">{{ devoirs.length - restants }} / {{ devoirs.length }}</span>
    </header>

    <p v-if="message" class="af-message">« {{ message }} »</p>

    <ul class="af-list">
      <li v-for="d in devoirs" :key="d.exercice_id" :class="{ 'is-fait': d.fait }">
        <span class="af-check" aria-hidden="true"><CheckIcon v-if="d.fait" /></span>
        <span class="af-text">
          <strong>{{ titreCourt(d.titre) }}</strong>
          <span>{{ d.notion }} · {{ d.fait ? 'fait' : `donné ${depuis(d.donne_le)}` }}</span>
        </span>
        <router-link :to="chapitreLink(d.notion_id, 'exercices', d.exercice_id)" :class="['es-btn', 'es-btn--sm', d.fait ? 'es-btn--ghost' : '']">
          {{ d.fait ? 'Revoir' : 'Faire l’exercice' }}
          <ChevronRightIcon aria-hidden="true" />
        </router-link>
      </li>
    </ul>
  </section>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { CheckIcon, ChevronRightIcon, ClipboardDocumentCheckIcon } from '@heroicons/vue/24/outline'
import { getMesDevoirs } from '@/api/progression'
import { chapitreLink } from '@/config/espace'
import { depuis, pluriel } from '@/utils/espaceFormat'

// Accueil de l'élève : les exercices donnés par son professeur. Un exercice
// passe à « fait » dès que l'élève lui donne un statut (acquis ou à revoir).
const devoirs = ref([])
const restants = computed(() => devoirs.value.filter((d) => !d.fait).length)
const enCours = computed(() => devoirs.value.find((d) => !d.fait) || devoirs.value[0] || null)
const professeur = computed(() => enCours.value?.professeur || '')
const message = computed(() => (restants.value ? enCours.value?.message || '' : ''))

const titreCourt = (titre = '') => String(titre || '').replace(/^(Découverte|Entraînement|Problème|Approfondissement|Synthèse|Bilan|Type concours|Type brevet|Type bac|Type examen|DS)\s*[-–]\s*/i, '')

onMounted(async () => {
  try {
    const res = await getMesDevoirs()
    devoirs.value = res?.data?.data?.devoirs || []
  } catch {
    // Bloc facultatif : l'accueil reste complet sans lui.
  }
})
</script>

<style scoped>
.af {
  margin-bottom: 20px;
  padding: 20px 24px;
  border-color: var(--es-navy-100);
  scroll-margin-top: 90px;
}

.af-head {
  display: flex;
  align-items: center;
  gap: 14px;
}

.af-head__icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 44px;
  height: 44px;
  flex-shrink: 0;
  border-radius: 12px;
  background: var(--es-navy);
  color: #fff;
}

.af-head__icon svg {
  width: 22px;
  height: 22px;
}

.af-head > div {
  flex: 1;
  min-width: 0;
}

.af-head p {
  margin: 2px 0 0 !important;
  font-size: 14px;
  color: var(--es-muted);
}

.af-head__count {
  padding: 4px 12px;
  border-radius: 999px;
  background: var(--es-navy-50);
  font-size: 14px;
  font-weight: 700;
  color: var(--es-navy);
  white-space: nowrap;
}

.af-message {
  margin: 14px 0 0 !important;
  padding: 10px 14px;
  border-radius: 12px;
  background: var(--es-navy-50);
  font-size: 15px;
  font-weight: 600;
  color: var(--es-navy);
}

.af-list {
  margin: 10px 0 0;
  padding: 0;
  list-style: none;
}

.af-list li {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 0;
}

.af-list li + li {
  border-top: 1px solid var(--es-line);
}

.af-check {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 24px;
  height: 24px;
  flex-shrink: 0;
  border: 2px solid var(--es-line-strong);
  border-radius: 8px;
  color: #fff;
}

.af-check svg {
  width: 15px;
  height: 15px;
  stroke-width: 3;
}

.is-fait .af-check {
  border-color: var(--es-green);
  background: var(--es-green);
}

.af-text {
  display: flex;
  flex: 1;
  flex-direction: column;
  gap: 2px;
  min-width: 0;
}

.af-text strong {
  font-size: 15px;
}

.af-text span {
  font-size: 13px;
  color: var(--es-muted);
}

.is-fait .af-text strong {
  color: var(--es-muted);
  text-decoration: line-through;
}

@media (max-width: 640px) {
  .af {
    padding: 16px;
  }

  .af-list li {
    flex-wrap: wrap;
  }

  .af-list .es-btn {
    flex-basis: 100%;
    justify-content: center;
    margin-left: 36px;
  }
}
</style>
