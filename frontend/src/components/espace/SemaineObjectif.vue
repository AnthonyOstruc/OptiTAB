<template>
  <ol class="so" :aria-label="`Cette semaine : objectif du jour atteint ${atteints} jour${atteints > 1 ? 's' : ''} sur 7`">
    <li v-for="j in semaine" :key="j.jour" :class="['so-j', etatJour(j)]" :title="infoJour(j)">
      <span class="so-j__pastille" aria-hidden="true"><CheckIcon v-if="j.atteint" /></span>
      <span class="so-j__lettre" aria-hidden="true">{{ lettre(j.jour) }}</span>
    </li>
  </ol>
</template>

<script setup>
import { computed } from 'vue'
import { CheckIcon } from '@heroicons/vue/24/outline'

// La semaine du lundi au dimanche : vert = objectif du jour atteint, cercle bleu =
// aujourd'hui, pointillés = jours à venir.
const props = defineProps({
  semaine: { type: Array, default: () => [] }
})

const LETTRES = ['D', 'L', 'M', 'M', 'J', 'V', 'S']
const JOURS = ['dimanche', 'lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi']
const date = (iso) => new Date(`${iso}T12:00:00`)
const lettre = (iso) => LETTRES[date(iso).getDay()]
const atteints = computed(() => props.semaine.filter((j) => j.atteint).length)

function etatJour(j) {
  if (j.atteint) return 'is-atteint'
  if (j.aujourd_hui) return 'is-aujourdhui'
  if (j.futur) return 'is-futur'
  return 'is-manque'
}
function infoJour(j) {
  const nom = JOURS[date(j.jour).getDay()]
  if (j.atteint) return `${nom} : objectif atteint (${j.xp} XP)`
  if (j.futur) return nom
  return `${nom} : ${j.xp} XP${j.aujourd_hui ? ' pour l’instant' : ''}`
}
</script>

<style scoped>
.so {
  display: grid;
  grid-template-columns: repeat(7, minmax(0, 1fr));
  gap: 4px;
  margin: 0;
  padding: 0;
  list-style: none;
}

.so-j {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 5px;
  cursor: default;
}

.so-j__pastille {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 30px;
  height: 30px;
  border: 2px solid var(--es-line);
  border-radius: 50%;
  background: #fff;
  color: #fff;
}

.so-j__pastille svg {
  width: 16px;
  height: 16px;
  stroke-width: 2.5;
}

.so-j__lettre {
  font-size: 11px;
  font-weight: 700;
  color: var(--es-muted);
}

.so-j.is-atteint .so-j__pastille {
  border-color: var(--es-green);
  background: var(--es-green);
}

.so-j.is-aujourdhui .so-j__pastille {
  border-color: var(--es-navy);
  box-shadow: 0 0 0 3px var(--es-navy-50);
}

.so-j.is-aujourdhui .so-j__lettre {
  color: var(--es-navy);
}

.so-j.is-manque .so-j__pastille {
  background: var(--es-bg);
}

.so-j.is-futur .so-j__pastille {
  border-style: dashed;
}
</style>
