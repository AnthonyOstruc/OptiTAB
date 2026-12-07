<template>
  <div class="pf">
    <header class="es-page-head">
      <div>
        <h1 class="es-h1">Mes élèves</h1>
        <p class="es-sub">Le travail de chaque élève, chapitre par chapitre. Ouvrez une fiche pour corriger ses exercices.</p>
      </div>
      <router-link v-if="userStore.isAdmin" to="/admin/professeurs" class="es-btn es-btn--ghost">
        <AcademicCapIcon aria-hidden="true" />
        Gérer les professeurs
      </router-link>
    </header>

    <section class="es-card pf-outils" aria-label="Rechercher et filtrer les élèves">
      <div class="pf-outils__haut">
        <form class="pf-search" role="search" @submit.prevent="charger">
          <MagnifyingGlassIcon aria-hidden="true" />
          <label class="es-sr-only" for="pf-q">Rechercher un élève</label>
          <input
            id="pf-q"
            v-model.trim="f.q"
            type="search"
            :placeholder="userStore.isAdmin ? 'Nom, prénom ou e-mail' : 'Nom ou prénom de l’élève'"
            autocomplete="off"
          />
        </form>

        <div class="pf-seg" role="group" aria-label="Abonnement">
          <button
            v-for="o in ACCES"
            :key="o.valeur"
            type="button"
            class="pf-seg__btn"
            :class="{ 'is-on': f.acces === o.valeur }"
            :aria-pressed="f.acces === o.valeur"
            @click="f.acces = o.valeur"
          >
            {{ o.texte }}
          </button>
        </div>
      </div>

      <!-- Sur téléphone, les filtres secondaires se rangent derrière ce bouton. -->
      <button
        type="button"
        class="pf-ouvrir"
        :class="{ 'is-ouvert': filtresOuverts }"
        :aria-expanded="filtresOuverts"
        aria-controls="pf-champs"
        @click="filtresOuverts = !filtresOuverts"
      >
        <AdjustmentsHorizontalIcon aria-hidden="true" />
        Filtres
        <span v-if="nbSecondaires" class="pf-ouvrir__n">{{ nbSecondaires }}</span>
        <ChevronDownIcon class="pf-ouvrir__chev" aria-hidden="true" />
      </button>

      <div id="pf-champs" class="pf-champs" :class="{ 'is-ouvert': filtresOuverts }">
        <label class="pf-champ" :class="{ 'is-on': f.niveau }">
          <span>Classe</span>
          <select v-model="f.niveau">
            <option value="">Toutes les classes</option>
            <option v-for="n in niveaux" :key="n.id" :value="String(n.id)">{{ n.nom }}</option>
          </select>
        </label>
        <label class="pf-champ" :class="{ 'is-on': f.inscrit }">
          <span>Compte créé</span>
          <select v-model="f.inscrit">
            <option v-for="o in INSCRIT" :key="o.valeur" :value="o.valeur">{{ o.texte }}</option>
          </select>
        </label>
        <label class="pf-champ" :class="{ 'is-on': f.activite }">
          <span>Activité</span>
          <select v-model="f.activite">
            <option v-for="o in ACTIVITE" :key="o.valeur" :value="o.valeur">{{ o.texte }}</option>
          </select>
        </label>
      </div>
    </section>

    <div v-if="loading && !eleves.length" class="es-card pf-list">
      <div v-for="n in 4" :key="n" class="es-skeleton" style="height: 56px; margin: 12px 20px"></div>
    </div>

    <p v-else-if="erreur" class="es-empty"><strong>Impossible de charger les élèves</strong>Vérifiez votre connexion puis rechargez la page.</p>

    <div v-else-if="!eleves.length" class="es-empty pf-vide">
      <strong>{{ nbFiltres ? 'Aucun élève ne correspond' : 'Aucun élève pour l’instant' }}</strong>
      {{ nbFiltres ? 'Essayez une autre recherche ou d’autres filtres.' : 'Les élèves apparaissent ici dès leur inscription.' }}
      <button v-if="nbFiltres" type="button" class="es-btn es-btn--ghost es-btn--sm pf-vide__btn" @click="effacer">
        <XMarkIcon aria-hidden="true" />
        Effacer les filtres
      </button>
    </div>

    <template v-else>
      <div class="pf-bilan">
        <p class="pf-count" aria-live="polite">
          <strong>{{ pluriel(total, 'élève') }}</strong>{{ nbFiltres ? ` ${total > 1 ? 'correspondent' : 'correspond'} à votre sélection` : '' }}
        </p>
        <div class="pf-bilan__actions">
          <button v-if="nbFiltres" type="button" class="pf-effacer" @click="effacer">
            <XMarkIcon aria-hidden="true" />
            Effacer les filtres
          </button>
          <label class="pf-tri">
            <span>Trier par</span>
            <select v-model="f.tri">
              <option v-for="o in TRIS" :key="o.valeur" :value="o.valeur">{{ o.texte }}</option>
            </select>
          </label>
        </div>
      </div>

      <ul class="es-card pf-list" :class="{ 'is-attente': loading }" :aria-busy="loading">
        <li v-for="e in eleves" :key="e.id">
          <router-link :to="`/professeur/eleve/${e.id}`" class="pf-row">
            <span class="pf-avatar" aria-hidden="true">{{ initiales(e.first_name, e.last_name) }}</span>
            <span class="pf-row__id">
              <strong>{{ e.first_name }} {{ e.last_name }}</strong>
              <span>
                <span v-if="e.niveau" class="es-pill es-pill--progress es-pill--plain">{{ e.niveau }}</span>
                <span v-if="e.has_access" class="es-pill es-pill--done" title="Abonnement, pass ou accès offert en cours">Abonné</span>
                <span v-if="e.inscrit_le" class="pf-row__meta">Compte créé le {{ dateCourte(e.inscrit_le) }}</span>
                <span v-if="e.email" class="pf-row__mail">{{ e.email }}</span>
              </span>
            </span>
            <span class="pf-row__stats">
              <template v-if="e.faits">
                <span class="pf-stat pf-stat--ok"><strong>{{ e.acquis }}</strong> acquis</span>
                <span class="pf-stat pf-stat--review"><strong>{{ e.a_revoir }}</strong> à revoir</span>
              </template>
              <span class="pf-row__last">{{ e.derniere_activite ? `Actif ${depuis(e.derniere_activite)}` : 'Pas encore d’exercice' }}</span>
            </span>
            <ChevronRightIcon class="pf-row__chev" aria-hidden="true" />
          </router-link>
        </li>
      </ul>

      <div v-if="total > eleves.length" class="pf-plus">
        <p>{{ eleves.length }} affichés sur {{ total }}</p>
        <button v-if="limite < LIMITE_MAX" type="button" class="es-btn es-btn--ghost es-btn--sm" :disabled="loading" @click="plus">
          Afficher {{ Math.min(PAS, total - eleves.length) }} élèves de plus
        </button>
        <p v-else>Affinez la recherche ou les filtres pour voir les autres.</p>
      </div>
    </template>
  </div>
