<template>
  <Modal
    :is-open="isOpen"
    :title="eleve ? 'Modifier l’élève' : 'Nouvel élève'"
    subtitle="Rempli une fois, réutilisé à chaque cours."
    :icon="eleve ? PencilSquareIcon : UserPlusIcon"
    :can-close="!envoi"
    size="small"
    @close="emit('close')"
  >
    <form id="mep-form" class="mep" @submit.prevent="enregistrer">
      <div class="om-field">
        <label class="om-label" for="mep-nom">Prénom et nom de l’élève</label>
        <input id="mep-nom" v-model="form.nom" class="om-input" type="text" maxlength="120" autocomplete="off" placeholder="Prénom Nom" required />
      </div>
      <div class="om-field">
        <label class="om-label" for="mep-email">E-mail du payeur</label>
        <input id="mep-email" v-model="form.email" class="om-input" type="email" maxlength="254" autocomplete="off" placeholder="parent@exemple.fr" required />
        <span class="mep-aide">Le parent (ou l’élève) qui reçoit le bilan et le lien de paiement.</span>
      </div>
      <div class="om-field">
        <label class="om-label" for="mep-tarif">Tarif horaire</label>
        <div class="mep-tarif">
          <input id="mep-tarif" v-model="form.tarif" class="om-input" type="text" inputmode="decimal" autocomplete="off" placeholder="30" required />
          <span aria-hidden="true">€ / h</span>
        </div>
      </div>
      <p v-if="erreur" class="om-alert om-alert--error" role="alert">{{ erreur }}</p>
    </form>
    <template #footer>
      <button type="button" class="om-btn om-btn--ghost" :disabled="envoi" @click="emit('close')">Annuler</button>
      <button type="submit" form="mep-form" class="om-btn om-btn--primary" :disabled="envoi">
        {{ envoi ? 'Enregistrement…' : eleve ? 'Enregistrer' : 'Ajouter l’élève' }}
      </button>
    </template>
  </Modal>
</template>

<script setup>
import { reactive, ref, watch } from 'vue'
import { PencilSquareIcon, UserPlusIcon } from '@heroicons/vue/24/outline'
import Modal from '@/components/common/Modal.vue'
import { ajouterEleveParticulier, modifierEleveParticulier } from '@/api/coursParticuliers'

const props = defineProps({
  isOpen: { type: Boolean, default: false },
  // Élève à modifier ; vide = nouvel élève.
  eleve: { type: Object, default: null }
})
const emit = defineEmits(['close', 'enregistre'])

const form = reactive({ nom: '', email: '', tarif: '' })
const envoi = ref(false)
const erreur = ref('')

watch(() => props.isOpen, (ouvert) => {
  if (!ouvert) return
  erreur.value = ''
  form.nom = props.eleve?.nom || ''
  form.email = props.eleve?.email || ''
  form.tarif = props.eleve ? String(props.eleve.tarif_horaire).replace('.', ',') : ''
})

async function enregistrer() {
  envoi.value = true
  erreur.value = ''
  const donnees = { nom: form.nom.trim(), email: form.email.trim(), tarif_horaire: form.tarif.trim() }
  try {
    const res = props.eleve
      ? await modifierEleveParticulier(props.eleve.id, donnees)
      : await ajouterEleveParticulier(donnees)
    emit('enregistre', res.data.eleve)
    emit('close')
  } catch (e) {
    erreur.value = e?.response?.data?.error || 'Enregistrement impossible. Vérifiez votre connexion puis réessayez.'
  } finally {
    envoi.value = false
  }
}
</script>

<style scoped>
.mep {
  display: grid;
  gap: 16px;
}

.mep-aide {
  font-size: 13px;
  color: var(--om-muted, #6b7591);
}

.mep-tarif {
  position: relative;
}

.mep-tarif .om-input {
  padding-right: 64px;
}

.mep-tarif span {
  position: absolute;
  top: 50%;
  right: 16px;
  transform: translateY(-50%);
  font-size: 14px;
  font-weight: 600;
  color: var(--om-muted, #6b7591);
  pointer-events: none;
}
</style>
