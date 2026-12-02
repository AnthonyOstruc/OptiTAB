<template>
  <section v-if="a" :class="['es-card', 'oj', { 'oj--suivi': suivi }]" :aria-labelledby="idTitre">
    <div class="es-card__head">
      <h2 :id="idTitre" class="es-h2">{{ suivi ? 'Régularité' : 'Objectif du jour' }}</h2>
      <span v-if="a.serie > 0" class="oj-serie" :title="infoSerie">
        <FireIcon aria-hidden="true" />
        {{ a.serie }} {{ a.serie > 1 ? 'jours' : 'jour' }}
      </span>
    </div>

    <div class="es-card__body oj-corps">
      <!-- Élève : l'objectif d'aujourd'hui -->
      <div v-if="!suivi" class="oj-jour">
        <ProgressRing
          :value="Math.min(a.xp_jour, a.objectif)"
          :max="a.objectif"
          :size="88"
          :epaisseur="8"
          :class="['oj-anneau', { 'is-atteint': a.objectif_atteint }]"
        >
          <CheckIcon v-if="a.objectif_atteint" class="oj-anneau__ok" aria-hidden="true" />
          <template v-else>
            <strong class="oj-anneau__xp">{{ a.xp_jour }}</strong>
            <span class="oj-anneau__sur">/ {{ a.objectif }} XP</span>
          </template>
        </ProgressRing>
        <p class="oj-texte">
          <strong>{{ message.titre }}</strong>
          <span>{{ message.texte }}</span>
        </p>
      </div>

      <!-- Parent, professeur : la semaine en une phrase -->
      <p v-else class="oj-resume">
        <strong>{{ a.jours_atteints_semaine }}</strong>
        {{ a.jours_atteints_semaine > 1 ? 'jours' : 'jour' }} sur 7 avec l’objectif du jour atteint
        <span class="oj-resume__aide">({{ a.objectif }} XP de travail par jour)</span>
      </p>

      <!-- La semaine, du lundi au dimanche -->
      <SemaineObjectif :semaine="a.semaine" />

      <!-- Niveau -->
      <div class="oj-niveau">
        <div class="oj-niveau__ligne">
          <strong>Niveau {{ a.niveau.numero }} · {{ a.niveau.nom }}</strong>
          <span>{{ a.niveau.xp_restants }} XP avant le niveau {{ a.niveau.numero + 1 }}</span>
        </div>
        <span class="es-bar oj-niveau__barre" role="progressbar" :aria-valuenow="a.niveau.progression" aria-valuemin="0" aria-valuemax="100" :aria-label="`Progression vers le niveau ${a.niveau.numero + 1}`">
          <span class="es-bar__ok" :style="{ width: `${a.niveau.progression}%` }"></span>
        </span>
      </div>

      <!-- Badges -->
      <ul v-if="badges.length" class="oj-badges">
        <li v-for="b in badges" :key="b.cle" :title="b.info">
          <StarIcon aria-hidden="true" />{{ b.texte }}
        </li>
      </ul>
    </div>
  </section>
</template>

<script setup>
import { computed } from 'vue'
import { CheckIcon } from '@heroicons/vue/24/outline'
import { FireIcon, StarIcon } from '@heroicons/vue/20/solid'
import ProgressRing from './ProgressRing.vue'
import SemaineObjectif from './SemaineObjectif.vue'

// Objectif du jour, série, semaine, niveau et badges (barème dans backend/users/xp.py).
// Élève : l'objectif d'aujourd'hui ; `suivi` (parent, professeur) : la semaine.
const props = defineProps({
  assiduite: { type: Object, default: null },
  suivi: { type: Boolean, default: false },
  prenom: { type: String, default: '' }
})

const idTitre = `oj-${Math.random().toString(36).slice(2, 8)}`
const a = computed(() => (props.assiduite && Array.isArray(props.assiduite.semaine) && props.assiduite.niveau ? props.assiduite : null))

const infoSerie = computed(() => {
  const s = a.value
  const debut = `Objectif du jour atteint ${s.serie} jour${s.serie > 1 ? 's' : ''} de suite.`
  const joker = s.joker_disponible
    ? ' Un jour manqué par semaine est pardonné : le joker est disponible.'
    : ' Joker déjà utilisé cette semaine.'
  return `${debut}${joker}${s.meilleure_serie > s.serie ? ` Record : ${s.meilleure_serie} jours.` : ''}`
})