</template>

<script setup>
import { computed, onBeforeUnmount, onMounted, reactive, ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import {
  AcademicCapIcon,
  AdjustmentsHorizontalIcon,
  ChevronDownIcon,
  ChevronRightIcon,
  MagnifyingGlassIcon,
  XMarkIcon,
} from '@heroicons/vue/24/outline'
import { getEleves } from '@/api/professeur'
import { useUserStore } from '@/stores/user'
import { depuis, initiales, pluriel } from '@/utils/espaceFormat'

const ACCES = [
  { valeur: '', texte: 'Tous' },
  { valeur: 'actif', texte: 'Abonnés' },
  { valeur: 'sans', texte: 'Non abonnés' },
]
const INSCRIT = [
  { valeur: '', texte: 'Toutes les dates' },
  { valeur: '7', texte: 'Moins de 7 jours' },
  { valeur: '30', texte: 'Moins de 30 jours' },
  { valeur: '365', texte: 'Moins d’un an' },
]
const ACTIVITE = [
  { valeur: '', texte: 'Tous les élèves' },
  { valeur: '7', texte: 'Actifs ces 7 jours' },
  { valeur: '30', texte: 'Actifs ces 30 jours' },
  { valeur: 'inactifs', texte: 'Inactifs depuis 30 jours' },
  { valeur: 'jamais', texte: 'Aucun exercice fait' },
]
const TRIS = [
  { valeur: 'activite', texte: 'Dernière activité' },
  { valeur: 'inscription', texte: 'Date de création' },
  { valeur: 'nom', texte: 'Ordre alphabétique' },
  { valeur: 'exercices', texte: 'Exercices faits' },
]
const PAS = 60
const LIMITE_MAX = 300

const userStore = useUserStore()
const route = useRoute()
const router = useRouter()

// Les filtres sont gardés dans l'adresse : on les retrouve en revenant d'une fiche élève.
const lire = (cle, liste) => {
  const v = String(route.query[cle] ?? '')
  return liste.some((o) => o.valeur === v) ? v : liste[0].valeur
}
const f = reactive({
  q: String(route.query.q ?? '').slice(0, 100),
  acces: lire('acces', ACCES),
  niveau: /^\d+$/.test(String(route.query.niveau ?? '')) ? String(route.query.niveau) : '',
  inscrit: lire('inscrit', INSCRIT),
  activite: lire('activite', ACTIVITE),
  tri: lire('tri', TRIS),
})

const loading = ref(true)
const erreur = ref(false)
const eleves = ref([])
const total = ref(0)
const niveaux = ref([])
const limite = ref(PAS)

const nbFiltres = computed(() => ['q', 'acces', 'niveau', 'inscrit', 'activite'].filter((cle) => f[cle]).length)
const nbSecondaires = computed(() => ['niveau', 'inscrit', 'activite'].filter((cle) => f[cle]).length)
// Téléphone : panneau ouvert d'emblée si l'un de ses filtres est déjà choisi.
const filtresOuverts = ref(nbSecondaires.value > 0)

const dateCourte = (iso) => new Date(iso).toLocaleDateString('fr-FR', { day: 'numeric', month: 'short', year: 'numeric' })

function memoriserDansLAdresse() {
  const query = { ...route.query }
  for (const cle of Object.keys(f)) {
    const defaut = cle === 'tri' ? TRIS[0].valeur : ''
    if (f[cle] && f[cle] !== defaut) query[cle] = f[cle]
    else delete query[cle]
  }
  router.replace({ query }).catch(() => {})
}

let demande = 0
async function charger() {
  const numero = ++demande
  loading.value = true
  erreur.value = false
  try {
    const res = await getEleves({ ...f, limite: limite.value })
    if (numero !== demande) return
    const data = res?.data?.data || {}
    eleves.value = data.eleves || []
    total.value = data.total || 0
    if (Array.isArray(data.niveaux)) niveaux.value = data.niveaux
  } catch {
    if (numero !== demande) return
    erreur.value = true
  } finally {
    if (numero === demande) loading.value = false
  }
}

function relancer() {
  limite.value = PAS
  memoriserDansLAdresse()
  charger()
}

function plus() {
  limite.value = Math.min(limite.value + PAS, LIMITE_MAX)
  charger()
}

function effacer() {
  clearTimeout(minuteur)
  Object.assign(f, { q: '', acces: '', niveau: '', inscrit: '', activite: '' })
}

// Recherche au fil de la frappe, sans demander à chaque lettre ; les autres filtres s'appliquent tout de suite.
let minuteur = null
watch(
  () => ({ ...f }),
  (nouveau, ancien) => {
    clearTimeout(minuteur)
    const seuleLaRecherche = Object.keys(nouveau).every((cle) => cle === 'q' || nouveau[cle] === ancien[cle])
    if (seuleLaRecherche) minuteur = setTimeout(relancer, 300)
    else relancer()
  },
)

onMounted(charger)
onBeforeUnmount(() => clearTimeout(minuteur))
</script>

<style scoped>
/* ---------- Recherche et filtres ---------- */

.pf-outils {
  display: flex;
  flex-direction: column;
  gap: 14px;
  margin-bottom: 16px;
  padding: 16px;
}

.pf-outils__haut {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 12px;
}

.pf-search {
  position: relative;
  display: flex;
  flex: 1 1 320px;
  align-items: center;
  min-width: 0;
}

.pf-search svg {
  position: absolute;
  left: 14px;
  width: 20px;
  height: 20px;
  color: var(--es-muted);
  pointer-events: none;
}

.pf-search input {
  width: 100%;
  min-height: 48px;
  padding: 0 16px 0 44px;
  border: 1px solid var(--es-line-strong);
  border-radius: 12px;
  background: #fff;
  font: 500 16px var(--es-font) !important;
  color: var(--es-ink);
}

.pf-search input:focus-visible {
  outline: 2px solid var(--es-navy);
  outline-offset: 1px;
}

.pf-seg {
  display: inline-flex;
  flex-shrink: 0;
  gap: 4px;
  padding: 4px;
  border-radius: 12px;
  background: var(--es-navy-50);
}

.pf-seg__btn {
  min-height: 40px;
  padding: 0 14px;
  border: 0;
  border-radius: 9px;
  background: transparent;
  font: 600 14px var(--es-font);
  color: var(--es-ink-soft);
  white-space: nowrap;
  cursor: pointer;
}

.pf-seg__btn:hover {
  color: var(--es-navy);
}

.pf-seg__btn.is-on {
  background: #fff;
  color: var(--es-navy);
  box-shadow: var(--es-shadow);
}

/* Bouton « Filtres » : téléphone seulement. */
.pf-ouvrir {
  display: none;
}

/* « Activité » a les libellés les plus longs : un peu plus de place pour rester lisible sur tablette. */
.pf-champs {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1fr) minmax(0, 1.2fr);
  gap: 12px;
}

