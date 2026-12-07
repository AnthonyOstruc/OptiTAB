<template>
  <div class="cd" :class="{ 'is-open': ouvert }">
    <!-- Raccourcis : la plupart des cours se déclarent le jour même ou le lendemain. -->
    <div v-if="raccourcis.length" class="cd-chips" role="group" :aria-label="`Raccourcis pour ${label.toLowerCase()}`">
      <button
        v-for="r in raccourcisCalcules"
        :key="r.iso"
        type="button"
        class="cd-chip"
        :class="{ 'is-on': modelValue === r.iso }"
        :aria-pressed="modelValue === r.iso"
        @click="choisir(r.iso)"
      >
        {{ r.nom }}
      </button>
    </div>

    <button
      :id="id"
      type="button"
      class="cd-champ"
      :class="{ 'is-empty': !modelValue }"
      :aria-expanded="ouvert"
      :aria-controls="`${id}-cal`"
      @click="basculer"
    >
      <CalendarDaysIcon class="cd-champ__ico" aria-hidden="true" />
      <span class="cd-champ__txt">{{ modelValue ? texteLong(modelValue) : placeholder }}</span>
      <ChevronDownIcon class="cd-champ__chev" aria-hidden="true" />
    </button>

    <div v-if="ouvert" :id="`${id}-cal`" class="cd-cal" role="dialog" :aria-label="`Choisir ${label.toLowerCase()}`" @keydown.esc.stop="fermer">
      <div class="cd-cal__head">
        <button type="button" class="cd-nav" aria-label="Mois précédent" :disabled="!moisPrecedentPossible" @click="changerMois(-1)">
          <ChevronLeftIcon aria-hidden="true" />
        </button>
        <strong class="cd-cal__mois" aria-live="polite">{{ MOIS[vue.mois] }} {{ vue.annee }}</strong>
        <button type="button" class="cd-nav" aria-label="Mois suivant" :disabled="!moisSuivantPossible" @click="changerMois(1)">
          <ChevronRightIcon aria-hidden="true" />
        </button>
      </div>

      <div class="cd-grille" role="grid" @keydown="clavier">
        <span v-for="j in JOURS_COURTS" :key="j.court" class="cd-jsem" role="columnheader" :aria-label="j.long">{{ j.court }}</span>
        <span v-for="n in decalage" :key="`v${n}`" aria-hidden="true"></span>
        <button
          v-for="jour in joursDuMois"
          :key="jour.iso"
          type="button"
          role="gridcell"
          class="cd-jour"
          :class="{ 'is-on': jour.iso === modelValue, 'is-today': jour.iso === aujourdhui }"
          :data-iso="jour.iso"
          :disabled="jour.horsLimite"
          :tabindex="jour.iso === focusIso ? 0 : -1"
          :aria-selected="jour.iso === modelValue"
          :aria-label="texteLong(jour.iso)"
          @click="choisir(jour.iso)"
        >
          {{ jour.numero }}
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
// Choix d'une date sans le calendrier natif du navigateur (différent sur
// chaque téléphone, « jj/mm/aaaa » peu lisible) : raccourcis, puis un
// calendrier qui s'ouvre sous le champ, lundi en premier, au clavier aussi.
// Valeur : « AAAA-MM-JJ » (ou '' tant que rien n'est choisi).
import { computed, nextTick, ref, watch } from 'vue'
import { CalendarDaysIcon, ChevronDownIcon, ChevronLeftIcon, ChevronRightIcon } from '@heroicons/vue/24/outline'

const props = defineProps({
  modelValue: { type: String, default: '' },
  id: { type: String, required: true },
  label: { type: String, default: 'la date' },
  placeholder: { type: String, default: 'Choisir une date' },
  // Décalages en jours par rapport à aujourd'hui : 0 = Aujourd'hui, -1 = Hier, 1 = Demain.
  raccourcis: { type: Array, default: () => [] },
  // Bornes facultatives, en jours par rapport à aujourd'hui.
  minJours: { type: Number, default: null },
  maxJours: { type: Number, default: null }
})
const emit = defineEmits(['update:modelValue'])

