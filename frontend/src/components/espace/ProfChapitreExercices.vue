<template>
  <div class="pc">
    <div class="pc-head">
      <span>{{ exercices.length ? pluriel(exercices.length, 'exercice') : '' }}</span>
      <router-link :to="chapitreLink(notionId)" target="_blank" class="es-link">
        Ouvrir le cours du chapitre
        <ArrowTopRightOnSquareIcon aria-hidden="true" />
      </router-link>
    </div>

    <div v-if="loading" class="es-skeleton" style="height: 120px"></div>
    <p v-else-if="erreur" class="pc-msg pc-msg--error" role="alert">Impossible de charger les exercices de ce chapitre.</p>
    <p v-else-if="!exercices.length" class="pc-msg">Aucun exercice publié dans ce chapitre.</p>

    <ul v-else class="pc-list">
      <li v-for="ex in exercices" :key="ex.id" :class="{ 'is-choisi': estChoisi(ex.id) }">
        <span :class="['pc-num', `pc-num--${ex.status || 'todo'}`]" aria-hidden="true">{{ ex.numero }}</span>
        <span class="pc-titre">
          <button type="button" class="pc-titre__lien" title="Voir l’énoncé et le corrigé" @click="emit('voir', ex.id)">{{ titreCourt(ex.titre) }}</button>
          <span>
            {{ ex.status ? `Mis à jour ${depuis(ex.quand)}` : 'Pas encore fait' }}
            <template v-if="ex.a_faire">
              ·
              <span v-if="ex.a_faire.fait" class="pc-donne pc-donne--fait">donné {{ depuis(ex.a_faire.donne_le) }}, fait</span>
              <span v-else class="pc-donne">
                donné à faire {{ depuis(ex.a_faire.donne_le) }}
                <button type="button" class="pc-donne__retirer" :disabled="enCours === ex.id" @click="retirer(ex)">Retirer</button>
              </span>
            </template>
          </span>
        </span>
        <button type="button" class="pc-voir" :aria-label="`Voir l’énoncé et le corrigé de l’exercice ${ex.numero}`" @click="emit('voir', ex.id)">
          <EyeIcon aria-hidden="true" />
          Voir
        </button>
        <button
          type="button"
          :class="['pc-afaire', { 'is-on': estChoisi(ex.id) }]"
          :aria-pressed="estChoisi(ex.id)"
          :aria-label="`Donner l’exercice ${ex.numero} à faire`"
          @click="emit('choisir', { id: ex.id, titre: titreCourt(ex.titre), numero: ex.numero })"
        >
          <component :is="estChoisi(ex.id) ? CheckIcon : PlusIcon" aria-hidden="true" />
          À faire
        </button>
        <span class="pc-choix" role="group" :aria-label="`Statut de l’exercice ${ex.numero}`">
          <button
            v-for="c in CHOIX"
            :key="c.cle"
            type="button"
            :class="['pc-btn', `pc-btn--${c.cle}`, { 'is-active': (ex.status || 'todo') === c.cle }]"
            :aria-pressed="(ex.status || 'todo') === c.cle"
            :disabled="enCours === ex.id"
            @click="changer(ex, c.valeur)"
          >
            {{ c.label }}
          </button>
        </span>
      </li>
    </ul>
    <p v-if="erreurStatut" class="pc-msg pc-msg--error" role="alert">La modification n’a pas pu être enregistrée. Vérifiez votre connexion puis réessayez.</p>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { ArrowTopRightOnSquareIcon, CheckIcon, EyeIcon, PlusIcon } from '@heroicons/vue/24/outline'
import { getChapitreEleve, retirerExerciceAFaire, setStatutEleve } from '@/api/professeur'
import { chapitreLink } from '@/config/espace'
import { depuis, pluriel } from '@/utils/espaceFormat'