.pf-champ {
  display: flex;
  flex-direction: column;
  gap: 6px;
  min-width: 0;
}

.pf-champ > span {
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  color: var(--es-muted);
}

.pf-champ select,
.pf-tri select {
  width: 100%;
  min-height: 44px;
  padding: 0 36px 0 12px;
  border: 1px solid var(--es-line-strong);
  border-radius: 10px;
  background: #fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20' fill='%23667085'%3E%3Cpath fill-rule='evenodd' d='M5.23 7.21a.75.75 0 0 1 1.06.02L10 11.17l3.71-3.94a.75.75 0 1 1 1.08 1.04l-4.25 4.5a.75.75 0 0 1-1.08 0l-4.25-4.5a.75.75 0 0 1 .02-1.06Z' clip-rule='evenodd'/%3E%3C/svg%3E") no-repeat right 10px center / 18px;
  font: 500 15px var(--es-font);
  color: var(--es-ink);
  text-overflow: ellipsis;
  cursor: pointer;
  appearance: none;
}

.pf-champ select:hover,
.pf-tri select:hover {
  border-color: var(--es-navy);
}

.pf-champ select:focus-visible,
.pf-tri select:focus-visible {
  outline: 2px solid var(--es-navy);
  outline-offset: 1px;
}

.pf-tri {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  font-size: 14px;
  color: var(--es-muted);
  white-space: nowrap;
}