const MOIS = ['Janvier', 'Février', 'Mars', 'Avril', 'Mai', 'Juin', 'Juillet', 'Août', 'Septembre', 'Octobre', 'Novembre', 'Décembre']
const MOIS_MIN = MOIS.map((m) => m.toLowerCase())
const JOURS = ['dimanche', 'lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi']
const JOURS_COURTS = [
  { court: 'L', long: 'lundi' }, { court: 'M', long: 'mardi' }, { court: 'M', long: 'mercredi' },
  { court: 'J', long: 'jeudi' }, { court: 'V', long: 'vendredi' }, { court: 'S', long: 'samedi' }, { court: 'D', long: 'dimanche' }
]
const NOMS_RACCOURCIS = { '-2': 'Avant-hier', '-1': 'Hier', 0: 'Aujourd’hui', 1: 'Demain', 2: 'Après-demain' }

// ---------- dates en heure locale, sans fuseau (« 2026-12-12 ») ----------
const versIso = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`
const depuisIso = (iso) => {
  const [a, m, j] = iso.split('-').map(Number)
  return new Date(a, m - 1, j)
}
const decaler = (jours) => {
  const d = new Date()
  d.setHours(0, 0, 0, 0)
  d.setDate(d.getDate() + jours)
  return d
}
const aujourdhui = versIso(decaler(0))
const borneMin = computed(() => (props.minJours === null ? null : versIso(decaler(props.minJours))))
const borneMax = computed(() => (props.maxJours === null ? null : versIso(decaler(props.maxJours))))
const horsLimite = (iso) => (borneMin.value && iso < borneMin.value) || (borneMax.value && iso > borneMax.value)

function texteLong(iso) {
  const d = depuisIso(iso)
  const jour = d.getDate() === 1 ? '1er' : d.getDate()
  const texte = `${JOURS[d.getDay()]} ${jour} ${MOIS_MIN[d.getMonth()]} ${d.getFullYear()}`
  return texte.charAt(0).toUpperCase() + texte.slice(1)
}

const raccourcisCalcules = computed(() =>
  props.raccourcis.map((n) => ({ iso: versIso(decaler(n)), nom: NOMS_RACCOURCIS[n] ?? texteLong(versIso(decaler(n))) }))
)

// ---------- calendrier ----------
const ouvert = ref(false)
const depart = depuisIso(props.modelValue || aujourdhui)
const vue = ref({ annee: depart.getFullYear(), mois: depart.getMonth() })
const focusIso = ref(props.modelValue || aujourdhui)

const joursDuMois = computed(() => {
  const total = new Date(vue.value.annee, vue.value.mois + 1, 0).getDate()
  return Array.from({ length: total }, (_, i) => {
    const iso = versIso(new Date(vue.value.annee, vue.value.mois, i + 1))
    return { iso, numero: i + 1, horsLimite: horsLimite(iso) }
  })
})
// Lundi en premier : getDay() vaut 0 le dimanche.
const decalage = computed(() => (new Date(vue.value.annee, vue.value.mois, 1).getDay() + 6) % 7)

const moisPrecedentPossible = computed(() => !borneMin.value || versIso(new Date(vue.value.annee, vue.value.mois, 0)) >= borneMin.value)
const moisSuivantPossible = computed(() => !borneMax.value || versIso(new Date(vue.value.annee, vue.value.mois + 1, 1)) <= borneMax.value)

function afficherMoisDe(iso) {
  const d = depuisIso(iso)
  vue.value = { annee: d.getFullYear(), mois: d.getMonth() }
}

function changerMois(sens) {
  const d = new Date(vue.value.annee, vue.value.mois + sens, 1)
  vue.value = { annee: d.getFullYear(), mois: d.getMonth() }
  focusIso.value = versIso(d)
}

function basculer() {
  ouvert.value = !ouvert.value
  if (ouvert.value) {
    focusIso.value = props.modelValue || aujourdhui
    afficherMoisDe(focusIso.value)
  }
}

function fermer() {
  ouvert.value = false
  document.getElementById(props.id)?.focus()
}

function choisir(iso) {
  if (horsLimite(iso)) return
  emit('update:modelValue', iso)
  focusIso.value = iso
  afficherMoisDe(iso)
  if (ouvert.value) fermer()
}

// Flèches : jour par jour, semaine par semaine ; Entrée choisit.
const PAS = { ArrowLeft: -1, ArrowRight: 1, ArrowUp: -7, ArrowDown: 7 }
async function clavier(e) {
  if (!(e.key in PAS)) return
  e.preventDefault()
  const d = depuisIso(focusIso.value)
  d.setDate(d.getDate() + PAS[e.key])
  const iso = versIso(d)
  if (horsLimite(iso)) return
  focusIso.value = iso
  afficherMoisDe(iso)
  await nextTick()
  document.querySelector(`#${props.id}-cal [data-iso="${iso}"]`)?.focus()
}

