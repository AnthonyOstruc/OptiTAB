<template>
  <EspaceLayout :title="titre" prof :back="{ to: '/professeur/cours', label: 'Retour à mes cours' }">
    <router-link to="/professeur/cours" class="es-link dc-back">
      <ChevronLeftIcon aria-hidden="true" />
      Mes cours particuliers
    </router-link>

    <p v-if="!userStore.isTeacher" class="es-empty">
      <strong>Espace réservé aux professeurs</strong>
      Cet espace n’est pas ouvert sur votre compte.
    </p>

    <div v-else-if="chargement" class="es-card dc-card">
      <div class="es-skeleton" style="height: 40px; width: 50%"></div>
      <div class="es-skeleton" style="height: 160px; margin-top: 20px"></div>
    </div>

    <p v-else-if="erreurChargement" class="es-empty">
      <strong>{{ erreurChargement }}</strong>
      Revenez à la liste de vos cours puis réessayez.
    </p>

    <!-- Cours enregistré : partager le lien -->
    <section v-else-if="enregistre" class="es-card dc-fin" aria-live="polite">
      <span class="dc-fin__ico" aria-hidden="true"><CheckIcon /></span>
      <h1 class="es-h1">{{ coursId ? 'Cours modifié' : 'Cours enregistré' }}</h1>
      <p class="dc-fin__txt">
        <template v-if="enregistre.email_envoye">
          Le bilan et le bouton de paiement ont été envoyés à <strong>{{ eleveChoisi?.email }}</strong>.
        </template>
        <template v-else-if="envoiDemande">
          Le courriel n’a pas pu partir. Copiez le lien ci-dessous et envoyez-le vous-même.
        </template>
        <template v-else>Envoyez ce lien au parent : il verra le récapitulatif et pourra payer en un clic.</template>
      </p>
      <p class="dc-fin__recap">{{ enregistre.cours.eleve }} · {{ enregistre.cours.libelle }} · <strong>{{ euros(enregistre.cours.montant) }}</strong></p>

      <div class="dc-lien">
        <input :value="enregistre.cours.lien" readonly aria-label="Lien de paiement" @focus="$event.target.select()" />
        <button type="button" class="es-btn es-btn--sm" @click="copierLien">
          <component :is="copie ? CheckIcon : ClipboardDocumentIcon" aria-hidden="true" />
          {{ copie ? 'Copié' : 'Copier' }}
        </button>
      </div>

      <div class="dc-fin__actions">
        <a :href="lienWhatsapp(enregistre.cours)" target="_blank" rel="noopener" class="es-btn es-btn--green">
          <ChatBubbleLeftRightIcon aria-hidden="true" />
          Envoyer par WhatsApp
        </a>
        <button v-if="!enregistre.email_envoye" type="button" class="es-btn es-btn--ghost" :disabled="envoiEnCours" @click="envoyerParEmail">
          <EnvelopeIcon aria-hidden="true" />
          {{ envoiEnCours ? 'Envoi…' : 'Envoyer par e-mail' }}
        </button>
      </div>
      <p v-if="erreurEnvoi" class="dc-erreur" role="alert">{{ erreurEnvoi }}</p>

      <div class="dc-fin__suite">
        <router-link to="/professeur/cours" class="es-link">Voir mes cours</router-link>
        <button type="button" class="es-link dc-linkbtn" @click="recommencer">
          <PlusIcon aria-hidden="true" />
          Déclarer un autre cours
        </button>
      </div>
    </section>

    <!-- Formulaire -->
    <form v-else class="dc" novalidate @submit.prevent="enregistrer(true)">
      <header class="dc-head">
        <h1 class="es-h1">{{ titre }}</h1>
        <p class="es-sub">Le parent reçoit le bilan et un bouton pour régler en ligne.</p>
      </header>

      <!-- 1. Élève -->
      <section class="es-card dc-card" aria-labelledby="dc-t-eleve">
        <h2 id="dc-t-eleve" class="dc-titre"><span class="dc-num">1</span>Élève</h2>
        <div v-if="eleves.length" class="dc-eleves" role="radiogroup" aria-labelledby="dc-t-eleve">
          <!-- Carte cliquable pour choisir l'élève, crayon à part pour le modifier
               (un bouton ne peut pas en contenir un autre). -->
          <div v-for="e in eleves" :key="e.id" class="dc-eleve-bloc">
            <button
              type="button"
              role="radio"
              class="dc-eleve dc-eleve--modifiable"
              :class="{ 'is-on': form.eleveId === e.id }"
              :aria-checked="form.eleveId === e.id"
              @click="form.eleveId = e.id"
            >
              <span class="dc-avatar" aria-hidden="true">{{ initialesNom(e.nom) }}</span>
              <span class="dc-eleve__id">
                <strong>{{ e.nom }}</strong>
                <span>{{ euros(e.tarif_horaire) }} / h · {{ e.email }}</span>
              </span>
              <CheckCircleIcon v-if="form.eleveId === e.id" class="dc-eleve__ok" aria-hidden="true" />
            </button>
            <button type="button" class="dc-eleve__modifier" :aria-label="`Modifier ${e.nom} (nom, e-mail, tarif)`" title="Modifier l’élève" @click="modifierEleve(e)">
              <PencilSquareIcon aria-hidden="true" />
            </button>
          </div>
          <button type="button" class="dc-eleve dc-eleve--ajout" @click="modifierEleve(null)">
            <span class="dc-avatar dc-avatar--ajout" aria-hidden="true"><PlusIcon /></span>
            <span class="dc-eleve__id"><strong>Nouvel élève</strong><span>Nom, e-mail du parent, tarif</span></span>
          </button>
        </div>
        <div v-else class="dc-vide">
          <p>Votre carnet est vide. Ajoutez l’élève une fois : son tarif et l’e-mail du parent seront repris à chaque cours.</p>
          <button type="button" class="es-btn" @click="modifierEleve(null)">
            <UserPlusIcon aria-hidden="true" />
            Ajouter un élève
          </button>
        </div>
      </section>

      <!-- 2. Date, heure, durée -->
      <section class="es-card dc-card" aria-labelledby="dc-t-quand">
        <h2 id="dc-t-quand" class="dc-titre"><span class="dc-num">2</span>Date et durée</h2>
        <div class="dc-grille">
          <div class="dc-champ">
            <label class="dc-label" for="dc-date">Date</label>
            <ChoixDate id="dc-date" v-model="form.date" label="la date du cours" :raccourcis="[0, -1, -2]" :min-jours="-365" :max-jours="90" />
          </div>
          <div class="dc-champ">
            <label class="dc-label" for="dc-heure">Heure de début</label>
            <ChoixHeure id="dc-heure" v-model="form.heure" label="l’heure de début" />
          </div>
        </div>
        <div class="dc-champ">
          <span id="dc-l-duree" class="dc-label">Durée</span>
          <ChoixDuree v-model="form.duree" aria-labelledby="dc-l-duree" />
        </div>
        <div class="dc-champ">
          <span class="dc-label">Format</span>
          <span class="dc-format"><VideoCameraIcon aria-hidden="true" />En ligne (visio)</span>
        </div>
      </section>

      <!-- 3. Bilan -->
      <section class="es-card dc-card" aria-labelledby="dc-t-bilan">
        <h2 id="dc-t-bilan" class="dc-titre"><span class="dc-num">3</span>Bilan du cours <em>envoyé au parent</em></h2>
        <textarea
          id="dc-bilan"
          v-model="form.bilan"
          class="dc-bilan"
          rows="6"
          maxlength="4000"
          aria-labelledby="dc-t-bilan"
          :placeholder="'Chapitres traités : …\nPoints forts : …\nÀ travailler : …\nPour la prochaine fois : …'"
        ></textarea>
        <p class="dc-compteur">{{ form.bilan.length }} / 4000</p>
      </section>

      <!-- Montant et envoi -->
      <section class="es-card dc-total" aria-labelledby="dc-t-montant">
        <div class="dc-total__ligne">
          <div>
            <h2 id="dc-t-montant" class="dc-total__lbl">Montant</h2>
            <p v-if="calcul" class="dc-total__calc">{{ calcul }}</p>
          </div>
          <div class="dc-total__val">
            <div v-if="montantManuel !== null" class="dc-montant">
              <input v-model="montantManuel" type="text" inputmode="decimal" aria-label="Montant en euros" />
              <span aria-hidden="true">€</span>
            </div>
            <strong v-else>{{ montantAuto !== null ? euros(montantAuto) : '—' }}</strong>
            <button type="button" class="es-link dc-linkbtn" @click="basculerMontant">
              {{ montantManuel !== null ? 'Calcul automatique' : 'Modifier' }}
            </button>
          </div>
        </div>

        <p v-if="erreur" class="dc-erreur" role="alert">{{ erreur }}</p>

        <div class="dc-actions">
          <button type="submit" class="es-btn dc-envoyer" :disabled="Boolean(envoi)">
            <PaperAirplaneIcon aria-hidden="true" />
            <span>{{ envoi === 'email' ? 'Envoi…' : 'Enregistrer et envoyer au parent' }}</span>
          </button>
          <button type="button" class="es-btn es-btn--ghost" :disabled="Boolean(envoi)" @click="enregistrer(false)">
            {{ envoi === 'lien' ? 'Enregistrement…' : 'Enregistrer, j’enverrai le lien' }}
          </button>
        </div>
        <p v-if="eleveChoisi" class="dc-dest">Destinataire : {{ eleveChoisi.email }}</p>
      </section>
    </form>

    <ModalEleveParticulier :is-open="modalEleve" :eleve="eleveEdite" @close="modalEleve = false" @enregistre="eleveEnregistre" />
  </EspaceLayout>
