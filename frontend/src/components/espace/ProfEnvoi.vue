<template>
  <div v-if="etat.choisis.length || etat.ok" class="pe" role="region" aria-label="Exercices à donner">
    <p v-if="etat.ok && !etat.choisis.length" class="pe-ok" role="status">
      <CheckBadgeIcon aria-hidden="true" />
      {{ etat.ok }}
    </p>
    <template v-else>
      <div class="pe-top">
        <strong>{{ pluriel(etat.choisis.length, 'exercice choisi', 'exercices choisis') }} pour {{ prenom }}</strong>
        <button type="button" class="pe-vider" :disabled="etat.envoi" @click="vider">Tout retirer</button>
      </div>
      <ul class="pe-liste">
        <li v-for="c in etat.choisis" :key="c.id">
          {{ c.titre }}
          <button type="button" :aria-label="`Retirer ${c.titre}`" :disabled="etat.envoi" @click="basculer(c)"><XMarkIcon aria-hidden="true" /></button>
        </li>
      </ul>
      <div class="pe-bas">
        <label class="es-sr-only" :for="idChamp">Message pour l’élève (facultatif)</label>
        <input :id="idChamp" v-model.trim="etat.message" type="text" maxlength="300" placeholder="Un mot pour l’élève (facultatif) : « Pour jeudi »" :disabled="etat.envoi" @keydown.enter="lancer" />
        <button type="button" class="es-btn es-btn--green" :disabled="etat.envoi" @click="lancer">
          <PaperAirplaneIcon aria-hidden="true" />
          {{ etat.envoi ? 'Envoi…' : `Envoyer à ${prenom}` }}
        </button>
      </div>
      <p v-if="etat.erreur" class="pe-erreur" role="alert">{{ etat.erreur }}</p>
      <p v-else class="pe-note">{{ prenom }} reçoit une notification sur le site et un e-mail, et retrouve ces exercices sur son accueil.</p>
    </template>
  </div>
</template>

<script setup>
import { CheckBadgeIcon, PaperAirplaneIcon, XMarkIcon } from '@heroicons/vue/24/outline'
import { useChoixExercices } from '@/composables/useChoixExercices'
import { pluriel } from '@/utils/espaceFormat'

// Barre d'envoi du professeur : les exercices choisis, un mot facultatif, le
// bouton « Envoyer ». Reste visible en bas de l'écran pendant le choix.
const props = defineProps({
  eleveId: { type: [String, Number], required: true },
  prenom: { type: String, default: 'l’élève' }
})
const emit = defineEmits(['envoye'])

const idChamp = `pe-msg-${props.eleveId}`
const { etat, basculer, vider, envoyer } = useChoixExercices(props.eleveId)

async function lancer() {
  if (await envoyer(props.prenom)) emit('envoye')
}
</script>

<style scoped>
.pe {
  position: sticky;
  bottom: 16px;
  z-index: 20;
  margin-top: 20px;
  padding: 16px 18px;
  border: 1px solid var(--es-navy-100);
  border-radius: 16px;
  background: #fff;
  box-shadow: var(--es-shadow-lg);
}

.pe-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}

.pe-top strong {
  font-size: 16px;
}

.pe-vider {
  padding: 0;
  border: 0;
  background: none;
  font: 600 13px var(--es-font);
  color: var(--es-muted);
  text-decoration: underline;
  white-space: nowrap;
  cursor: pointer;
}

.pe-liste {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  max-height: 84px;
  margin: 10px 0 12px;
  padding: 0;
  overflow-y: auto;
  list-style: none;
}

.pe-liste li {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 4px 4px 4px 10px;
  border-radius: 999px;
  background: var(--es-navy-50);
  font-size: 13px;
  font-weight: 600;
  color: var(--es-navy);
}

.pe-liste button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 22px;
  height: 22px;
  border: 0;
  border-radius: 50%;
  background: transparent;
  color: var(--es-navy);
  cursor: pointer;
}

.pe-liste button:hover {
  background: var(--es-navy-100);
}

.pe-liste svg {
  width: 14px;
  height: 14px;
}

.pe-bas {
  display: flex;
  gap: 10px;
}

.pe-bas input {
  flex: 1;
  min-width: 0;
  min-height: 46px;
  padding: 0 14px;
  border: 1px solid var(--es-line-strong);
  border-radius: 12px;
  background: #fff;
  font: 500 15px var(--es-font) !important;
  color: var(--es-ink);
}

.pe-bas input:focus-visible {
  outline: 2px solid var(--es-navy);
  outline-offset: 1px;
}

.pe-note,
.pe-erreur {
  margin: 10px 0 0 !important;
  font-size: 13px;
  color: var(--es-muted);
}

.pe-erreur {
  font-weight: 600;
  color: var(--es-red-700);
}

.pe-ok {
  display: flex;
  align-items: center;
  gap: 10px;
  margin: 0 !important;
  font-size: 15px;
  font-weight: 600;
  color: var(--es-green-700);
}

.pe-ok svg {
  width: 22px;
  height: 22px;
  flex-shrink: 0;
}

@media (max-width: 760px) {
  .pe {
    bottom: 76px;
    padding: 14px;
  }

  .pe-bas {
    flex-direction: column;
  }

  /* Téléphone : barre compacte (compteur, message, bouton). */
  .pe-liste,
  .pe-note {
    display: none;
  }

  .pe-top {
    margin-bottom: 10px;
  }
}
</style>
