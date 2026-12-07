<template>
  <EspaceLayout title="Cours particuliers" prof>
    <p v-if="!userStore.isTeacher" class="es-empty">
      <strong>Espace réservé aux professeurs</strong>
      Cet espace n’est pas ouvert sur votre compte.
    </p>

    <template v-else>
      <header class="es-page-head pc-head">
        <div>
          <h1 class="es-h1">Cours particuliers</h1>
          <p class="es-sub">Déclarez chaque cours : le parent reçoit le bilan et règle en ligne.</p>
        </div>
        <router-link to="/professeur/cours/nouveau" class="es-btn">
          <PlusIcon aria-hidden="true" />
          Déclarer un cours
        </router-link>
      </header>

      <div v-if="chargement" class="es-card pc-liste">
        <div v-for="n in 3" :key="n" class="es-skeleton" style="height: 64px; margin: 12px 20px"></div>
      </div>

      <p v-else-if="erreur" class="es-empty">
        <strong>Impossible de charger vos cours</strong>
        Vérifiez votre connexion puis rechargez la page.
      </p>

      <template v-else>
        <!-- Chiffres -->
        <dl class="pc-kpis">
          <div class="es-card pc-kpi">
            <dt>À régler</dt>
            <dd>{{ euros(totaux.a_regler) }}</dd>
            <span>{{ totaux.a_regler_nombre }} cours en attente</span>
          </div>
          <div class="es-card pc-kpi">
            <dt>Encaissé ce mois-ci</dt>
            <dd class="pc-kpi--ok">{{ euros(totaux.paye_mois) }}</dd>
            <span>{{ moisCourant }}</span>
          </div>
        </dl>

        <!-- Cours -->
        <section class="pc-section" aria-labelledby="pc-t-cours">
          <div class="pc-section__head">
            <h2 id="pc-t-cours" class="es-h2">Cours déclarés</h2>
            <div class="pc-filtres" role="tablist" aria-label="Filtrer les cours">
              <button
                v-for="f in FILTRES"
                :key="f.cle"
                type="button"
                role="tab"
                class="pc-filtre"
                :class="{ 'is-on': filtre === f.cle }"
                :aria-selected="filtre === f.cle"
                @click="filtre = f.cle"
              >
                {{ f.texte }}<span v-if="compte(f.cle)" class="pc-filtre__n">{{ compte(f.cle) }}</span>
              </button>
            </div>
          </div>

          <p v-if="!coursFiltres.length" class="es-empty">
            <strong>{{ cours.length ? 'Aucun cours ici' : 'Aucun cours déclaré' }}</strong>
            {{ cours.length ? 'Changez de filtre pour voir les autres cours.' : 'Déclarez votre premier cours : date, durée, bilan, et le parent règle en ligne.' }}
          </p>

          <ul v-else class="es-card pc-liste">
            <li v-for="c in coursFiltres" :key="c.id" class="pc-cours">
              <span class="pc-date" aria-hidden="true">
                <strong>{{ jourNumero(c.date) }}</strong>
                <span>{{ moisCourt(c.date) }}</span>
              </span>
              <span class="pc-cours__id">
                <strong>{{ c.eleve }}</strong>
                <span>{{ capitaliser(c.jour) }} · {{ c.heure_fr }} · {{ c.duree_fr }}</span>
              </span>
              <span class="pc-cours__fin">
                <strong class="pc-montant">{{ euros(c.montant) }}</strong>
                <span :class="['es-pill', STATUTS[c.statut]?.classe]">{{ STATUTS[c.statut]?.texte || c.statut_fr }}</span>
              </span>
              <div v-if="c.statut === 'a_regler'" class="pc-actions">
                <button type="button" class="pc-act" @click="copierLien(c)">
                  <component :is="copie === c.id ? CheckIcon : LinkIcon" aria-hidden="true" />
                  {{ copie === c.id ? 'Lien copié' : 'Copier le lien' }}
                </button>
                <a :href="lienWhatsapp(c)" target="_blank" rel="noopener" class="pc-act">
                  <ChatBubbleLeftRightIcon aria-hidden="true" />
                  WhatsApp
                </a>
                <button type="button" class="pc-act" :disabled="envoi === c.id" @click="envoyer(c)">
                  <EnvelopeIcon aria-hidden="true" />
                  {{ envoi === c.id ? 'Envoi…' : c.email_envoye_le ? 'Relancer par e-mail' : 'Envoyer par e-mail' }}
                </button>
                <router-link :to="`/professeur/cours/${c.id}/modifier`" class="pc-act">
                  <PencilSquareIcon aria-hidden="true" />
                  Modifier
                </router-link>
                <button type="button" class="pc-act pc-act--danger" @click="aAnnuler = c">
                  <XMarkIcon aria-hidden="true" />
                  Annuler
                </button>
                <span v-if="c.email_envoye_le" class="pc-envoye">E-mail envoyé {{ depuis(c.email_envoye_le) }}</span>
              </div>
              <!-- Cours payé : le même reçu que celui envoyé au payeur. -->
              <div v-else-if="c.recu" class="pc-actions">
                <a :href="urlRecuPdf(c.recu)" class="pc-act">
                  <ArrowDownTrayIcon aria-hidden="true" />
                  Reçu (PDF)
                </a>
                <router-link :to="`/paiement/recu/${c.recu}`" target="_blank" class="pc-act">
                  <DocumentTextIcon aria-hidden="true" />
                  Voir le reçu
                </router-link>
                <span v-if="c.paye_le" class="pc-envoye">Payé {{ depuis(c.paye_le) }}</span>
              </div>
              <p v-if="message[c.id]" class="pc-message" role="status">{{ message[c.id] }}</p>
            </li>
          </ul>
        </section>

        <!-- Carnet d'élèves -->
        <section class="pc-section" aria-labelledby="pc-t-eleves">
          <div class="pc-section__head">
            <h2 id="pc-t-eleves" class="es-h2">Mes élèves</h2>
            <button type="button" class="es-btn es-btn--ghost es-btn--sm" @click="ouvrirEleve(null)">
              <UserPlusIcon aria-hidden="true" />
              Nouvel élève
            </button>
          </div>
          <p v-if="!eleves.length" class="es-empty">
            <strong>Carnet vide</strong>
            Ajoutez vos élèves une fois (nom, e-mail du parent, tarif horaire) : ils seront proposés à chaque cours.
          </p>
          <ul v-else class="es-card pc-liste">
            <li v-for="e in eleves" :key="e.id" class="pc-eleve">
              <span class="pc-avatar" aria-hidden="true">{{ initialesNom(e.nom) }}</span>
              <span class="pc-cours__id">
                <strong>{{ e.nom }}</strong>
                <span>{{ e.email }}</span>
              </span>
              <span class="pc-tarif">{{ euros(e.tarif_horaire) }} / h</span>
              <span class="pc-eleve__act">
                <button type="button" class="pc-icone" :aria-label="`Modifier ${e.nom}`" @click="ouvrirEleve(e)">
                  <PencilSquareIcon aria-hidden="true" />
                </button>
                <button type="button" class="pc-icone pc-icone--danger" :aria-label="`Retirer ${e.nom} du carnet`" @click="aRetirer = e">
                  <TrashIcon aria-hidden="true" />
                </button>
              </span>
            </li>
          </ul>
        </section>
      </template>
    </template>

    <ModalEleveParticulier :is-open="modalEleve" :eleve="eleveEdite" @close="modalEleve = false" @enregistre="eleveEnregistre" />

    <Modal
      :is-open="Boolean(aAnnuler)"
      title="Annuler ce cours ?"
      :subtitle="aAnnuler ? `${aAnnuler.eleve} · ${aAnnuler.libelle}. Le lien de paiement ne fonctionnera plus.` : ''"
      :icon="XMarkIcon"
      :can-close="!action"
      size="small"
      @close="aAnnuler = null"
    >
      <template #footer>
        <button type="button" class="om-btn om-btn--ghost" :disabled="action" @click="aAnnuler = null">Garder le cours</button>
        <button type="button" class="om-btn om-btn--danger" :disabled="action" @click="annuler">{{ action ? 'Annulation…' : 'Annuler le cours' }}</button>
      </template>
    </Modal>

    <Modal
      :is-open="Boolean(aRetirer)"
      :title="`Retirer ${aRetirer?.nom || 'cet élève'} du carnet ?`"
      subtitle="Ses cours déjà déclarés restent dans l’historique."
      :icon="TrashIcon"
      :can-close="!action"
      size="small"
      @close="aRetirer = null"
    >
      <template #footer>
        <button type="button" class="om-btn om-btn--ghost" :disabled="action" @click="aRetirer = null">Annuler</button>
        <button type="button" class="om-btn om-btn--danger" :disabled="action" @click="retirer">{{ action ? 'Retrait…' : 'Retirer' }}</button>
      </template>
    </Modal>
  </EspaceLayout>