.pf-tri select {
  width: auto;
  min-height: 38px;
  font-size: 14px;
  font-weight: 600;
  color: var(--es-ink);
}

.pf-champ.is-on select {
  border-color: var(--es-navy);
  background-color: var(--es-navy-50);
  font-weight: 600;
  color: var(--es-navy);
}

/* ---------- Résultat ---------- */

.pf-bilan {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 6px 12px;
  margin-bottom: 10px;
}

.pf-bilan__actions {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 6px 18px;
  margin-left: auto;
}

.pf-count {
  font-size: 14px;
  color: var(--es-muted);
}

.pf-count strong {
  color: var(--es-ink);
}

.pf-effacer {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-height: 36px;
  padding: 0 4px;
  border: 0;
  background: none;
  font: 600 14px var(--es-font);
  color: var(--es-navy);
  cursor: pointer;
}

.pf-effacer:hover {
  text-decoration: underline;
}

.pf-effacer svg {
  width: 16px;
  height: 16px;
}

.pf-vide {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.pf-vide__btn {
  margin-top: 14px;
}

.pf-list {
  margin: 0;
  padding: 4px 0;
  list-style: none;
  transition: opacity 0.15s ease;
}

.pf-list.is-attente {
  opacity: 0.55;
}

.pf-list li + li {
  border-top: 1px solid var(--es-line);
}

.pf-row {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 14px 20px;
  color: inherit;
  text-decoration: none;
}

.pf-row:hover {
  background: var(--es-bg);
}

.pf-row:focus-visible {
  outline: 2px solid var(--es-navy);
  outline-offset: -2px;
}

.pf-avatar {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 44px;
  height: 44px;
  flex-shrink: 0;
  border-radius: 14px;
  background: var(--es-navy);
  font-size: 15px;
  font-weight: 700;
  color: #fff;
}

.pf-row__id {
  display: flex;
  flex: 1;
  flex-direction: column;
  gap: 4px;
  min-width: 0;
}

.pf-row__id strong {
  overflow: hidden;
  font-size: 16px;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.pf-row__id > span {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 4px 10px;
}

.pf-row__meta {
  font-size: 13px;
  color: var(--es-muted);
}

.pf-row__mail {
  flex-basis: 100%;
  overflow: hidden;
  font-size: 13px;
  color: var(--es-muted);
  text-overflow: ellipsis;
  white-space: nowrap;
}

.pf-row__stats {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: flex-end;
  gap: 4px 14px;
  font-size: 13px;
  color: var(--es-muted);
}

.pf-stat strong {
  font-size: 15px;
}

.pf-stat--ok strong {
  color: var(--es-green-700);
}

.pf-stat--review strong {
  color: var(--es-orange-700);
}

.pf-row__last {
  min-width: 150px;
  text-align: right;
}

.pf-row__chev {
  width: 18px;
  height: 18px;
  flex-shrink: 0;
  color: var(--es-muted);
}

.pf-plus {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
  margin-top: 16px;
  font-size: 14px;
  color: var(--es-muted);
}

@media (max-width: 760px) {
  .pf-outils {
    gap: 12px;
    padding: 14px;
  }

  .pf-search {
    flex-basis: 100%;
  }

  .pf-seg {
    display: flex;
    width: 100%;
  }

  .pf-seg__btn {
    flex: 1;
    padding: 0 8px;
  }

  .pf-ouvrir {
    display: flex;
    align-items: center;
    gap: 8px;
    width: 100%;
    min-height: 44px;
    padding: 0 12px;
    border: 1px solid var(--es-line-strong);
    border-radius: 10px;
    background: #fff;
    font: 600 15px var(--es-font);
    color: var(--es-navy);
    cursor: pointer;
  }

  .pf-ouvrir svg {
    width: 20px;
    height: 20px;
    flex-shrink: 0;
  }

  .pf-ouvrir__n {
    min-width: 22px;
    padding: 2px 7px;
    border-radius: 999px;
    background: var(--es-navy);
    font-size: 12px;
    text-align: center;
    color: #fff;
  }

  .pf-ouvrir__chev {
    margin-left: auto;
    transition: transform 0.15s ease;
  }

  .pf-ouvrir.is-ouvert .pf-ouvrir__chev {
    transform: rotate(180deg);
  }

  .pf-champs {
    display: none;
    grid-template-columns: minmax(0, 1fr);
    gap: 12px;
  }

  .pf-champs.is-ouvert {
    display: grid;
  }

  .pf-champ select,
  .pf-tri select {
    font-size: 16px;
  }

  .pf-bilan__actions {
    justify-content: space-between;
    width: 100%;
  }

  .pf-row {
    flex-wrap: wrap;
    gap: 10px 12px;
    padding: 14px 16px;
  }

  .pf-row__stats {
    order: 3;
    flex-basis: 100%;
    justify-content: flex-start;
    padding-left: 56px;
  }

  .pf-row__last {
    min-width: 0;
    text-align: left;
  }
}
</style>
