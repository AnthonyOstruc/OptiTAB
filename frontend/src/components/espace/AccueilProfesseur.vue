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

    <form class="pf-search" role="search" @submit.prevent="charger">
      <MagnifyingGlassIcon aria-hidden="true" />
      <label class="es-sr-only" for="pf-q">Rechercher un élève</label>
      <input id="pf-q" v-model.trim="recherche" type="search" :placeholder="userStore.isAdmin ? 'Rechercher un élève (nom, prénom ou e-mail)' : 'Rechercher un élève (nom ou prénom)'" autocomplete="off" />
    </form>

    <div v-if="loading && !eleves.length" class="es-card pf-list">
      <div v-for="n in 4" :key="n" class="es-skeleton" style="height: 56px; margin: 12px 20px"></div>
    </div>

    <p v-else-if="erreur" class="es-empty"><strong>Impossible de charger les élèves</strong>Vérifiez votre connexion puis rechargez la page.</p>

    <p v-else-if="!eleves.length" class="es-empty">
      <strong>{{ recherche ? 'Aucun élève trouvé' : 'Aucun élève pour l’instant' }}</strong>
      {{ recherche ? 'Essayez un autre nom ou une autre adresse.' : 'Les élèves apparaissent ici dès leur inscription.' }}
    </p>

    <template v-else>
      <p class="pf-count">
        {{ pluriel(total, 'élève') }}<template v-if="total > eleves.length"> · les {{ eleves.length }} plus récemment actifs sont affichés, utilisez la recherche pour les autres</template>
      </p>
      <ul class="es-card pf-list">
        <li v-for="e in eleves" :key="e.id">
          <router-link :to="`/professeur/eleve/${e.id}`" class="pf-row">
            <span class="pf-avatar" aria-hidden="true">{{ initiales(e.first_name, e.last_name) }}</span>
            <span class="pf-row__id">
              <strong>{{ e.first_name }} {{ e.last_name }}</strong>
              <span>
                <span v-if="e.niveau" class="es-pill es-pill--progress es-pill--plain">{{ e.niveau }}</span>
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
    </template>
  </div>
</template>

<script setup>
import { onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { AcademicCapIcon, ChevronRightIcon, MagnifyingGlassIcon } from '@heroicons/vue/24/outline'
import { getEleves } from '@/api/professeur'
import { useUserStore } from '@/stores/user'
import { depuis, initiales, pluriel } from '@/utils/espaceFormat'

const userStore = useUserStore()

const loading = ref(true)
const erreur = ref(false)
const eleves = ref([])
const total = ref(0)
const recherche = ref('')

let demande = 0
async function charger() {
  const numero = ++demande
  loading.value = true
  erreur.value = false
  try {
    const res = await getEleves(recherche.value)
    if (numero !== demande) return
    eleves.value = res?.data?.data?.eleves || []
    total.value = res?.data?.data?.total || 0
  } catch {
    if (numero !== demande) return
    erreur.value = true
  } finally {
    if (numero === demande) loading.value = false
  }
}

// Recherche au fil de la frappe, sans demander à chaque lettre.
let minuteur = null
watch(recherche, () => {
  clearTimeout(minuteur)
  minuteur = setTimeout(charger, 300)
})

onMounted(charger)
onBeforeUnmount(() => clearTimeout(minuteur))
</script>

<style scoped>
.pf-search {
  position: relative;
  display: flex;
  align-items: center;
  margin-bottom: 14px;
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

.pf-count {
  margin: 0 0 10px !important;
  font-size: 14px;
  color: var(--es-muted);
}

.pf-list {
  margin: 0;
  padding: 4px 0;
  list-style: none;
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

.pf-row__mail {
  overflow: hidden;
  font-size: 13px;
  color: var(--es-muted);
  text-overflow: ellipsis;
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

@media (max-width: 760px) {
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
