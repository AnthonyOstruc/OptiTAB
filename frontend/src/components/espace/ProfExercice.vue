<template>
  <Modal
    :is-open="Boolean(exerciceId)"
    :eyebrow="exercice?.notion_titre || 'Exercice'"
    :title="exercice ? titreCourt(exercice.titre) : 'Exercice'"
    size="large"
    content-class="px-panel"
    @close="emit('close')"
  >
    <div v-if="loading" class="es-skeleton" style="height: 260px"></div>
    <p v-else-if="!exercice" class="px-erreur" role="alert">Impossible d’afficher cet exercice. Vérifiez votre connexion puis réessayez.</p>
    <ExerciceQCM
      v-else
      :key="exercice.id"
      class="px-exo"
      :eid="exercice.id"
      titre=""
      :instruction="exercice.instruction || exercice.contenu || exercice.question || ''"
      :solution="exercice.solution || exercice.reponse_correcte || ''"
      :etapes="exercice.etapes || ''"
      :preview-images="exercice.images || []"
      :difficulty="exercice.difficulty || 'medium'"
      readonly
    />
    <template #footer>
      <button type="button" class="om-btn om-btn--ghost" @click="emit('close')">Fermer</button>
      <button v-if="exercice" type="button" :class="['om-btn', choisi ? 'om-btn--ghost' : 'om-btn--primary']" @click="basculerChoix">
        <component :is="choisi ? CheckIcon : PlusIcon" class="px-ico" aria-hidden="true" />
        {{ choisi ? 'Choisi — retirer du choix' : `Donner à ${prenom}` }}
      </button>
    </template>
  </Modal>
</template>

<script setup>
import { computed, ref, watch } from 'vue'
import { CheckIcon, PlusIcon } from '@heroicons/vue/24/outline'
import Modal from '@/components/common/Modal.vue'
import ExerciceQCM from '@/components/UI/ExerciceQCM.vue'
import { getExerciceProf } from '@/api/professeur'
import { useChoixExercices } from '@/composables/useChoixExercices'

// Professeur : l'énoncé et le corrigé d'un exercice, tels que l'élève les voit,
// pour les lire avant de le donner à faire.
const props = defineProps({
  eleveId: { type: [String, Number], required: true },
  // Exercice à afficher ; null = fenêtre fermée.
  exerciceId: { type: [String, Number], default: null },
  prenom: { type: String, default: 'l’élève' }
})
const emit = defineEmits(['close'])

const { ids, basculer } = useChoixExercices(props.eleveId)
const loading = ref(false)
const exercice = ref(null)
const choisi = computed(() => Boolean(exercice.value) && ids.value.includes(exercice.value.id))

const titreCourt = (titre = '') => String(titre || '').replace(/^(Découverte|Entraînement|Problème|Approfondissement|Synthèse|Bilan|Type concours|Type brevet|Type bac|Type examen|DS)\s*[-–]\s*/i, '')

function basculerChoix() {
  basculer({ id: exercice.value.id, titre: titreCourt(exercice.value.titre) })
  if (choisi.value) emit('close')
}

watch(() => props.exerciceId, async (id) => {
  if (!id) return
  loading.value = true
  exercice.value = null
  try {
    const res = await getExerciceProf(id)
    if (props.exerciceId === id) exercice.value = res?.data?.data || null
  } catch {
    exercice.value = null
  } finally {
    if (props.exerciceId === id) loading.value = false
  }
}, { immediate: true })
</script>

<style scoped>
.px-erreur {
  margin: 0 !important;
  font-size: 15px;
  font-weight: 600;
  color: var(--es-red-700, #b42318);
}

.px-ico {
  width: 17px;
  height: 17px;
  margin-right: 6px;
  vertical-align: -3px;
}

/* L'exercice remplit la fenêtre : pas de second cadre ni de titre en double. */
.px-exo {
  margin: 0;
  border: 1px solid #e3e7ef;
  box-shadow: none;
}
</style>