</template>

<script setup>
import { computed, onMounted, reactive, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import {
  ChatBubbleLeftRightIcon, CheckCircleIcon, CheckIcon, ChevronLeftIcon, ClipboardDocumentIcon, EnvelopeIcon,
  PaperAirplaneIcon, PencilSquareIcon, PlusIcon, UserPlusIcon, VideoCameraIcon
} from '@heroicons/vue/24/outline'
import EspaceLayout from '@/components/espace/EspaceLayout.vue'
import ModalEleveParticulier from '@/components/espace/ModalEleveParticulier.vue'
import ChoixDate from '@/components/formulaire/ChoixDate.vue'
import ChoixHeure from '@/components/formulaire/ChoixHeure.vue'
import ChoixDuree from '@/components/formulaire/ChoixDuree.vue'
import { declarerCours, envoyerCours, getCoursParticuliers, getElevesParticuliers, modifierCours } from '@/api/coursParticuliers'
import { copier, dureeTexte, euros, lienWhatsapp } from '@/utils/coursParticuliers'
import { useUserStore } from '@/stores/user'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()
const coursId = computed(() => Number(route.params.coursId) || null)
const titre = computed(() => (coursId.value ? 'Modifier le cours' : 'Déclarer un cours'))

const aujourdhui = () => {
  const d = new Date()
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`
}

const eleves = ref([])
const form = reactive({ eleveId: null, date: aujourdhui(), heure: '', duree: 60, bilan: '' })
const montantManuel = ref(null)
const chargement = ref(true)
const erreurChargement = ref('')
const envoi = ref('')
const erreur = ref('')
const enregistre = ref(null)
const envoiDemande = ref(false)
const modalEleve = ref(false)
const eleveEdite = ref(null)
const copie = ref(false)
const envoiEnCours = ref(false)
const erreurEnvoi = ref('')

const eleveChoisi = computed(() => eleves.value.find((e) => e.id === form.eleveId) || null)
const montantAuto = computed(() => (eleveChoisi.value ? Math.round(eleveChoisi.value.tarif_horaire * form.duree * 100 / 60) / 100 : null))
const calcul = computed(() => (eleveChoisi.value && montantManuel.value === null
  ? `${dureeTexte(form.duree)} × ${euros(eleveChoisi.value.tarif_horaire)} / h`
  : ''))

const initialesNom = (nom) => nom.split(/\s+/).filter(Boolean).slice(0, 2).map((m) => m[0].toUpperCase()).join('')

function basculerMontant() {
  montantManuel.value = montantManuel.value === null
    ? String(montantAuto.value ?? '').replace('.', ',')
    : null
}

// Ouvre la fenêtre élève : `e` = élève à modifier, null = nouvel élève.
function modifierEleve(e) {
  eleveEdite.value = e
  modalEleve.value = true
}

// Élève ajouté ou modifié : la liste suit, et le montant se recalcule si
// le tarif a changé (calcul automatique).
function eleveEnregistre(eleve) {
  const existe = eleves.value.some((e) => e.id === eleve.id)
  eleves.value = (existe ? eleves.value.map((e) => (e.id === eleve.id ? eleve : e)) : [...eleves.value, eleve])
    .sort((a, b) => a.nom.localeCompare(b.nom, 'fr'))
  form.eleveId = eleve.id
}

// Ce qui manque, dans l'ordre du formulaire : un message clair plutôt qu'un bouton grisé.
function manque() {
  if (!form.eleveId) return 'Choisissez l’élève.'
  if (!form.date) return 'Choisissez la date du cours.'
  if (!form.heure) return 'Choisissez l’heure de début.'
  if (!form.duree) return 'Choisissez la durée.'
  return ''
}

async function enregistrer(parEmail) {
  erreur.value = manque()
  if (erreur.value) return
  envoi.value = parEmail ? 'email' : 'lien'
  envoiDemande.value = parEmail
  const donnees = {
    eleve_id: form.eleveId,
    date: form.date,
    heure: form.heure,
    duree_minutes: form.duree,
    bilan: form.bilan.trim(),
    montant: montantManuel.value === null ? '' : montantManuel.value,
    envoyer: parEmail
  }
  try {
    const res = coursId.value ? await modifierCours(coursId.value, donnees) : await declarerCours(donnees)
    enregistre.value = res.data
    window.scrollTo({ top: 0, behavior: 'smooth' })
  } catch (e) {
    erreur.value = e?.response?.data?.error || 'Enregistrement impossible. Vérifiez votre connexion puis réessayez.'
  } finally {
    envoi.value = ''
  }
}

async function copierLien() {
  if (await copier(enregistre.value.cours.lien)) {
    copie.value = true
    setTimeout(() => { copie.value = false }, 2000)
  }
}

async function envoyerParEmail() {
  envoiEnCours.value = true
  erreurEnvoi.value = ''
  try {
    const res = await envoyerCours(enregistre.value.cours.id)
    enregistre.value = res.data
  } catch (e) {
    erreurEnvoi.value = e?.response?.data?.error || 'Le courriel n’a pas pu partir. Copiez le lien et envoyez-le vous-même.'
  } finally {
    envoiEnCours.value = false
  }
}

function recommencer() {
  enregistre.value = null
  envoiDemande.value = false
  Object.assign(form, { date: aujourdhui(), heure: '', duree: 60, bilan: '' })
  montantManuel.value = null
  erreur.value = ''
  if (coursId.value) router.push('/professeur/cours/nouveau')
}

onMounted(async () => {
  if (!userStore.isTeacher) {
    chargement.value = false
    return
  }
  try {
    const [resEleves, resCours] = await Promise.all([
      getElevesParticuliers(),
      coursId.value ? getCoursParticuliers() : Promise.resolve(null)
    ])
    eleves.value = resEleves.data.eleves || []
    if (coursId.value) {
      const cours = (resCours.data.cours || []).find((c) => c.id === coursId.value)
      if (!cours) erreurChargement.value = 'Cours introuvable'
      else if (cours.statut !== 'a_regler') erreurChargement.value = 'Ce cours est réglé ou annulé : il ne peut plus être modifié'
      else {
        Object.assign(form, { eleveId: cours.eleve_id, date: cours.date, heure: cours.heure, duree: cours.duree_minutes, bilan: cours.bilan })
        const auto = eleveChoisi.value ? Math.round(eleveChoisi.value.tarif_horaire * cours.duree_minutes * 100 / 60) / 100 : null
        if (auto !== cours.montant) montantManuel.value = String(cours.montant).replace('.', ',')
      }
    } else if (eleves.value.length === 1) {
      form.eleveId = eleves.value[0].id
    }
  } catch {
    erreurChargement.value = 'Impossible de charger vos élèves'
  } finally {
    chargement.value = false
  }
})
</script>

<style scoped>
.dc-back {
  margin-bottom: 14px;
}

.dc,
.dc-fin {
  max-width: 760px;
}

/* minmax(0, 1fr) : une ligne longue (adresse du parent) ne doit jamais
   élargir la page sur téléphone. */
.dc {
  display: grid;
  grid-template-columns: minmax(0, 1fr);
  gap: 16px;
}

.dc-head {
  margin-bottom: 4px;
}

.dc-card {
  padding: 20px;
}

.dc-titre {
  display: flex;
  align-items: center;
  gap: 10px;
  margin: 0 0 16px;
  font-size: 17px;
  font-weight: 700;
  color: var(--es-ink);
}

.dc-titre em {
  font-size: 13px;
  font-style: normal;
  font-weight: 500;
  color: var(--es-muted);
}

.dc-num {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 26px;
  height: 26px;
  border-radius: 50%;
  background: var(--es-navy-50);
  font-size: 13px;
  font-weight: 700;
  color: var(--es-navy);
}

/* ---------- Élèves ---------- */
.dc-eleves {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 10px;
}

.dc-eleve {
  display: flex;
  align-items: center;
  gap: 12px;
  min-height: 64px;
  padding: 10px 14px;
  border: 1.5px solid var(--es-line);
  border-radius: var(--es-radius-sm);
  background: #fff;
  font-family: inherit;
  text-align: left;
  cursor: pointer;
  transition: border-color 0.15s ease, background-color 0.15s ease;
}

.dc-eleve:hover {
  border-color: var(--es-line-strong);
}

.dc-eleve.is-on {
  border-color: var(--es-navy);
  background: var(--es-navy-50);
}

.dc-eleve--ajout {
  border-style: dashed;
}

/* Carte d'un élève du carnet : le crayon est posé dans le coin droit. */
.dc-eleve-bloc {
  position: relative;
  min-width: 0;
}

.dc-eleve--modifiable {
  width: 100%;
  padding-right: 56px;
}

.dc-eleve__modifier {
  position: absolute;
  top: 50%;
  right: 10px;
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
  transform: translateY(-50%);
  transition: background-color 0.15s ease, color 0.15s ease;
}

.dc-eleve__modifier:hover {
  background: #fff;
  color: var(--es-navy);
  box-shadow: var(--es-shadow);
}

.dc-eleve__modifier svg {
  width: 18px;
  height: 18px;
}

.dc-avatar {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 40px;
  height: 40px;
  flex-shrink: 0;
  border-radius: 50%;
  background: var(--es-navy);
  font-size: 14px;
  font-weight: 700;
  color: #fff;
}

.dc-avatar--ajout {
  background: var(--es-navy-50);
  color: var(--es-navy);
}

.dc-avatar svg {
  width: 20px;
  height: 20px;
}

.dc-eleve__id {
  display: flex;
  flex: 1;
  flex-direction: column;
  gap: 2px;
  min-width: 0;
}

.dc-eleve__id strong {
  font-size: 15px;
  color: var(--es-ink);
}

.dc-eleve__id span {
  overflow: hidden;
  font-size: 13px;
  color: var(--es-muted);
  text-overflow: ellipsis;
  white-space: nowrap;
}

.dc-eleve__ok {
  width: 22px;
  height: 22px;
  flex-shrink: 0;
  color: var(--es-navy);
}

.dc-vide {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 12px;
  font-size: 14px;
  color: var(--es-ink-soft);
}

/* ---------- Date, heure, durée ---------- */
.dc-grille {
  display: grid;
  grid-template-columns: minmax(0, 1.4fr) minmax(0, 1fr);
  gap: 16px;
  align-items: start;
}

.dc-champ {
  margin-bottom: 18px;
}

.dc-champ:last-child {
  margin-bottom: 0;
}

.dc-label {
  display: block;
  margin-bottom: 8px;
  font-size: 14px;
  font-weight: 700;
  color: var(--es-ink);
}

.dc-format {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  min-height: 40px;
  padding: 0 14px;
  border-radius: 999px;
  background: var(--es-navy-50);
  font-size: 14px;
  font-weight: 600;
  color: var(--es-navy);
}

.dc-format svg {
  width: 18px;
  height: 18px;
}

/* ---------- Bilan ---------- */
.dc-bilan {
  display: block;
  width: 100%;
  min-height: 150px;
  padding: 12px 14px;
  border: 1px solid var(--es-line-strong);
  border-radius: 12px;
  background: #fff;
  font: 500 15px/1.6 var(--es-font);
  color: var(--es-ink);
  resize: vertical;
}

.dc-bilan:focus {
  border-color: var(--es-navy);
  outline: none;
  box-shadow: 0 0 0 3px rgba(27, 60, 142, 0.12);
}

.dc-bilan::placeholder {
  color: #98a2b3;
}

.dc-compteur {
  margin-top: 6px !important;
  font-size: 12px;
  color: var(--es-muted);
  text-align: right;
}

/* ---------- Montant et envoi ---------- */
.dc-total {
  padding: 20px;
}

.dc-total__ligne {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  padding-bottom: 16px;
  border-bottom: 1px solid var(--es-line);
}

.dc-total__lbl {
  font-size: 15px;
  font-weight: 700;
  color: var(--es-ink);
}

.dc-total__calc {
  margin-top: 2px !important;
  font-size: 13px;
  color: var(--es-muted);
}

.dc-total__val {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 4px;
}

.dc-total__val strong {
  font-size: 26px;
  font-weight: 800;
  color: var(--es-ink);
}

.dc-montant {
  position: relative;
}

.dc-montant input {
  width: 130px;
  min-height: 46px;
  padding: 0 30px 0 12px;
  border: 1px solid var(--es-navy);
  border-radius: 12px;
  font: 700 20px var(--es-font);
  color: var(--es-ink);
  text-align: right;
}

.dc-montant input:focus {
  outline: none;
  box-shadow: 0 0 0 3px rgba(27, 60, 142, 0.12);
}

.dc-montant span {
  position: absolute;
  top: 50%;
  right: 12px;
  transform: translateY(-50%);
  font-weight: 700;
  color: var(--es-muted);
}

.dc-linkbtn {
  padding: 0;
  border: 0;
  background: none;
  font-family: inherit;
  cursor: pointer;
}

.dc-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-top: 16px;
}

.dc-envoyer {
  flex: 1 1 260px;
  min-height: 50px;
}

.dc-actions .es-btn--ghost {
  flex: 1 1 220px;
  min-height: 50px;
}

.dc-dest {
  margin-top: 10px !important;
  font-size: 13px;
  color: var(--es-muted);
}

.dc-erreur {
  margin-top: 14px !important;
  padding: 10px 14px;
  border-radius: 10px;
  background: #fef3f2;
  font-size: 14px;
  font-weight: 600;
  color: var(--es-red-700);
}

/* ---------- Cours enregistré ---------- */
.dc-fin {
  padding: 32px 24px;
  text-align: center;
}

.dc-fin__ico {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 56px;
  height: 56px;
  margin-bottom: 12px;
  border-radius: 50%;
  background: var(--es-green-50);
  color: var(--es-green-700);
}

.dc-fin__ico svg {
  width: 28px;
  height: 28px;
}

.dc-fin__txt {
  max-width: 520px;
  margin: 10px auto 0 !important;
  font-size: 15px;
  line-height: 1.6;
  color: var(--es-ink-soft);
}

.dc-fin__recap {
  margin-top: 8px !important;
  font-size: 14px;
  color: var(--es-muted);
}

.dc-lien {
  display: flex;
  gap: 8px;
  max-width: 560px;
  margin: 20px auto 0;
}

.dc-lien input {
  flex: 1;
  min-width: 0;
  min-height: 44px;
  padding: 0 12px;
  border: 1px solid var(--es-line-strong);
  border-radius: 12px;
  background: var(--es-bg);
  font: 500 14px var(--es-font);
  color: var(--es-ink);
}

.dc-lien .es-btn {
  min-height: 44px;
}

.dc-fin__actions {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 10px;
  margin-top: 14px;
}

.dc-fin__suite {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 20px;
  margin-top: 24px;
  padding-top: 18px;
  border-top: 1px solid var(--es-line);
}

@media (max-width: 640px) {
  .dc-card,
  .dc-total {
    padding: 16px;
  }

  .dc-eleves,
  .dc-grille {
    grid-template-columns: minmax(0, 1fr);
  }

  .dc-grille {
    gap: 0;
  }

  .dc-grille .dc-champ {
    margin-bottom: 18px;
  }
}
</style>
