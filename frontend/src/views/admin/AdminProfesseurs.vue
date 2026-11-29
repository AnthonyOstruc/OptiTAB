<template>
  <div class="apf">
    <header class="es-page-head">
      <div>
        <p class="apf__eyebrow">Administration</p>
        <h1 class="es-h1">Professeurs</h1>
        <p class="es-sub">Les personnes qui peuvent suivre les élèves et corriger leurs exercices (acquis, à revoir).</p>
      </div>
      <router-link to="/professeur" class="es-btn es-btn--ghost es-btn--sm">
        <UsersIcon aria-hidden="true" />
        Suivi des élèves
      </router-link>
    </header>

    <section class="es-card apf-card" aria-labelledby="apf-add">
      <h2 id="apf-add" class="es-h2">Ouvrir l’espace professeur</h2>
      <p class="apf-hint">Indiquez l’adresse e-mail du compte OptiTAB de la personne. Elle voit aussitôt le bouton « Professeur » et la liste des élèves.</p>
      <form class="apf-form" @submit.prevent="ajouter">
        <label class="es-sr-only" for="apf-email">E-mail du professeur</label>
        <input id="apf-email" v-model.trim="email" type="email" placeholder="email.professeur@exemple.fr" autocomplete="off" required />
        <button type="submit" class="es-btn" :disabled="envoi">{{ envoi ? 'Ajout…' : 'Donner l’accès' }}</button>
      </form>
      <p v-if="message" :class="['apf-msg', { 'is-error': erreur }]" role="status">{{ message }}</p>
    </section>

    <section class="es-card apf-card" aria-labelledby="apf-list">
      <h2 id="apf-list" class="es-h2">Qui a l’espace professeur</h2>
      <div v-if="loading" class="es-skeleton" style="height: 96px; margin-top: 14px"></div>
      <ul v-else class="apf-list">
        <li v-for="a in administrateurs" :key="`a-${a.user_id}`">
          <span class="apf-avatar" aria-hidden="true">{{ initiales(a.first_name, a.last_name) }}</span>
          <span class="apf-id"><strong>{{ a.first_name }} {{ a.last_name }}</strong><span>{{ a.email }}</span></span>
          <span class="es-pill es-pill--progress es-pill--plain">Administrateur</span>
        </li>
        <li v-for="p in professeurs" :key="`p-${p.user_id}`">
          <span class="apf-avatar apf-avatar--prof" aria-hidden="true">{{ initiales(p.first_name, p.last_name) }}</span>
          <span class="apf-id"><strong>{{ p.first_name }} {{ p.last_name }}</strong><span>{{ p.email }} · depuis {{ depuis(p.depuis) }}</span></span>
          <button type="button" class="es-btn es-btn--sm es-btn--ghost" :disabled="retrait === p.user_id" @click="aRetirer = p">Retirer l’accès</button>
        </li>
      </ul>
      <p v-if="!loading && !professeurs.length" class="apf-hint">Pour l’instant, seuls les administrateurs ont l’espace professeur.</p>
    </section>

    <Modal
      :is-open="Boolean(aRetirer)"
      :title="`Retirer l’accès de ${aRetirer?.first_name || 'ce professeur'} ?`"
      subtitle="Son compte reste actif, mais il ne verra plus les élèves. Vous pourrez lui redonner l’accès plus tard."
      :icon="UserMinusIcon"
      :can-close="!retrait"
      size="small"
      @close="aRetirer = null"
    >
      <template #footer>
        <button type="button" class="om-btn om-btn--ghost" :disabled="Boolean(retrait)" @click="aRetirer = null">Annuler</button>
        <button type="button" class="om-btn om-btn--danger" :disabled="Boolean(retrait)" @click="retirer">
          {{ retrait ? 'Retrait…' : 'Retirer l’accès' }}
        </button>
      </template>
    </Modal>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { UserMinusIcon, UsersIcon } from '@heroicons/vue/24/outline'
