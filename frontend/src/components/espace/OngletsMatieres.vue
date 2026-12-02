<template>
  <!-- Onglets des matières (seulement s'il y en a plusieurs) : pages Chapitres et Bulletin -->
  <div v-if="liste.length > 1" ref="barre" class="mat-onglets" role="tablist" aria-label="Matière">
    <button
      v-for="(m, i) in liste"
      :key="m.id"
      type="button"
      role="tab"
      :aria-selected="modelValue === m.id"
      :tabindex="modelValue === m.id ? 0 : -1"
      :class="['mat-onglet', { 'is-active': modelValue === m.id }]"
      @click="choisir(m.id)"
      @keydown="clavier($event, i)"
    >
      <span class="mat-onglet__long">{{ m.nom }}</span>
      <span class="mat-onglet__court">{{ m.court }}</span>
    </button>
  </div>
</template>

<script setup>
import { computed, nextTick, ref } from 'vue'

const props = defineProps({
  // [{ id, nom }] dans l'ordre du programme (voir useMatiereActive)
  matieres: { type: Array, default: () => [] },
  modelValue: { type: [Number, String], default: null }
})
const emit = defineEmits(['update:modelValue'])
const barre = ref(null)

// Nom court sur téléphone, pour que chaque onglet tienne sur une ligne.
// « PC » seulement quand trois matières se partagent la largeur (Terminale avec
// l'option maths expertes) ; avec deux matières, « Physique-chimie » tient.
function nomCourt(nom, nombre) {
  const n = nom || ''
  if (/expert/i.test(n)) return 'Maths expertes'
  if (/^math/i.test(n)) return 'Maths'
  if (/physique/i.test(n)) return nombre > 2 ? 'PC' : 'Physique-chimie'
  return n
}
const liste = computed(() => props.matieres.map((m) => ({ ...m, court: nomCourt(m.nom, props.matieres.length) })))

function choisir(id) {
  if (id !== props.modelValue) emit('update:modelValue', id)
}

// Flèches gauche / droite, Début et Fin : passer d'un onglet à l'autre au clavier.
async function clavier(e, i) {
  const n = liste.value.length
  const cible = { ArrowRight: (i + 1) % n, ArrowLeft: (i - 1 + n) % n, Home: 0, End: n - 1 }[e.key]
  if (cible === undefined) return
  e.preventDefault()
  choisir(liste.value[cible].id)
  await nextTick()
  barre.value?.querySelectorAll('[role="tab"]')[cible]?.focus()
}
</script>

<style scoped>
.mat-onglets {
  display: inline-flex;
  gap: 4px;
  padding: 4px;
  border-radius: 12px;
  background: var(--es-navy-50);
}

.mat-onglet {
  min-height: 38px;
  padding: 0 16px;
  border: 0;
  border-radius: 9px;
  background: transparent;
  font: 600 14px var(--es-font);
  color: var(--es-ink-soft);
  cursor: pointer;
  transition: background-color 0.15s, color 0.15s;
}

.mat-onglet:hover:not(.is-active) {
  color: var(--es-navy);
}

.mat-onglet:focus-visible {
  outline: 2px solid var(--es-navy);
  outline-offset: 1px;
}

.mat-onglet.is-active {
  background: #fff;
  color: var(--es-navy);
  box-shadow: 0 1px 3px rgba(16, 24, 40, 0.1);
}

/* Nom complet sur grand écran, nom court sur téléphone (voir nomCourt). */
.mat-onglet__court {
  display: none;
}

/* Téléphone : barre pleine largeur, chaque onglet sur une seule ligne. */
@media (max-width: 640px) {
  .mat-onglets {
    display: flex;
    width: 100%;
  }

  .mat-onglet {
    flex: 1 1 auto;
    padding: 0 10px;
    white-space: nowrap;
  }

  .mat-onglet__long {
    display: none;
  }

  .mat-onglet__court {
    display: inline;
  }
}

@media print {
  .mat-onglets {
    display: none;
  }
}
</style>
