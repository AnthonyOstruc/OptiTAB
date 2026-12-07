<template>
  <div class="ch" :class="{ 'is-open': ouvert }">
    <button
      :id="id"
      type="button"
      class="ch-champ"
      :class="{ 'is-empty': !modelValue }"
      :aria-expanded="ouvert"
      :aria-controls="`${id}-panneau`"
      @click="ouvert = !ouvert"
    >
      <ClockIcon class="ch-champ__ico" aria-hidden="true" />
      <span class="ch-champ__txt">{{ modelValue ? texte(modelValue) : placeholder }}</span>
      <ChevronDownIcon class="ch-champ__chev" aria-hidden="true" />
    </button>

    <div v-if="ouvert" :id="`${id}-panneau`" class="ch-panneau" role="dialog" :aria-label="`Choisir ${label.toLowerCase()}`" @keydown.esc.stop="fermer">
      <p class="ch-titre">Heure</p>
      <div class="ch-heures" role="group" aria-label="Heure">
        <button
          v-for="h in heures"
          :key="h"
          type="button"
          class="ch-case"
          :class="{ 'is-on': h === heureChoisie }"
          :aria-pressed="h === heureChoisie"
          @click="choisirHeure(h)"
        >
          {{ h }} h
        </button>
      </div>
      <p class="ch-titre">Minutes</p>
      <div class="ch-minutes" role="group" aria-label="Minutes">
        <button
          v-for="m in MINUTES"
          :key="m"
          type="button"
          class="ch-case"
          :class="{ 'is-on': m === minuteChoisie && heureChoisie !== null }"
          :aria-pressed="m === minuteChoisie && heureChoisie !== null"
          :disabled="heureChoisie === null"
          @click="choisirMinute(m)"
        >
          {{ m }}
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
// Choix d'une heure de début sans le champ natif (« hh:mm » peu lisible et
// différent d'un téléphone à l'autre) : une grille d'heures, puis les minutes
// par quart d'heure. Valeur : « HH:MM » (ou '').
import { computed, ref } from 'vue'
import { ChevronDownIcon, ClockIcon } from '@heroicons/vue/24/outline'

const props = defineProps({
  modelValue: { type: String, default: '' },
  id: { type: String, required: true },
  label: { type: String, default: 'l’heure' },
  placeholder: { type: String, default: 'Choisir l’heure' },
  debut: { type: Number, default: 7 },
  fin: { type: Number, default: 22 }
})
const emit = defineEmits(['update:modelValue'])

const MINUTES = ['00', '15', '30', '45']
const heures = computed(() => Array.from({ length: props.fin - props.debut + 1 }, (_, i) => props.debut + i))

const ouvert = ref(false)
const heureChoisie = computed(() => (props.modelValue ? Number(props.modelValue.split(':')[0]) : null))
const minuteChoisie = computed(() => (props.modelValue ? props.modelValue.split(':')[1] : '00'))

const texte = (valeur) => {
  const [h, m] = valeur.split(':')
  return `${Number(h)} h ${m}`
}

const emettre = (h, m) => emit('update:modelValue', `${String(h).padStart(2, '0')}:${m}`)

// L'heure seule suffit (minutes à 00) ; choisir les minutes referme.
function choisirHeure(h) {
  const m = MINUTES.includes(minuteChoisie.value) ? minuteChoisie.value : '00'
  emettre(h, m)
}

function choisirMinute(m) {
  emettre(heureChoisie.value, m)
  fermer()
}

function fermer() {
  ouvert.value = false
  document.getElementById(props.id)?.focus()
}
</script>

<style scoped>
.ch {
  --ch-navy: var(--es-navy, #1b3c8e);
  --ch-navy-50: var(--es-navy-50, #eef1f8);
  --ch-line: var(--es-line-strong, #cbd5e1);
  --ch-ink: var(--es-ink, #0f172a);
  --ch-muted: var(--es-muted, #64748b);
}

.ch-champ {
  display: flex;
  align-items: center;
  gap: 10px;
  width: 100%;
  min-height: 48px;
  padding: 0 14px;
  border: 1px solid var(--ch-line);
  border-radius: 12px;
  background: #fff;
  font-family: inherit;
  font-size: 15px;
  font-weight: 600;
  color: var(--ch-ink);
  text-align: left;
  cursor: pointer;
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

.ch-champ:hover,
.is-open .ch-champ {
  border-color: var(--ch-navy);
}

.is-open .ch-champ {
  box-shadow: 0 0 0 3px rgba(27, 60, 142, 0.12);
}

.ch-champ.is-empty {
  font-weight: 500;
  color: var(--ch-muted);
}

.ch-champ__ico {
  width: 20px;
  height: 20px;
  flex-shrink: 0;
  color: var(--ch-navy);
}

.ch-champ__txt {
  flex: 1;
  min-width: 0;
  white-space: nowrap;
}

.ch-champ__chev {
  width: 18px;
  height: 18px;
  flex-shrink: 0;
  color: var(--ch-muted);
  transition: transform 0.2s ease;
}

.is-open .ch-champ__chev {
  transform: rotate(180deg);
}

.ch-panneau {
  margin-top: 8px;
  padding: 14px;
  border: 1px solid var(--es-line, #e3e7ef);
  border-radius: 14px;
  background: #fff;
  box-shadow: 0 12px 32px rgba(18, 42, 102, 0.12);
}

.ch-titre {
  margin: 0 0 8px;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--ch-muted);
}

.ch-heures {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 6px;
  margin-bottom: 14px;
}

.ch-minutes {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 6px;
}

.ch-case {
  min-height: 40px;
  border: 1px solid var(--es-line, #e3e7ef);
  border-radius: 10px;
  background: #fff;
  font-family: inherit;
  font-size: 14px;
  font-weight: 600;
  color: var(--ch-ink);
  cursor: pointer;
  transition: background-color 0.12s ease, border-color 0.12s ease, color 0.12s ease;
}

.ch-case:hover:not(:disabled):not(.is-on) {
  border-color: var(--ch-navy);
  background: var(--ch-navy-50);
}

.ch-case.is-on {
  border-color: var(--ch-navy);
  background: var(--ch-navy);
  color: #fff;
}

.ch-case:disabled {
  opacity: 0.4;
  cursor: default;
}
</style>