import Modal from '@/components/common/Modal.vue'
import { getAccesProfesseurs, ouvrirAccesProfesseur, retirerAccesProfesseur } from '@/api/professeur'
import { depuis, initiales } from '@/utils/espaceFormat'

const loading = ref(true)
const professeurs = ref([])
const administrateurs = ref([])
const email = ref('')
const envoi = ref(false)
const message = ref('')
const erreur = ref(false)
const aRetirer = ref(null)
const retrait = ref(null)

async function charger() {
  try {
    const res = await getAccesProfesseurs()
    professeurs.value = res?.data?.data?.professeurs || []
    administrateurs.value = res?.data?.data?.administrateurs || []
  } catch {
    erreur.value = true
    message.value = 'Impossible de charger la liste. Rechargez la page.'
  } finally {
    loading.value = false
  }
}

async function ajouter() {
  if (!email.value) return
  envoi.value = true
  erreur.value = false
  message.value = ''
  try {
    const res = await ouvrirAccesProfesseur(email.value)
    const p = res?.data?.data
    message.value = `Espace professeur ouvert pour ${p?.first_name || email.value}.`
    email.value = ''
    await charger()
  } catch (e) {
    erreur.value = true
    message.value = e?.response?.data?.message || 'Impossible d’ouvrir l’accès pour cette adresse.'
  } finally {
    envoi.value = false
  }
}

async function retirer() {
  const cible = aRetirer.value
  if (!cible) return
  retrait.value = cible.user_id
  erreur.value = false
  try {
    await retirerAccesProfesseur(cible.user_id)
    message.value = `Accès retiré pour ${cible.first_name}.`
    await charger()
  } catch {
    erreur.value = true
    message.value = 'Impossible de retirer l’accès pour le moment.'
  } finally {
    retrait.value = null
    aRetirer.value = null
  }
}

onMounted(charger)
</script>

<style scoped>
.apf {
  max-width: 860px;
}

.apf__eyebrow {
  margin: 0 0 4px !important;
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--es-navy);
}

.apf-card {
  margin-bottom: 20px;
  padding: 24px;
}

.apf-hint {
  margin: 6px 0 0 !important;
  font-size: 15px;
  color: var(--es-muted);
}

.apf-form {
  display: flex;
  gap: 10px;
  margin-top: 16px;
}

.apf-form input {
  flex: 1;
  min-width: 0;
  min-height: 46px;
  padding: 0 14px;
  border: 1px solid var(--es-line-strong);
  border-radius: 12px;
  background: #fff;
  font: 500 16px var(--es-font) !important;
  color: var(--es-ink);
}

.apf-form input:focus-visible {
  outline: 2px solid var(--es-navy);
  outline-offset: 1px;
}

.apf-msg {
  margin: 12px 0 0 !important;
  font-size: 14px;
  font-weight: 600;
  color: var(--es-green-700);
}

.apf-msg.is-error {
  color: var(--es-red-700);
}

.apf-list {
  margin: 10px 0 0;
  padding: 0;
  list-style: none;
}

.apf-list li {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 12px 0;
}

.apf-list li + li {
  border-top: 1px solid var(--es-line);
}

.apf-avatar {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 42px;
  height: 42px;
  flex-shrink: 0;
  border-radius: 13px;
  background: var(--es-navy);
  font-size: 14px;
  font-weight: 700;
  color: #fff;
}

.apf-avatar--prof {
  background: var(--es-green-700);
}

.apf-id {
  display: flex;
  flex: 1;
  flex-direction: column;
  gap: 2px;
  min-width: 0;
}

.apf-id strong {
  font-size: 15px;
}

.apf-id span {
  overflow: hidden;
  font-size: 13px;
  color: var(--es-muted);
  text-overflow: ellipsis;
}

@media (max-width: 640px) {
  .apf-form {
    flex-direction: column;
  }

  .apf-list li {
    flex-wrap: wrap;
  }
}
</style>
