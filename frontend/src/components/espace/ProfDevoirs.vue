<template>
  <section class="es-card pd" aria-labelledby="pd-titre">
    <div class="pd-head">
      <h2 id="pd-titre" class="pd-titre">Exercices donnés à {{ prenom }}</h2>
      <span v-if="devoirs.length" class="pd-compte">{{ pluriel(faits, 'fait') }} sur {{ devoirs.length }}</span>
      <span class="pd-action"><slot /></span>
    </div>

    <div v-if="loading" class="es-skeleton" style="height: 64px"></div>
    <p v-else-if="!devoirs.length" class="pd-vide">
      Aucun exercice donné pour l’instant.
    </p>
    <ul v-else class="pd-liste">
      <li v-for="d in devoirs" :key="d.exercice_id" :class="{ 'is-fait': d.fait }">
        <span class="pd-check" aria-hidden="true"><CheckIcon v-if="d.fait" /></span>
        <span class="pd-texte">
          <button type="button" class="pd-lien" :title="`Voir l’énoncé et le corrigé`" @click="emit('voir', d.exercice_id)">{{ titreCourt(d.titre) }}</button>
          <span>{{ d.notion }} · {{ d.fait ? `fait ${depuis(d.fait_le)}` : `donné ${depuis(d.donne_le)}, pas encore fait` }}</span>
        </span>
        <button v-if="!d.fait" type="button" class="pd-retirer" :disabled="enCours === d.exercice_id" @click="retirer(d)">Retirer</button>
      </li>
    </ul>
    <p v-if="erreur" class="pd-erreur" role="alert">L’exercice n’a pas pu être retiré. Réessayez dans un instant.</p>
  </section>
</template>

<script setup>
import { computed, onMounted, ref, watch } from 'vue'
import { CheckIcon } from '@heroicons/vue/24/outline'
import { getDevoirsEleve, retirerExerciceAFaire } from '@/api/professeur'
import { depuis, pluriel } from '@/utils/espaceFormat'

// Tableau de bord d'un élève (professeur) : ce qui lui a été donné à faire,
// ce qui est fait, et le retrait d'un exercice donné par erreur.
const props = defineProps({
  eleveId: { type: [String, Number], required: true },
  prenom: { type: String, default: 'l’élève' },
  // Change quand la liste doit être relue (envoi, correction d'un statut).
  version: { type: Number, default: 0 }
})
const emit = defineEmits(['retire', 'voir'])

const loading = ref(true)
const devoirs = ref([])
const enCours = ref(null)
const erreur = ref(false)
const faits = computed(() => devoirs.value.filter((d) => d.fait).length)

const titreCourt = (titre = '') => String(titre || '').replace(/^(Découverte|Entraînement|Problème|Approfondissement|Synthèse|Bilan|Type concours|Type brevet|Type bac|Type examen|DS)\s*[-–]\s*/i, '')

async function charger() {
  try {
    const res = await getDevoirsEleve(props.eleveId)
    devoirs.value = res?.data?.data?.devoirs || []
  } catch {
    // Bloc d'information : la page reste utilisable sans lui.
  } finally {
    loading.value = false
  }
}

async function retirer(d) {
  if (enCours.value) return
  enCours.value = d.exercice_id
  erreur.value = false
  try {
    await retirerExerciceAFaire(props.eleveId, d.exercice_id)
    devoirs.value = devoirs.value.filter((x) => x.exercice_id !== d.exercice_id)
    emit('retire')
  } catch {
    erreur.value = true
  } finally {
    enCours.value = null
  }
}

watch(() => props.version, charger)
onMounted(charger)
</script>

<style scoped>
.pd {
  padding: 20px 22px;
}

.pd-head {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px 12px;
  margin-bottom: 10px;
}

.pd-action {
  margin-left: auto;
}

.pd-action:empty {
  display: none;
}

.es .pd-titre {
  margin: 0;
  font-size: 17px;
  font-weight: 700;
  color: var(--es-ink);
}

.pd-compte {
  padding: 3px 12px;
  border-radius: 999px;
  background: var(--es-navy-50);
  font-size: 13px;
  font-weight: 700;
  color: var(--es-navy);
}

.pd-vide {
  margin: 0 !important;
  font-size: 14px;
  color: var(--es-muted);
}

.pd-liste {
  margin: 0;
  padding: 0;
  list-style: none;
}

.pd-liste li {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 0;
}

.pd-liste li + li {
  border-top: 1px solid var(--es-line);
}

.pd-check {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 22px;
  height: 22px;
  flex-shrink: 0;
  border: 2px solid var(--es-line-strong);
  border-radius: 7px;
  color: #fff;
}

.pd-check svg {
  width: 14px;
  height: 14px;
  stroke-width: 3;
}

.is-fait .pd-check {
  border-color: var(--es-green);
  background: var(--es-green);
}

.pd-texte {
  display: flex;
  flex: 1;
  flex-direction: column;
  align-items: flex-start;
  gap: 2px;
  min-width: 0;
}

.pd-lien {
  padding: 0;
  border: 0;
  background: none;
  font: 600 14px var(--es-font);
  text-align: left;
  color: var(--es-ink);
  cursor: pointer;
}

.pd-lien:hover {
  color: var(--es-navy);
  text-decoration: underline;
}

.pd-texte > span {
  font-size: 12px;
  color: var(--es-muted);
}

.is-fait .pd-texte > span {
  font-weight: 600;
  color: var(--es-green-700);
}

.pd-retirer {
  flex-shrink: 0;
  min-height: 36px;
  padding: 0 10px;
  border: 0;
  border-radius: 9px;
  background: none;
  font: 600 13px var(--es-font);
  color: var(--es-red-700);
  cursor: pointer;
}

.pd-retirer:hover {
  background: var(--es-bg);
}

.pd-retirer:disabled {
  cursor: progress;
  opacity: 0.6;
}

.pd-erreur {
  margin: 8px 0 0 !important;
  font-size: 13px;
  font-weight: 600;
  color: var(--es-red-700);
}
</style>