watch(() => props.modelValue, (iso) => {
  if (iso && !ouvert.value) afficherMoisDe(iso)
})
</script>

<style scoped>
.cd {
  --cd-navy: var(--es-navy, #1b3c8e);
  --cd-navy-50: var(--es-navy-50, #eef1f8);
  --cd-line: var(--es-line-strong, #cbd5e1);
  --cd-ink: var(--es-ink, #0f172a);
  --cd-muted: var(--es-muted, #64748b);
}

.cd-chips {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 10px;
}

.cd-chip {
  min-height: 38px;
  padding: 0 14px;
  border: 1px solid var(--cd-line);
  border-radius: 999px;
  background: #fff;
  font-family: inherit;
  font-size: 14px;
  font-weight: 600;
  color: var(--cd-ink);
  cursor: pointer;
  transition: background-color 0.15s ease, border-color 0.15s ease, color 0.15s ease;
}

.cd-chip:hover {
  border-color: var(--cd-navy);
}

.cd-chip.is-on {
  border-color: var(--cd-navy);
  background: var(--cd-navy);
  color: #fff;
}

.cd-champ {
  display: flex;
  align-items: center;
  gap: 10px;
  width: 100%;
  min-height: 48px;
  padding: 0 14px;
  border: 1px solid var(--cd-line);
  border-radius: 12px;
  background: #fff;
  font-family: inherit;
  font-size: 15px;
  font-weight: 600;
  color: var(--cd-ink);
  text-align: left;
  cursor: pointer;
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

.cd-champ:hover,
.is-open .cd-champ {
  border-color: var(--cd-navy);
}

.is-open .cd-champ {
  box-shadow: 0 0 0 3px rgba(27, 60, 142, 0.12);
}

.cd-champ.is-empty {
  font-weight: 500;
  color: var(--cd-muted);
}

.cd-champ__ico {
  width: 20px;
  height: 20px;
  flex-shrink: 0;
  color: var(--cd-navy);
}

.cd-champ__txt {
  flex: 1;
  min-width: 0;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.cd-champ__chev {
  width: 18px;
  height: 18px;
  flex-shrink: 0;
  color: var(--cd-muted);
  transition: transform 0.2s ease;
}

.is-open .cd-champ__chev {
  transform: rotate(180deg);
}

.cd-cal {
  margin-top: 8px;
  padding: 14px;
  border: 1px solid var(--es-line, #e3e7ef);
  border-radius: 14px;
  background: #fff;
  box-shadow: 0 12px 32px rgba(18, 42, 102, 0.12);
}

.cd-cal__head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 10px;
}

.cd-cal__mois {
  font-size: 15px;
  color: var(--cd-ink);
}

.cd-nav {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 36px;
  height: 36px;
  border: 0;
  border-radius: 10px;
  background: transparent;
  color: var(--cd-navy);
  cursor: pointer;
}

.cd-nav:hover:not(:disabled) {
  background: var(--cd-navy-50);
}

.cd-nav:disabled {
  opacity: 0.3;
  cursor: default;
}

.cd-nav svg {
  width: 18px;
  height: 18px;
}

.cd-grille {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 4px;
}

.cd-jsem {
  padding-bottom: 4px;
  font-size: 12px;
  font-weight: 700;
  text-align: center;
  color: var(--cd-muted);
}

.cd-jour {
  aspect-ratio: 1;
  max-height: 44px;
  border: 0;
  border-radius: 10px;
  background: transparent;
  font-family: inherit;
  font-size: 14px;
  font-weight: 600;
  color: var(--cd-ink);
  cursor: pointer;
  transition: background-color 0.12s ease, color 0.12s ease;
}

.cd-jour:hover:not(:disabled):not(.is-on) {
  background: var(--cd-navy-50);
}

.cd-jour.is-today {
  box-shadow: inset 0 0 0 1.5px var(--cd-navy);
}

.cd-jour.is-on {
  background: var(--cd-navy);
  color: #fff;
}

.cd-jour:disabled {
  opacity: 0.3;
  cursor: default;
}
</style>
