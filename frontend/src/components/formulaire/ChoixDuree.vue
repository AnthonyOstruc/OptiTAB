<template>
  <div class="cdu">
    <div class="cdu-chips" role="group" aria-label="Durées habituelles">
      <button
        v-for="d in DUREES"
        :key="d"
        type="button"
        class="cdu-chip"
        :class="{ 'is-on': modelValue === d }"
        :aria-pressed="modelValue === d"
        @click="emit('update:modelValue', d)"
      >
        {{ dureeTexte(d) }}
      </button>
    </div>
    <div class="cdu-autre">
      <span class="cdu-autre__lbl">Autre durée</span>
      <div class="cdu-pas">
        <button type="button" class="cdu-btn" aria-label="Quinze minutes de moins" :disabled="modelValue <= min" @click="ajuster(-15)">
          <MinusIcon aria-hidden="true" />
        </button>
        <output class="cdu-val" aria-live="polite">{{ modelValue ? dureeTexte(modelValue) : '—' }}</output>
        <button type="button" class="cdu-btn" aria-label="Quinze minutes de plus" :disabled="modelValue >= max" @click="ajuster(15)">
          <PlusIcon aria-hidden="true" />
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
// Durée d'un cours : les durées habituelles en un clic, et un réglage par
// quart d'heure pour le reste. Valeur en minutes.
import { MinusIcon, PlusIcon } from '@heroicons/vue/24/outline'
import { dureeTexte } from '@/utils/coursParticuliers'

const props = defineProps({
  modelValue: { type: Number, default: 0 },
  min: { type: Number, default: 15 },
  max: { type: Number, default: 480 }
})
const emit = defineEmits(['update:modelValue'])

const DUREES = [45, 60, 90, 120, 150, 180]

function ajuster(pas) {
  const base = props.modelValue || 60
  emit('update:modelValue', Math.min(props.max, Math.max(props.min, base + pas)))
}
</script>

<style scoped>
.cdu-chips {
  display: grid;
  grid-template-columns: repeat(6, 1fr);
  gap: 8px;
}

.cdu-chip {
  min-height: 42px;
  padding: 0 6px;
  border: 1px solid var(--es-line-strong, #cbd5e1);
  border-radius: 12px;
  background: #fff;
  font-family: inherit;
  font-size: 14px;
  font-weight: 600;
  color: var(--es-ink, #0f172a);
  white-space: nowrap;
  cursor: pointer;
  transition: background-color 0.15s ease, border-color 0.15s ease, color 0.15s ease;
}

.cdu-chip:hover:not(.is-on) {
  border-color: var(--es-navy, #1b3c8e);
  background: var(--es-navy-50, #eef1f8);
}

.cdu-chip.is-on {
  border-color: var(--es-navy, #1b3c8e);
  background: var(--es-navy, #1b3c8e);
  color: #fff;
}

.cdu-autre {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  margin-top: 10px;
}

.cdu-autre__lbl {
  font-size: 14px;
  color: var(--es-muted, #64748b);
}

.cdu-pas {
  display: inline-flex;
  align-items: center;
  border: 1px solid var(--es-line-strong, #cbd5e1);
  border-radius: 12px;
  background: #fff;
}

.cdu-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 40px;
  height: 40px;
  border: 0;
  background: transparent;
  color: var(--es-navy, #1b3c8e);
  cursor: pointer;
}

.cdu-btn:disabled {
  opacity: 0.3;
  cursor: default;
}

.cdu-btn svg {
  width: 18px;
  height: 18px;
}

.cdu-val {
  min-width: 72px;
  font-size: 15px;
  font-weight: 700;
  text-align: center;
  color: var(--es-ink, #0f172a);
}

@media (max-width: 560px) {
  .cdu-chips {
    grid-template-columns: repeat(3, 1fr);
  }
}
</style>
