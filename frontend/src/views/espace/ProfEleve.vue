<template>
  <EspaceLayout :title="eleve ? eleve.first_name : 'Élève'" prof :back="{ to: '/professeur', label: 'Retour à mes élèves' }">
    <router-link to="/professeur" class="es-link pv-back">
      <ChevronLeftIcon aria-hidden="true" />
      Mes élèves
    </router-link>

    <div v-if="loading" class="es-card pv-card">
      <div class="es-skeleton" style="height: 56px; width: 50%"></div>
      <div class="es-skeleton" style="height: 120px; margin-top: 20px"></div>
    </div>

    <p v-else-if="!eleve" class="es-empty">
      <strong>Suivi indisponible</strong>
      Cet élève est introuvable, ou l’espace professeur n’est pas ouvert sur votre compte.
    </p>

    <template v-else>
      <!-- L'élève et ses chiffres -->
      <header class="es-card pv-head">
        <div class="pv-id">
          <span class="pv-avatar" aria-hidden="true">{{ initiales(eleve.first_name, eleve.last_name) }}</span>
          <div class="pv-id__text">
            <h1 class="es-h1">{{ eleve.first_name }} {{ eleve.last_name }}</h1>
            <p>
              <span v-if="eleve.niveau" class="es-pill es-pill--progress es-pill--plain">{{ eleve.niveau }}</span>
              <span :class="['es-pill', eleve.has_access ? 'es-pill--done' : 'es-pill--review']">{{ eleve.has_access ? 'Abonnement actif' : 'Sans abonnement' }}</span>
              <span>{{ derniere ? `Dernière activité ${depuis(derniere.when)}` : 'Pas encore d’activité' }}</span>
            </p>
          </div>
        </div>
        <dl class="pv-kpis">
          <div><dt>Cette semaine</dt><dd>{{ metrics.weekly_done || 0 }}</dd></div>
          <div><dt>Total faits</dt><dd>{{ metrics.done_total || 0 }}</dd></div>
          <div><dt>Acquis</dt><dd class="pv-ok">{{ metrics.acquired_count || 0 }}</dd></div>
          <div><dt>À revoir</dt><dd class="pv-review">{{ metrics.not_acquired_count || 0 }}</dd></div>
          <div><dt>Réussite</dt><dd>{{ pourcent(metrics.acquired_count, metrics.done_total) }}&nbsp;%</dd></div>
        </dl>
      </header>

      <!-- Ce qui lui a été donné -->
      <ProfDevoirs
        class="pv-bloc"
        :eleve-id="eleveId"
        :prenom="eleve.first_name"
        :version="etat.version"
        @voir="apercu = $event"
        @retire="etat.version += 1"
      >
        <router-link :to="lienChapitres" class="es-btn es-btn--sm">
          <PlusIcon aria-hidden="true" />
          Donner des exercices
        </router-link>
      </ProfDevoirs>

      <div class="pv-grid">
        <ObjectifJour v-if="progression?.assiduite" :assiduite="progression.assiduite" suivi :prenom="eleve?.first_name || ''" />
        <section class="es-card pv-card" aria-labelledby="pv-rev">
          <h2 id="pv-rev" class="pv-title">Points à revoir</h2>
          <ul v-if="aRevoir.length" class="pv-list">
            <li v-for="(item, i) in aRevoir" :key="i">
              <span class="pv-dot pv-dot--review" aria-hidden="true"></span>
              <span>
                <button v-if="item.exercice_id" type="button" class="pv-lien" @click="apercu = item.exercice_id">{{ titreCourt(item.exercice) }}</button>
                <strong v-else>{{ titreCourt(item.exercice) }}</strong>
                <span>{{ item.notion }}</span>
              </span>
            </li>
          </ul>
          <p v-else class="pv-muted">Rien à revoir : tous les exercices faits sont compris.</p>
        </section>

        <section class="es-card pv-card" aria-labelledby="pv-act">
          <h2 id="pv-act" class="pv-title">Activité récente</h2>
          <ul v-if="activites.length" class="pv-list">
            <li v-for="a in activites" :key="a.id">
              <span :class="['pv-dot', a.est_correct ? 'pv-dot--ok' : 'pv-dot--review']" aria-hidden="true"></span>
              <span>
                <button v-if="a.exercice_id" type="button" class="pv-lien" @click="apercu = a.exercice_id">{{ titreCourt(a.exercice_title) }}</button>
                <strong v-else>{{ titreCourt(a.exercice_title) }}</strong>
                <span>{{ a.chapitre_title }} · {{ depuis(a.when) }} · {{ a.est_correct ? 'acquis' : 'à revoir' }}</span>
              </span>
            </li>
          </ul>
          <p v-else class="pv-muted">Pas encore d’exercice fait.</p>
        </section>

        <QuizNotes v-if="avecQuiz" class="pv-wide" :chapitres="chapitres" parent :lien-bulletin="`/professeur/eleve/${$route.params.childId}/bulletin`" />
      </div>

      <ProfEnvoi :eleve-id="eleveId" :prenom="eleve.first_name" />
      <ProfExercice :eleve-id="eleveId" :exercice-id="apercu" :prenom="eleve.first_name" @close="apercu = null" />
    </template>
  </EspaceLayout>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import { ChevronLeftIcon, PlusIcon } from '@heroicons/vue/24/outline'