const message = computed(() => {
  const s = a.value
  const reste = Math.max(0, s.objectif - s.xp_jour)
  if (s.objectif_atteint) {
    return {
      titre: 'Objectif atteint !',
      texte: s.serie > 1 ? `${s.serie} jours de suite. Reviens demain pour continuer.` : 'Reviens demain pour lancer ta série.'
    }
  }
  if (!s.xp_jour) return { titre: `Ton objectif : ${s.objectif} XP`, texte: 'Un quiz de chapitre ou quelques exercices compris suffisent.' }
  return { titre: `Encore ${reste} XP`, texte: 'Un quiz ou quelques exercices compris et c’est gagné.' }
})

// Badges regroupés : « 2 chapitres maîtrisés », puis la plus longue série obtenue
const badges = computed(() => {
  const liste = a.value?.badges || []
  const chapitres = liste.filter((b) => b.type === 'chapitre')
  const series = liste.filter((b) => b.type === 'serie')
  const sortie = []
  if (chapitres.length) {
    sortie.push({
      cle: 'chapitres',
      texte: chapitres.length > 1 ? `${chapitres.length} chapitres maîtrisés` : 'Chapitre maîtrisé',
      info: chapitres.map((b) => b.detail).join(' · ')
    })
  }
  if (series.length) {
    const b = series[series.length - 1]
    sortie.push({ cle: b.cle, texte: b.titre, info: b.detail })
  }
  return sortie
})
</script>

<style scoped>
.oj-serie {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  height: 28px;
  padding: 0 10px;
  border-radius: 999px;
  background: var(--es-orange-50);
  font-size: 13px;
  font-weight: 700;
  color: var(--es-orange-700);
  white-space: nowrap;
  cursor: default;
}

.oj-serie svg {
  width: 16px;
  height: 16px;
}

.oj-corps {
  display: grid;
  gap: 16px;
}

/* Aujourd'hui */
.oj-jour {
  display: flex;
  align-items: center;
  gap: 16px;
}

.oj-anneau :deep(.ring__fill) {
  stroke: var(--es-navy);
}

.oj-anneau.is-atteint :deep(.ring__fill) {
  stroke: var(--es-green);
}

.oj-anneau__xp {
  font-size: 24px;
  font-weight: 700;
  line-height: 1;
}

.oj-anneau__sur {
  margin-top: 2px;
  font-size: 11px;
  font-weight: 600;
  color: var(--es-muted);
}

.oj-anneau__ok {
  width: 34px;
  height: 34px;
  color: var(--es-green-700);
}

.oj-texte {
  display: flex;
  flex-direction: column;
  gap: 4px;
  min-width: 0;
  font-size: 13px;
  line-height: 1.45;
  color: var(--es-muted);
}

.oj-texte strong {
  font-size: 16px;
  color: var(--es-ink);
}

.oj-resume {
  font-size: 14px;
  line-height: 1.5;
  color: var(--es-ink-soft);
}

.oj-resume strong {
  font-size: 20px;
  color: var(--es-ink);
}

.oj-resume__aide {
  display: block;
  font-size: 12px;
  color: var(--es-muted);
}

/* Niveau */
.oj-niveau {
  display: grid;
  gap: 6px;
  padding-top: 14px;
  border-top: 1px solid var(--es-line);
}

.oj-niveau__ligne {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  justify-content: space-between;
  gap: 2px 12px;
  font-size: 12px;
  font-weight: 600;
  color: var(--es-muted);
}

.oj-niveau__ligne strong {
  font-size: 14px;
  color: var(--es-ink);
}

.oj-niveau__barre .es-bar__ok {
  background: var(--es-navy);
}

/* Badges */
.oj-badges {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin: 0;
  padding: 0;
  list-style: none;
}

.oj-badges li {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  padding: 4px 10px;
  border-radius: 999px;
  background: var(--es-green-50);
  font-size: 12px;
  font-weight: 700;
  color: var(--es-green-700);
  cursor: default;
}

.oj-badges svg {
  width: 15px;
  height: 15px;
}
</style>