// Exercices d'un chapitre pour un élève : le professeur fixe le statut de
// chacun et choisit ceux à donner à faire (l'envoi se fait dans la page).
const props = defineProps({
  eleveId: { type: [String, Number], required: true },
  notionId: { type: [String, Number], required: true },
  // Ids des exercices choisis pour le prochain envoi.
  choisis: { type: Array, default: () => [] }
})
const emit = defineEmits(['change', 'choisir', 'voir'])

const CHOIX = [
  { cle: 'acquired', valeur: 'acquired', label: 'Acquis' },
  { cle: 'not_acquired', valeur: 'not_acquired', label: 'À revoir' },
  { cle: 'todo', valeur: null, label: 'Non fait' }
]

const loading = ref(true)
const erreur = ref(false)
const erreurStatut = ref(false)
const exercices = ref([])
const enCours = ref(null)

const estChoisi = (id) => props.choisis.includes(id)
const titreCourt = (titre = '') => String(titre || '').replace(/^(Découverte|Entraînement|Problème|Approfondissement|Synthèse|Bilan|Type concours|Type brevet|Type bac|Type examen|DS)\s*[-–]\s*/i, '')

// Le statut affiché est toujours celui enregistré : on ne change l'écran
// qu'après la réponse du serveur.
async function changer(ex, valeur) {
  if ((ex.status || null) === valeur || enCours.value) return
  enCours.value = ex.id
  erreurStatut.value = false
  try {
    await setStatutEleve(props.eleveId, ex.id, valeur)
    ex.status = valeur
    ex.quand = valeur ? new Date().toISOString() : null
    if (ex.a_faire) ex.a_faire.fait = Boolean(valeur)
    emit('change')
  } catch {
    erreurStatut.value = true
  } finally {
    enCours.value = null
  }
}

// Retire un exercice déjà donné de la liste « à faire » de l'élève.
async function retirer(ex) {
  if (enCours.value) return
  enCours.value = ex.id
  erreurStatut.value = false
  try {
    await retirerExerciceAFaire(props.eleveId, ex.id)
    ex.a_faire = null
    emit('change')
  } catch {
    erreurStatut.value = true
  } finally {
    enCours.value = null
  }
}

async function charger() {
  try {
    const res = await getChapitreEleve(props.eleveId, props.notionId)
    exercices.value = res?.data?.data?.exercices || []
    erreur.value = false
  } catch {
    erreur.value = true
  } finally {
    loading.value = false
  }
}

defineExpose({ recharger: charger })
onMounted(charger)
</script>

<style scoped>
.pc {
  margin-top: 12px;
  padding: 6px 14px;
  border: 1px solid var(--es-line);
  border-radius: 12px;
  background: var(--es-bg);
}

.pc-head {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 6px 16px;
  padding: 8px 0 10px;
  border-bottom: 1px solid var(--es-line);
  font-size: 13px;
  color: var(--es-muted);
}

.pc-head a {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 14px;
}

.pc-head svg {
  width: 15px;
  height: 15px;
}

.pc-list {
  margin: 0;
  padding: 0;
  list-style: none;
}

.pc-list li {
  display: flex;
  align-items: center;
  gap: 12px;
  margin: 0 -8px;
  padding: 10px 8px;
  border-radius: 10px;
}

.pc-list li + li {
  border-top: 1px solid var(--es-line);
}

.pc-list li.is-choisi {
  background: var(--es-navy-50);
}

.pc-num {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 32px;
  height: 32px;
  flex-shrink: 0;
  border: 1px solid var(--es-line-strong);
  border-radius: 9px;
  background: #fff;
  font-size: 13px;
  font-weight: 700;
  color: var(--es-ink-soft);
}

.pc-num--acquired {
  border-color: var(--es-green);
  background: var(--es-green);
  color: #fff;
}

.pc-num--not_acquired {
  border-color: var(--es-orange);
  background: var(--es-orange-50);
  color: var(--es-orange-700);
}

.pc-titre {
  display: flex;
  flex: 1;
  flex-direction: column;
  gap: 2px;
  min-width: 0;
}

