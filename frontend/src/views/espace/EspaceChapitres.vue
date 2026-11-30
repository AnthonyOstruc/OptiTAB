<template>
  <EspaceLayout :title="titre" :prof="prof ? true : null" :back="prof ? { to: lienEleve, label: 'Retour au tableau de bord de l’élève' } : null">
    <router-link v-if="prof" :to="lienEleve" class="es-link ec-back">
      <ChevronLeftIcon aria-hidden="true" />
      {{ eleve ? `Tableau de bord de ${eleve.first_name}` : 'Tableau de bord' }}
    </router-link>

    <p v-if="prof && !loading && !progression" class="es-empty">
      <strong>Chapitres indisponibles</strong>
      Cet élève est introuvable, ou l’espace professeur n’est pas ouvert sur votre compte.
    </p>

    <header v-if="!prof || loading || progression" class="es-page-head ec-head">
      <div>
        <h1 class="es-h1">{{ titre }}</h1>
        <p class="es-sub">
          <template v-if="classe">{{ classe }} · </template>{{ pluriel(chapitres.length, 'chapitre') }}
        </p>
      </div>
      <div v-if="totalExercices" class="ec-overall" :aria-label="`${pctAcquis} % des exercices acquis`">
        <div class="ec-overall__top">
          <span>Progression de l’année</span>
          <strong>{{ pctAcquis }}&nbsp;%</strong>
        </div>
        <div class="es-bar es-bar--lg">
          <span class="es-bar__ok" :style="{ width: pctAcquis + '%' }"></span>
          <span class="es-bar__review" :style="{ width: pourcent(totalARevoir, totalExercices) + '%' }"></span>
        </div>
        <div class="ec-overall__legend">
          <span><i class="ec-dot ec-dot--ok"></i>{{ totalAcquis }} acquis</span>
          <span><i class="ec-dot ec-dot--review"></i>{{ totalARevoir }} à revoir</span>
          <span>{{ totalExercices }} exercices</span>
        </div>
      </div>
    </header>

    <!-- Matières (seulement s'il y en a plusieurs) -->
    <div v-if="matieres.length > 1" class="ec-subjects" role="tablist" aria-label="Matière">
      <button
        v-for="m in matieres"
        :key="m.id"
        type="button"
        role="tab"
        :aria-selected="matiereCourante === m.id"
        :class="['ec-subject', { 'is-active': matiereCourante === m.id }]"
        @click="matiereActive = m.id"
      >
        <span class="ec-subject__long">{{ m.nom }}</span>
        <span class="ec-subject__court">{{ m.court }}</span>
      </button>
    </div>

    <p v-if="prof && progression" class="ec-aide">Ouvrez un chapitre, cliquez sur «&nbsp;Voir&nbsp;» pour lire l’énoncé et le corrigé d’un exercice, puis sur «&nbsp;À faire&nbsp;» pour le donner.</p>

    <div v-if="!prof || loading || progression" class="ec-tools">
      <div class="ec-filters" role="group" aria-label="Filtrer les chapitres">
        <button
          v-for="f in filtres"
          :key="f.cle"
          type="button"
          :class="['ec-filter', { 'is-active': filtre === f.cle }]"
          :aria-pressed="filtre === f.cle"
          @click="filtre = f.cle"
        >
          {{ f.label }}
          <span class="ec-filter__count">{{ f.count }}</span>
        </button>
      </div>
      <label class="ec-search">
        <MagnifyingGlassIcon aria-hidden="true" />
        <span class="es-sr-only">Rechercher un chapitre</span>
        <input ref="rechercheRef" v-model="recherche" type="search" placeholder="Rechercher un chapitre" />
      </label>
    </div>

    <div v-if="loading" class="ec-theme">
      <div v-for="n in 5" :key="n" class="es-skeleton" style="height: 72px; margin-bottom: 8px"></div>
    </div>

    <template v-else>
      <section v-for="theme in themes" :key="theme.id" class="ec-theme" :aria-labelledby="`ec-theme-${theme.id}`">
        <div class="ec-theme__head" :style="theme.visuel.style">
          <span class="es-theme-ico"><component :is="theme.visuel.icone" aria-hidden="true" /></span>
          <div class="ec-theme__title">
            <h2 :id="`ec-theme-${theme.id}`" class="es-h2">{{ theme.titre }}</h2>
            <span class="ec-theme__count">{{ pluriel(theme.chapitres.length, 'chapitre') }}</span>
          </div>
          <div v-if="theme.exercices" class="ec-theme__progress">
            <span class="es-bar">
              <span class="ec-theme__fill" :style="{ width: pourcent(theme.acquis, theme.exercices) + '%' }"></span>
            </span>
            <span>{{ pourcent(theme.acquis, theme.exercices) }}&nbsp;%</span>
          </div>
        </div>
        <ol class="es-card ec-list">
          <li v-for="c in theme.chapitres" :key="c.id" :class="['ec-row', { 'ec-row--prof': prof, 'is-open': prof && ouvert === c.id }]">
            <component :is="prof ? 'button' : RouterLink" v-bind="attrsLigne(c)" class="ec-row__main" @click="prof && basculerChapitre(c.id)">
              <span :class="['ec-num', `ec-num--${etatChapitre(c).cle}`]" aria-hidden="true">
                <CheckIcon v-if="etatChapitre(c).cle === 'done'" />
                <template v-else>{{ c.numero }}</template>
              </span>
              <span class="ec-row__text">
                <span class="ec-row__title">{{ c.titre }}</span>
                <span class="ec-row__meta">
                  <span v-if="c.exercices" class="ec-row__bar">
                    <span class="es-bar">
                      <span class="es-bar__ok" :style="{ width: pourcent(c.acquis, c.exercices) + '%' }"></span>
                      <span class="es-bar__review" :style="{ width: pourcent(c.a_revoir, c.exercices) + '%' }"></span>
                    </span>
                  </span>
                  <span class="ec-row__count">
                    <template v-if="c.exercices">{{ c.acquis }}/{{ c.exercices }} acquis</template>
                    <template v-else>Exercices bientôt disponibles</template>
                  </span>
                </span>
              </span>
              <LockClosedIcon v-if="estVerrouille(c)" class="ec-row__lock" aria-label="Aperçu gratuit, le reste est réservé aux abonnés" />
              <span v-else :class="['es-pill', `es-pill--${etatChapitre(c).cle}`, 'ec-row__pill']">{{ etatChapitre(c).label }}</span>
              <ChevronDownIcon v-if="prof" :class="['ec-row__chev', { 'is-open': ouvert === c.id }]" aria-hidden="true" />
            </component>
            <div class="ec-row__actions" :aria-label="`Ouvrir ${c.titre}`">
              <router-link :to="chapitreLink(c.id, 'cours')" :target="cible" class="ec-action" title="Cours">
                <BookOpenIcon aria-hidden="true" /><span>Cours</span>
              </router-link>
              <router-link :to="chapitreLink(c.id, 'fiche')" :target="cible" class="ec-action" title="Fiche de synthèse">
                <DocumentTextIcon aria-hidden="true" /><span>Fiche</span>
              </router-link>
              <router-link :to="chapitreLink(c.id, 'exercices')" :target="cible" class="ec-action" title="Exercices">
                <PencilSquareIcon aria-hidden="true" /><span>Exercices</span>
              </router-link>
            </div>
            <!-- Professeur : exercices du chapitre, à donner ou à corriger -->
            <div v-if="prof && ouvert === c.id" class="ec-row__prof">
              <ProfChapitreExercices :key="`${c.id}-${choix.etat.version}`" :eleve-id="eleveId" :notion-id="c.id" :choisis="choix.ids.value" @change="rafraichir" @choisir="choix.basculer" @voir="apercu = $event" />
            </div>
          </li>
        </ol>
      </section>

      <p v-if="!themes.length && (!prof || progression)" class="es-empty">
        <strong>Aucun chapitre ne correspond</strong>
        {{ prof ? 'Essayez un autre filtre ou une autre recherche.' : 'Essaie un autre filtre ou une autre recherche.' }}
      </p>
    </template>

    <!-- Professeur : exercices choisis, prêts à être envoyés à l'élève -->
    <ProfEnvoi v-if="prof && eleve" :eleve-id="eleveId" :prenom="eleve.first_name" />
    <ProfExercice v-if="prof && eleve" :eleve-id="eleveId" :exercice-id="apercu" :prenom="eleve.first_name" @close="apercu = null" />
  </EspaceLayout>
</template>

<script setup>
import { computed, nextTick, onMounted, ref, watch } from 'vue'
import { RouterLink, useRoute } from 'vue-router'
import {
  BookOpenIcon,
  CheckIcon,
  ChevronDownIcon,
  ChevronLeftIcon,
  DocumentTextIcon,
  LockClosedIcon,
  MagnifyingGlassIcon,
  PencilSquareIcon
} from '@heroicons/vue/24/outline'
import EspaceLayout from '@/components/espace/EspaceLayout.vue'
import ProfChapitreExercices from '@/components/espace/ProfChapitreExercices.vue'
import ProfEnvoi from '@/components/espace/ProfEnvoi.vue'
import ProfExercice from '@/components/espace/ProfExercice.vue'
import { getChildOverview, getChildProgression } from '@/api/progression'
import { useChoixExercices } from '@/composables/useChoixExercices'
import { useProgression } from '@/composables/useProgression'
import { useUserStore } from '@/stores/user'
import { useSubscriptionStore } from '@/stores/subscription'
import { appliquerExemple, chapitreLink, peutVoirExemple } from '@/config/espace'
import { etatChapitre, pluriel, pourcent } from '@/utils/espaceFormat'
import { indexThemes, visuelTheme } from '@/utils/espaceTheme'

// Vue professeur (/professeur/eleve/:id/chapitres) : la même page, pour les
// chapitres d'un élève ; chaque chapitre s'ouvre sur ses exercices.
const props = defineProps({
  prof: { type: Boolean, default: false }
})

const route = useRoute()
const userStore = useUserStore()
const subscriptionStore = useSubscriptionStore()
const { progression: progressionServeur, charger } = useProgression()

const loading = ref(true)
const exemple = computed(() => !props.prof && route.query.exemple === '1' && peutVoirExemple(userStore))

const eleveId = route.params.childId
const eleve = ref(null)
const progressionEleve = ref(null)
const ouvert = ref(null)
const apercu = ref(null)
const choix = props.prof ? useChoixExercices(eleveId) : null
const lienEleve = `/professeur/eleve/${eleveId}`
const cible = props.prof ? '_blank' : undefined
const titre = computed(() => {
  if (!props.prof) return 'Mes chapitres'
  return eleve.value ? `Chapitres de ${eleve.value.first_name}` : 'Chapitres'
})
const basculerChapitre = (id) => { ouvert.value = ouvert.value === id ? null : id }
const attrsLigne = (c) => (props.prof
  ? { type: 'button', 'aria-expanded': ouvert.value === c.id }
  : { to: chapitreLink(c.id, c.faits ? 'exercices' : 'cours') })

async function chargerEleve() {
  const [ov, prog] = await Promise.allSettled([getChildOverview(eleveId), getChildProgression(eleveId)])
  if (ov.status === 'fulfilled' && ov.value?.data?.data?.child) eleve.value = ov.value.data.data.child
  if (prog.status === 'fulfilled') progressionEleve.value = prog.value?.data?.data || null
}
// Après une correction du professeur : barres et compteurs remis à jour.
const rafraichir = () => chargerEleve().catch(() => {})

const progression = computed(() => {
  if (props.prof) return progressionEleve.value
  return exemple.value ? appliquerExemple(progressionServeur.value) : progressionServeur.value
})
const filtre = ref('tous')
const recherche = ref('')
const rechercheRef = ref(null)
// Dernière matière ouverte (Maths / Physique-Chimie…), gardée dans le navigateur :
// on la retrouve après une actualisation ou un retour sur la page.
const CLE_MATIERE = 'optitab:espace:matiere'
const lireMatiere = () => {
  try {
    const v = Number(localStorage.getItem(CLE_MATIERE))
    return Number.isFinite(v) && v > 0 ? v : null
  } catch {
    return null
  }
}
const matiereActive = ref(lireMatiere())
watch(matiereActive, (id) => {
  try {
    if (id) localStorage.setItem(CLE_MATIERE, String(id))
  } catch {
    /* stockage indisponible (navigation privée) : on garde juste le choix en mémoire */
  }
})

const classe = computed(() => (props.prof
  ? eleve.value?.niveau || progression.value?.niveau || ''
  : userStore.niveau_pays?.nom || progression.value?.niveau || ''))

// Numérotation continue dans l'ordre du programme, recommencée à 1 pour chaque matière
// (sinon la physique-chimie continuait après les chapitres de maths : 25, 26…).
const tousChapitres = computed(() => {
  const compteurs = new Map()
  return (progression.value?.chapitres || []).map((c) => {
    const numero = (compteurs.get(c.matiere_id) || 0) + 1
    compteurs.set(c.matiere_id, numero)
    return { ...c, numero }
  })
})

// Nom court des matières sur téléphone, pour que chaque onglet tienne sur une ligne.
// « PC » seulement quand trois matières se partagent la largeur (Terminale avec
// l'option maths expertes) ; avec deux matières, « Physique-chimie » tient.
const nomCourtMatiere = (nom, nombre) => {
  const n = nom || ''
  if (/expert/i.test(n)) return 'Maths expertes'
  if (/^math/i.test(n)) return 'Maths'
  if (/physique/i.test(n)) return nombre > 2 ? 'PC' : 'Physique-chimie'
  return n
}

const matieres = computed(() => {
  const vues = new Map()
  tousChapitres.value.forEach((c) => { if (!vues.has(c.matiere_id)) vues.set(c.matiere_id, { id: c.matiere_id, nom: c.matiere }) })
  const liste = [...vues.values()]
  return liste.map((m) => ({ ...m, court: nomCourtMatiere(m.nom, liste.length) }))
})

// Par défaut : Mathématiques (sinon la première matière de la liste).
const matiereParDefaut = computed(() => {
  const maths = matieres.value.find((m) => /math/i.test(m.nom || ''))
  return (maths || matieres.value[0])?.id ?? null
})
const matiereCourante = computed(() =>
  matieres.value.some((m) => m.id === matiereActive.value) ? matiereActive.value : matiereParDefaut.value
)

const chapitres = computed(() => {
  const id = matiereCourante.value
  return matieres.value.length > 1 ? tousChapitres.value.filter((c) => c.matiere_id === id) : tousChapitres.value
})

const totalExercices = computed(() => chapitres.value.reduce((s, c) => s + (c.exercices || 0), 0))
const totalAcquis = computed(() => chapitres.value.reduce((s, c) => s + c.acquis, 0))
const totalARevoir = computed(() => chapitres.value.reduce((s, c) => s + c.a_revoir, 0))
const pctAcquis = computed(() => pourcent(totalAcquis.value, totalExercices.value))

const FILTRES = [
  { cle: 'tous', label: 'Tous', test: () => true },
  { cle: 'progress', label: 'En cours', test: (c) => c.faits > 0 && etatChapitre(c).cle !== 'done' },
  { cle: 'review', label: 'À revoir', test: (c) => c.a_revoir > 0 },
  { cle: 'new', label: 'À commencer', test: (c) => !c.faits },
  { cle: 'done', label: 'Maîtrisés', test: (c) => etatChapitre(c).cle === 'done' }
]

const filtres = computed(() => FILTRES.map((f) => ({ ...f, count: chapitres.value.filter(f.test).length })))

const normaliser = (s) => String(s || '').normalize('NFD').replace(/\p{Diacritic}/gu, '').toLowerCase()

const ordreThemes = computed(() => indexThemes(tousChapitres.value))

const themes = computed(() => {
  const test = FILTRES.find((f) => f.cle === filtre.value)?.test || (() => true)
  const q = normaliser(recherche.value.trim())
  const groupes = new Map()
  chapitres.value
    .filter((c) => test(c) && (!q || normaliser(c.titre).includes(q) || normaliser(c.theme).includes(q)))
    .forEach((c) => {
      if (!groupes.has(c.theme_id)) {
        groupes.set(c.theme_id, { id: c.theme_id, titre: c.theme, chapitres: [], visuel: visuelTheme(c.theme, ordreThemes.value.get(c.theme_id)) })
      }
      groupes.get(c.theme_id).chapitres.push(c)
    })
  // Progression du thème entier (pas seulement des chapitres filtrés).
  return [...groupes.values()].map((g) => {
    const tous = chapitres.value.filter((c) => c.theme_id === g.id)
    return { ...g, exercices: tous.reduce((s, c) => s + (c.exercices || 0), 0), acquis: tous.reduce((s, c) => s + c.acquis, 0) }
  })
})

// Sans abonnement, chaque chapitre s'ouvre en aperçu (début du cours, un exercice) : cadenas dans la liste.
const aAcces = computed(() => {
  // Un abonnement n'ouvre que la classe payée.
  if (userStore.isAdmin) return true
  const niveauId = userStore.niveau_pays?.id
  return niveauId ? subscriptionStore.accessForLevel(niveauId) : subscriptionStore.hasAccess
})
const estVerrouille = (c) => !props.prof && Boolean(subscriptionStore.status) && !aAcces.value

onMounted(async () => {
  if (props.prof) {
    await chargerEleve().catch(() => {})
    loading.value = false
    return
  }
  await charger()
  loading.value = false
  subscriptionStore.fetchStatus().catch(() => {})
  // Arrivée depuis la loupe de la barre du haut (téléphone).
  if (route.query.recherche === '1') {
    await nextTick()
    rechercheRef.value?.focus()
  }
})
</script>

<style scoped>
.ec-head {
  align-items: center;
}

/* ---------- Vue professeur ---------- */

.ec-back {
  margin-bottom: 14px;
}

.ec-aide {
  margin: 0 0 16px !important;
  font-size: 14px;
  color: var(--es-muted);
}

.ec-row--prof {
  flex-wrap: wrap;
}

.ec-row--prof.is-open {
  background: #fbfcfe;
}

button.ec-row__main {
  border: 0;
  background: none;
  font: inherit;
  text-align: left;
  color: inherit;
  cursor: pointer;
}

button.ec-row__main:focus-visible {
  outline: 2px solid var(--es-navy);
  outline-offset: -2px;
}

.ec-row__chev {
  width: 18px;
  height: 18px;
  flex-shrink: 0;
  color: var(--es-muted);
  transition: transform 0.2s ease;
}

.ec-row__chev.is-open {
  transform: rotate(180deg);
}

.ec-row__prof {
  flex-basis: 100%;
  min-width: 0;
  padding: 0 2px 16px 18px;
}

.ec-row__prof :deep(.pc) {
  margin-top: 0;
  background: #fff;
}

@media (max-width: 760px) {
  .ec-row__prof {
    padding: 0 12px 14px;
  }
}

.ec-overall {
  width: min(380px, 100%);
  padding: 14px 16px;
  border: 1px solid var(--es-line);
  border-radius: 14px;
  background: #fff;
}

.ec-overall__top {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  margin-bottom: 8px;
  font-size: 13px;
  font-weight: 600;
  color: var(--es-muted);
}

.ec-overall__top strong {
  font-size: 20px;
  color: var(--es-ink);
}

.ec-overall__legend {
  display: flex;
  flex-wrap: wrap;
  gap: 4px 14px;
  margin-top: 8px;
  font-size: 12px;
  font-weight: 600;
  color: var(--es-muted);
}

.ec-dot {
  display: inline-block;
  width: 8px;
  height: 8px;
  margin-right: 5px;
  border-radius: 50%;
}

.ec-dot--ok {
  background: var(--es-green);
}

.ec-dot--review {
  background: var(--es-orange);
}

/* ---------- Matières, filtres, recherche ---------- */

.ec-subjects {
  display: inline-flex;
  gap: 4px;
  margin-bottom: 16px;
  padding: 4px;
  border-radius: 12px;
  background: var(--es-navy-50);
}

.ec-subject {
  min-height: 38px;
  padding: 0 16px;
  border: 0;
  border-radius: 9px;
  background: transparent;
  font: 600 14px var(--es-font);
  color: var(--es-ink-soft);
  cursor: pointer;
}

.ec-subject.is-active {
  background: #fff;
  color: var(--es-navy);
  box-shadow: 0 1px 3px rgba(16, 24, 40, 0.1);
}

/* Nom complet sur grand écran, nom court sur téléphone (voir nomCourtMatiere). */
.ec-subject__court {
  display: none;
}

/* Téléphone : barre pleine largeur, chaque onglet sur une seule ligne. */
@media (max-width: 640px) {
  .ec-subjects {
    display: flex;
    width: 100%;
  }

  .ec-subject {
    flex: 1 1 auto;
    padding: 0 10px;
    white-space: nowrap;
  }

  .ec-subject__long {
    display: none;
  }

  .ec-subject__court {
    display: inline;
  }
}

.ec-tools {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  margin-bottom: 24px;
}

.ec-filters {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.ec-filter {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  min-height: 38px;
  padding: 0 14px;
  border: 1px solid var(--es-line-strong);
  border-radius: 999px;
  background: #fff;
  font: 600 14px var(--es-font);
  color: var(--es-ink-soft);
  cursor: pointer;
}

.ec-filter:hover {
  border-color: var(--es-navy);
}

.ec-filter.is-active {
  border-color: var(--es-navy);
  background: var(--es-navy);
  color: #fff;
}

.ec-filter__count {
  min-width: 22px;
  padding: 1px 7px;
  border-radius: 999px;
  background: var(--es-bg);
  font-size: 12px;
  color: var(--es-muted);
}

.ec-filter.is-active .ec-filter__count {
  background: rgba(255, 255, 255, 0.2);
  color: #fff;
}

.ec-search {
  position: relative;
  display: flex;
  align-items: center;
  width: min(280px, 100%);
}

.ec-search svg {
  position: absolute;
  left: 12px;
  width: 18px;
  height: 18px;
  color: var(--es-muted);
  pointer-events: none;
}

.ec-search input {
  width: 100%;
  min-height: 40px;
  padding: 0 12px 0 38px;
  border: 1px solid var(--es-line-strong);
  border-radius: 12px;
  background: #fff;
  font: 500 15px var(--es-font);
  color: var(--es-ink);
}

.ec-search input:focus {
  border-color: var(--es-navy);
  outline: 3px solid rgba(27, 60, 142, 0.15);
}

/* ---------- Thèmes et lignes ---------- */

.ec-theme {
  margin-bottom: 28px;
}

.ec-theme__head {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 12px;
}

.ec-theme__title {
  display: flex;
  flex: 1;
  flex-direction: column;
  min-width: 0;
}

.ec-theme__count {
  font-size: 13px;
  font-weight: 600;
  color: var(--es-muted);
}

.ec-theme__progress {
  display: flex;
  align-items: center;
  gap: 10px;
  width: 200px;
  font-size: 13px;
  font-weight: 700;
  color: var(--t);
}

.ec-theme__progress .es-bar {
  flex: 1;
  height: 6px;
  background: var(--t-bg);
}

.ec-theme__fill {
  background: var(--t);
}

.ec-list {
  margin: 0;
  padding: 4px 0;
  list-style: none;
}

.ec-row {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 0 16px 0 0;
}

.ec-row + .ec-row {
  border-top: 1px solid var(--es-line);
}

.ec-row__main {
  display: flex;
  flex: 1;
  align-items: center;
  gap: 14px;
  min-width: 0;
  padding: 14px 8px 14px 18px;
  text-decoration: none;
}

.ec-row__main:hover .ec-row__title {
  color: var(--es-navy);
}

.ec-num {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 34px;
  height: 34px;
  flex-shrink: 0;
  border-radius: 10px;
  background: var(--es-bg);
  font-size: 14px;
  font-weight: 700;
  color: var(--es-muted);
}

.ec-num svg {
  width: 18px;
  height: 18px;
}

.ec-num--progress {
  background: var(--es-navy-50);
  color: var(--es-navy);
}

.ec-num--review {
  background: var(--es-orange-50);
  color: var(--es-orange-700);
}

.ec-num--done {
  background: var(--es-green);
  color: #fff;
}

.ec-row__text {
  display: flex;
  flex: 1;
  flex-direction: column;
  gap: 6px;
  min-width: 0;
}

.ec-row__title {
  font-size: 15px;
  font-weight: 600;
  line-height: 1.35;
  color: var(--es-ink);
  transition: color 0.15s ease;
}

.ec-row__meta {
  display: flex;
  align-items: center;
  gap: 10px;
}

.ec-row__bar {
  width: 140px;
}

.ec-row__count {
  font-size: 12px;
  font-weight: 600;
  color: var(--es-muted);
  white-space: nowrap;
}

.ec-row__lock {
  width: 18px;
  height: 18px;
  flex-shrink: 0;
  color: #98a2b3;
}

.ec-row__actions {
  display: flex;
  gap: 4px;
}

.ec-action {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-height: 34px;
  padding: 0 10px;
  border-radius: 9px;
  font-size: 13px;
  font-weight: 600;
  color: var(--es-ink-soft);
  text-decoration: none;
}

.ec-action svg {
  width: 17px;
  height: 17px;
  color: var(--es-muted);
}

.ec-action:hover {
  background: var(--es-navy-50);
  color: var(--es-navy);
}

.ec-action:hover svg {
  color: var(--es-navy);
}

@media (max-width: 1180px) {
  .ec-action span {
    display: none;
  }
}

@media (max-width: 760px) {
  .ec-head {
    align-items: stretch;
  }

  .ec-overall {
    width: 100%;
  }

  .ec-tools {
    flex-direction: column;
    align-items: stretch;
  }

  /* Tous les filtres visibles d'un coup, sur deux lignes si besoin. Plus de rangée
     qui défile : son fondu à droite cachait la fin de « À commencer » et « Maîtrisés ». */
  .ec-filters {
    flex-wrap: wrap;
    gap: 6px;
  }

  .ec-filter {
    gap: 6px;
    min-height: 36px;
    padding: 0 10px 0 12px;
    font-size: 13px;
  }

  .ec-filter__count {
    min-width: 20px;
    padding: 1px 6px;
    font-size: 11px;
  }

  .ec-search {
    width: 100%;
  }

  .ec-row {
    padding: 0;
  }

  .ec-row__main {
    padding: 14px 14px;
  }

  .ec-row__actions {
    display: none;
  }

  .ec-row__pill {
    display: none;
  }

  .ec-row__bar {
    width: 96px;
  }

  .ec-theme__progress {
    width: 96px;
  }
}
</style>