</template>

<script setup>
import { computed, onMounted, reactive, ref } from 'vue'
import {
  ArrowDownTrayIcon, ChatBubbleLeftRightIcon, CheckIcon, DocumentTextIcon, EnvelopeIcon, LinkIcon, PencilSquareIcon, PlusIcon,
  TrashIcon, UserPlusIcon, XMarkIcon
} from '@heroicons/vue/24/outline'
import EspaceLayout from '@/components/espace/EspaceLayout.vue'
import ModalEleveParticulier from '@/components/espace/ModalEleveParticulier.vue'
import Modal from '@/components/common/Modal.vue'
import { annulerCours, envoyerCours, getCoursParticuliers, getElevesParticuliers, retirerEleveParticulier } from '@/api/coursParticuliers'
import { urlRecuPdf } from '@/api/lessonPayment'
import { STATUTS, copier, euros, lienWhatsapp } from '@/utils/coursParticuliers'
import { depuis } from '@/utils/espaceFormat'
import { useUserStore } from '@/stores/user'

const userStore = useUserStore()

const FILTRES = [
  { cle: 'tous', texte: 'Tous' },
  { cle: 'a_regler', texte: 'À régler' },
  { cle: 'paye', texte: 'Payés' }
]
const MOIS_COURTS = ['janv.', 'févr.', 'mars', 'avr.', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.', 'déc.']
const MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']

const chargement = ref(true)
const erreur = ref(false)
const cours = ref([])
const eleves = ref([])
const totaux = ref({ a_regler: 0, a_regler_nombre: 0, paye_mois: 0 })
const filtre = ref('tous')
const copie = ref(null)
const envoi = ref(null)
const message = reactive({})
const modalEleve = ref(false)
const eleveEdite = ref(null)
const aAnnuler = ref(null)
const aRetirer = ref(null)
const action = ref(false)

const maintenant = new Date()
const moisCourant = `${MOIS[maintenant.getMonth()].charAt(0).toUpperCase()}${MOIS[maintenant.getMonth()].slice(1)} ${maintenant.getFullYear()}`

const coursFiltres = computed(() => (filtre.value === 'tous' ? cours.value : cours.value.filter((c) => c.statut === filtre.value)))
const compte = (cle) => (cle === 'tous' ? 0 : cours.value.filter((c) => c.statut === cle).length)

const jourNumero = (iso) => Number(iso.split('-')[2])
const moisCourt = (iso) => MOIS_COURTS[Number(iso.split('-')[1]) - 1]
const capitaliser = (t) => t.charAt(0).toUpperCase() + t.slice(1)
const initialesNom = (nom) => nom.split(/\s+/).filter(Boolean).slice(0, 2).map((m) => m[0].toUpperCase()).join('')

async function charger() {
  erreur.value = false
  try {
    const [resCours, resEleves] = await Promise.all([getCoursParticuliers(), getElevesParticuliers()])
    cours.value = resCours.data.cours || []
    totaux.value = resCours.data.totaux || totaux.value
    eleves.value = resEleves.data.eleves || []
  } catch {
    erreur.value = true
  } finally {
    chargement.value = false
  }
}

function remplacer(nouveau) {
  cours.value = cours.value.map((c) => (c.id === nouveau.id ? nouveau : c))
}

async function copierLien(c) {
  if (await copier(c.lien)) {
    copie.value = c.id
    setTimeout(() => { if (copie.value === c.id) copie.value = null }, 2000)
  }
}

async function envoyer(c) {
  envoi.value = c.id
  delete message[c.id]
  try {
    const res = await envoyerCours(c.id)
    remplacer(res.data.cours)
    message[c.id] = c.email_envoye_le ? 'Rappel envoyé.' : 'Bilan et lien envoyés au parent.'
  } catch (e) {
    message[c.id] = e?.response?.data?.error || 'Le courriel n’a pas pu partir. Copiez le lien et envoyez-le vous-même.'
  } finally {
    envoi.value = null
  }
}

async function annuler() {
  action.value = true
  try {
    await annulerCours(aAnnuler.value.id)
    aAnnuler.value = null
    await charger()
  } finally {
    action.value = false
  }
}

function ouvrirEleve(e) {
  eleveEdite.value = e
  modalEleve.value = true
}

function eleveEnregistre(eleve) {
  const existe = eleves.value.some((e) => e.id === eleve.id)
  eleves.value = (existe ? eleves.value.map((e) => (e.id === eleve.id ? eleve : e)) : [...eleves.value, eleve])
    .sort((a, b) => a.nom.localeCompare(b.nom, 'fr'))
}

async function retirer() {
  action.value = true
  try {
    await retirerEleveParticulier(aRetirer.value.id)
    eleves.value = eleves.value.filter((e) => e.id !== aRetirer.value.id)
    aRetirer.value = null
  } finally {
    action.value = false
  }
}

onMounted(() => {
  if (userStore.isTeacher) charger()
  else chargement.value = false
})
</script>

<style scoped>
.pc-head {
  flex-wrap: wrap;
}

.pc-kpis {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
  margin: 0 0 28px;
}

.pc-kpi {
  padding: 18px 20px;
}

.pc-kpi dt {
  font-size: 13px;
  font-weight: 600;
  color: var(--es-muted);
}

.pc-kpi dd {
  margin: 4px 0 2px;
  font-size: 26px;
  font-weight: 800;
  color: var(--es-ink);
}

.pc-kpi dd.pc-kpi--ok {
  color: var(--es-green-700);
}

.pc-kpi span {
  font-size: 13px;
  color: var(--es-muted);
}

.pc-section {
  margin-bottom: 32px;
}

.pc-section__head {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  margin-bottom: 12px;
}

.pc-filtres {
  display: inline-flex;
  gap: 4px;
  padding: 4px;
  border-radius: 12px;
  background: var(--es-navy-50);
}

.pc-filtre {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-height: 34px;
  padding: 0 12px;
  border: 0;
  border-radius: 9px;
  background: transparent;
  font-family: inherit;
  font-size: 14px;
  font-weight: 600;
  color: var(--es-ink-soft);
  cursor: pointer;
}

.pc-filtre.is-on {
  background: #fff;
  color: var(--es-navy);
  box-shadow: var(--es-shadow);
}

.pc-filtre__n {
  min-width: 20px;
  padding: 1px 6px;
  border-radius: 999px;
  background: var(--es-navy);
  font-size: 12px;
  color: #fff;
}

.pc-liste {
  margin: 0;
  padding: 0;
  list-style: none;
}

.pc-liste > li + li {
  border-top: 1px solid var(--es-line);
}

.pc-cours,
.pc-eleve {
  display: grid;
  grid-template-columns: auto 1fr auto;
  align-items: center;
  column-gap: 14px;
  padding: 14px 20px;
}

.pc-eleve {
  grid-template-columns: auto 1fr auto auto;
}

.pc-date {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  width: 52px;
  height: 52px;
  border-radius: 12px;
  background: var(--es-navy-50);
  color: var(--es-navy);
  line-height: 1.1;
}

.pc-date strong {
  font-size: 19px;
}

.pc-date span {
  font-size: 12px;
  font-weight: 600;
}

.pc-cours__id {
  display: flex;
  flex-direction: column;
  gap: 3px;
  min-width: 0;
}

.pc-cours__id strong {
  font-size: 15px;
  color: var(--es-ink);
}

.pc-cours__id span {
  overflow: hidden;
  font-size: 13px;
  color: var(--es-muted);
  text-overflow: ellipsis;
  white-space: nowrap;
}

.pc-cours__fin {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 4px;
}

.pc-montant {
  font-size: 16px;
  font-weight: 800;
  color: var(--es-ink);
}

.pc-actions {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 6px;
  grid-column: 2 / -1;
  margin-top: 10px;
}

.pc-act {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-height: 34px;
  padding: 0 10px;
  border: 1px solid var(--es-line);
  border-radius: 9px;
  background: #fff;
  font-family: inherit;
  font-size: 13px;
  font-weight: 600;
  color: var(--es-navy) !important;
  text-decoration: none;
  cursor: pointer;
}

.pc-act:hover:not(:disabled) {
  border-color: var(--es-navy);
  background: var(--es-navy-50);
}

.pc-act:disabled {
  opacity: 0.55;
  cursor: default;
}

.pc-act svg {
  width: 16px;
  height: 16px;
}

.pc-act--danger {
  color: var(--es-red-700) !important;
}

.pc-act--danger:hover:not(:disabled) {
  border-color: var(--es-red-700);
  background: #fef3f2;
}

.pc-envoye {
  font-size: 12px;
  color: var(--es-muted);
}

.pc-message {
  grid-column: 2 / -1;
  margin-top: 8px !important;
  font-size: 13px;
  font-weight: 600;
  color: var(--es-green-700);
}

.pc-avatar {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background: var(--es-navy);
  font-size: 14px;
  font-weight: 700;
  color: #fff;
}

.pc-tarif {
  font-size: 14px;
  font-weight: 700;
  color: var(--es-ink);
  white-space: nowrap;
}

.pc-eleve__act {
  display: inline-flex;
  gap: 4px;
}

.pc-icone {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 36px;
  height: 36px;
  border: 0;
  border-radius: 9px;
  background: transparent;
  color: var(--es-muted);
  cursor: pointer;
}

.pc-icone:hover {
  background: var(--es-navy-50);
  color: var(--es-navy);
}

.pc-icone--danger:hover {
  background: #fef3f2;
  color: var(--es-red-700);
}

.pc-icone svg {
  width: 18px;
  height: 18px;
}

@media (max-width: 640px) {
  .pc-head .es-btn {
    width: 100%;
  }

  .pc-kpis {
    gap: 10px;
  }

  .pc-kpi {
    padding: 14px 16px;
  }

  .pc-kpi dd {
    font-size: 22px;
  }

  .pc-cours,
  .pc-eleve {
    padding: 14px 16px;
  }

  .pc-actions {
    grid-column: 1 / -1;
  }

  /* La date du cours passe à la ligne plutôt que d'être coupée. */
  .pc-cours .pc-cours__id span {
    white-space: normal;
  }

  .pc-eleve {
    grid-template-columns: auto 1fr auto;
  }

  .pc-tarif {
    grid-column: 2;
    grid-row: 2;
    font-size: 13px;
  }

  .pc-eleve__act {
    grid-row: 1 / span 2;
    grid-column: 3;
  }
}
</style>