.pc-titre__lien {
  align-self: flex-start;
  padding: 0;
  border: 0;
  background: none;
  font: 600 14px var(--es-font);
  text-align: left;
  color: var(--es-ink);
  cursor: pointer;
}

.pc-voir {
  display: inline-flex;
  align-items: center;
  flex-shrink: 0;
  gap: 5px;
  min-height: 40px;
  padding: 0 12px;
  border: 1px solid var(--es-line-strong);
  border-radius: 10px;
  background: #fff;
  font: 600 13px var(--es-font);
  color: var(--es-navy);
  cursor: pointer;
  white-space: nowrap;
}

.pc-voir svg {
  width: 16px;
  height: 16px;
}

.pc-voir:hover {
  border-color: var(--es-navy);
  background: var(--es-navy-50);
}

.pc-titre__lien:hover {
  color: var(--es-navy);
  text-decoration: underline;
}

.pc-titre > span {
  font-size: 12px;
  color: var(--es-muted);
}

.pc-donne {
  font-weight: 600;
  color: var(--es-navy);
}

.pc-donne--fait {
  color: var(--es-green-700);
}

.pc-donne__retirer {
  margin-left: 4px;
  padding: 0;
  border: 0;
  background: none;
  font: 600 12px var(--es-font);
  color: var(--es-red-700);
  text-decoration: underline;
  cursor: pointer;
}

.pc-afaire {
  display: inline-flex;
  align-items: center;
  flex-shrink: 0;
  gap: 5px;
  min-height: 40px;
  padding: 0 12px;
  border: 1.5px dashed var(--es-line-strong);
  border-radius: 10px;
  background: #fff;
  font: 600 13px var(--es-font);
  color: var(--es-ink-soft);
  cursor: pointer;
  white-space: nowrap;
}

.pc-afaire svg {
  width: 15px;
  height: 15px;
}

.pc-afaire:hover {
  border-color: var(--es-navy);
  color: var(--es-navy);
}

.pc-afaire.is-on {
  border-style: solid;
  border-color: var(--es-navy);
  background: var(--es-navy);
  color: #fff;
}

.pc-afaire:focus-visible,
.pc-voir:focus-visible,
.pc-titre__lien:focus-visible,
.pc-btn:focus-visible {
  outline: 2px solid var(--es-navy);
  outline-offset: 2px;
}

.pc-choix {
  display: inline-flex;
  flex-shrink: 0;
  gap: 2px;
  padding: 3px;
  border-radius: 10px;
  background: #e9edf5;
}

.pc-btn {
  min-height: 34px;
  padding: 0 12px;
  border: 0;
  border-radius: 8px;
  background: transparent;
  font: 600 13px var(--es-font);
  color: var(--es-ink-soft);
  cursor: pointer;
  white-space: nowrap;
}

.pc-btn:disabled {
  cursor: progress;
  opacity: 0.6;
}

.pc-btn.is-active {
  background: #fff;
  color: var(--es-ink);
  box-shadow: 0 1px 3px rgba(16, 24, 40, 0.12);
}

.pc-btn--acquired.is-active {
  background: var(--es-green);
  color: #fff;
}

.pc-btn--not_acquired.is-active {
  background: var(--es-orange);
  color: #fff;
}

.pc-msg {
  margin: 8px 0 !important;
  font-size: 14px;
  color: var(--es-muted);
}

.pc-msg--error {
  font-weight: 600;
  color: var(--es-red-700);
}

@media (max-width: 860px) {
  .pc-list li {
    flex-wrap: wrap;
  }

  .pc-titre {
    flex-basis: calc(100% - 44px);
  }

  /* Téléphone : « Voir » et « À faire » côte à côte, le statut sur sa ligne. */
  .pc-afaire,
  .pc-voir {
    flex: 1;
    justify-content: center;
    min-height: 42px;
  }

  .pc-choix {
    display: grid;
    flex-basis: 100%;
    grid-template-columns: repeat(3, minmax(0, 1fr));
  }

  .pc-btn {
    min-height: 36px;
    padding: 0 4px;
  }
}
</style>