import EspaceLayout from '@/components/espace/EspaceLayout.vue'
import ProfDevoirs from '@/components/espace/ProfDevoirs.vue'
import ProfEnvoi from '@/components/espace/ProfEnvoi.vue'
import ProfExercice from '@/components/espace/ProfExercice.vue'
import QuizNotes from '@/components/espace/QuizNotes.vue'
import ObjectifJour from '@/components/espace/ObjectifJour.vue'
import { getChildOverview, getChildProgression } from '@/api/progression'
import { useChoixExercices } from '@/composables/useChoixExercices'
import { depuis, initiales, pourcent } from '@/utils/espaceFormat'

// Espace professeur : tableau de bord d'un élève. L'essentiel seulement — où il
// en est, ce qui lui a été donné, ce qu'il doit revoir. Le choix des exercices
// se fait dans « Chapitres ».
const route = useRoute()
const eleveId = route.params.childId
const lienChapitres = `/professeur/eleve/${eleveId}/chapitres`

const loading = ref(true)
const eleve = ref(null)
const metrics = ref({})
const activites = ref([])
const progression = ref(null)
const apercu = ref(null)
const { etat } = useChoixExercices(eleveId)

const derniere = computed(() => activites.value[0] || null)
const chapitres = computed(() => progression.value?.chapitres || [])
const aRevoir = computed(() => progression.value?.a_revoir || [])
const avecQuiz = computed(() => chapitres.value.some((c) => c.quiz))

const titreCourt = (titre = '') => String(titre || '').replace(/^(Découverte|Entraînement|Problème|Approfondissement|Synthèse|Bilan|Type concours|Type brevet|Type bac|Type examen|DS)\s*[-–]\s*/i, '')

onMounted(async () => {
  const [ov, prog] = await Promise.allSettled([getChildOverview(eleveId), getChildProgression(eleveId)])
  const data = ov.status === 'fulfilled' ? ov.value?.data?.data : null
  if (data?.child) {
    eleve.value = data.child
    metrics.value = data.metrics || {}
    activites.value = (data.last_activities || []).slice(0, 6)
  }
  if (prog.status === 'fulfilled') progression.value = prog.value?.data?.data || null
  loading.value = false
})
</script>

<style scoped>
.pv-back {
  margin-bottom: 14px;
}

.pv-head {
  margin-bottom: 20px;
  padding: 24px;
}

.pv-id {
  display: flex;
  align-items: center;
  gap: 16px;
}

.pv-avatar {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 56px;
  height: 56px;
  flex-shrink: 0;
  border-radius: 16px;
  background: var(--es-navy);
  font-size: 19px;
  font-weight: 700;
  color: #fff;
}

.pv-id__text {
  min-width: 0;
}

.pv-id__text p {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  margin: 6px 0 0 !important;
  font-size: 14px;
  color: var(--es-muted);
}

.pv-kpis {
  display: grid;
  grid-template-columns: repeat(5, minmax(0, 1fr));
  margin: 22px 0 0;
  padding-top: 20px;
  border-top: 1px solid var(--es-line);
}

.pv-kpis div {
  padding: 0 18px;
}

.pv-kpis div:first-child {
  padding-left: 0;
}

.pv-kpis div + div {
  border-left: 1px solid var(--es-line);
}

.pv-kpis dt {
  font-size: 13px;
  font-weight: 600;
  color: var(--es-muted);
}

.pv-kpis dd {
  margin: 4px 0 0;
  font-size: 26px;
  font-weight: 700;
  line-height: 1.1;
  color: var(--es-ink);
}

.pv-kpis .pv-ok {
  color: var(--es-green-700);
}

.pv-kpis .pv-review {
  color: var(--es-orange-700);
}

.pv-bloc {
  margin-bottom: 20px;
}

.pv-bloc .es-btn svg {
  width: 16px;
  height: 16px;
}

.pv-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 20px;
}

.pv-wide {
  grid-column: 1 / -1;
}

.pv-card {
  padding: 20px 22px;
}

.es .pv-title {
  margin: 0 0 12px;
  font-size: 17px;
  font-weight: 700;
  color: var(--es-ink);
}

.pv-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin: 0;
  padding: 0;
  list-style: none;
}

.pv-list li {
  display: flex;
  align-items: flex-start;
  gap: 10px;
}

.pv-list li > span:last-child {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 2px;
  min-width: 0;
  font-size: 13px;
  color: var(--es-muted);
}

.pv-list strong,
.pv-lien {
  font-size: 14px;
  font-weight: 600;
  color: var(--es-ink);
}

.pv-lien {
  padding: 0;
  border: 0;
  background: none;
  font-family: var(--es-font);
  text-align: left;
  cursor: pointer;
}

.pv-lien:hover {
  color: var(--es-navy);
  text-decoration: underline;
}

.pv-dot {
  width: 9px;
  height: 9px;
  flex-shrink: 0;
  margin-top: 6px;
  border-radius: 50%;
}

.pv-dot--ok {
  background: var(--es-green);
}

.pv-dot--review {
  background: var(--es-orange);
}

.pv-muted {
  margin: 0 !important;
  font-size: 14px;
  color: var(--es-muted);
}

@media (max-width: 760px) {
  .pv-head {
    padding: 18px 16px;
  }

  .pv-kpis {
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 16px 0;
  }

  .pv-kpis div {
    padding: 0 12px;
  }

  .pv-kpis div:nth-child(4) {
    padding-left: 0;
    border-left: 0;
  }

  .pv-kpis dt {
    font-size: 12px;
    white-space: nowrap;
  }

  .pv-kpis dd {
    font-size: 22px;
  }

  .pv-grid {
    grid-template-columns: 1fr;
  }
}
</style>
