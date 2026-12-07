<template>
  <article
    ref="racine"
    class="qq es-card"
    :class="{ 'is-ok': valide && juste, 'is-ko': valide && !juste && !passee, 'is-passee': valide && passee }"
    tabindex="-1"
    :aria-label="`Question ${numero} sur ${total}`"
    @click.capture="filtrerClic"
  >
    <header class="qq-head">
      <span class="qq-num">Question {{ numero }}<small> sur {{ total }}</small></span>
      <span class="qq-tags">
        <span v-if="q.theme" class="qq-theme" v-html="inline(q.theme)"></span>
        <span v-if="q.niveau" :class="['es-pill', niveauClasse]">{{ q.niveau }}</span>
      </span>
    </header>

    <div class="qq-enonce" v-html="doc(q.enonce, 'statement')"></div>
    <QuizFigure v-if="q.figure" :f="q.figure" class="qq-fig" />

    <p class="qq-consigne">
      <component :is="iconeConsigne" aria-hidden="true" />
      <span>{{ consigne }}</span>
    </p>

    <!-- QCM (une réponse) et choix multiples -->
    <div
      v-if="q.type === 'qcm' || q.type === 'multi'"
      :class="['qq-choix', { 'qq-choix--figures': aFigures }]"
      :role="q.type === 'qcm' ? 'radiogroup' : 'group'"
      :aria-label="consigne"
    >
      <button
        v-for="(k, pos) in ordreChoix"
        :key="k"
        type="button"
        :data-k="k"
        :class="['qq-option', etatOption(k)]"
        :role="q.type === 'qcm' ? 'radio' : 'checkbox'"
        :aria-checked="estChoisi(k)"
        :disabled="valide"
        @click="choisir(k)"
      >
        <span :class="['qq-option__mark', { 'qq-option__mark--case': q.type === 'multi' }]" aria-hidden="true">
          <template v-if="q.type === 'multi'">
            <XMarkIcon v-if="valide && estChoisi(k) && !estBonne(k)" />
            <CheckIcon v-else-if="estChoisi(k) || (valide && estBonne(k))" />
          </template>
          <template v-else>{{ LETTRES[pos] }}</template>
        </span>
        <QuizFigure v-if="aFigures" :f="q.choix_figures[k]" class="qq-option__fig" />
        <span v-else class="qq-option__txt" v-html="inline(q.choix[k])"></span>
        <span v-if="valide && (estChoisi(k) || estBonne(k))" class="qq-option__note">
          {{ noteOption(k) }}
        </span>
      </button>
    </div>

    <!-- Vrai / faux -->
    <div v-else-if="q.type === 'vf'" class="qq-vf" role="radiogroup" aria-label="Vrai ou faux">
      <button
        v-for="v in [true, false]"
        :key="String(v)"
        type="button"
        role="radio"
        :class="['qq-option', 'qq-option--vf', etatVF(v)]"
        :aria-checked="reponseVF === v"
        :disabled="valide"
        @click="reponseVF = v"
      >
        <CheckIcon v-if="v" aria-hidden="true" /><XMarkIcon v-else aria-hidden="true" />
        {{ v ? 'Vrai' : 'Faux' }}
      </button>
    </div>

    <!-- Réponse écrite -->
    <div v-else-if="q.type === 'saisie'" class="qq-saisie">
      <div :class="['qq-champ', { 'is-ok': valide && juste, 'is-ko': valide && !juste }]">
        <input
          ref="champ"
          v-model="saisie"
          type="text"
          :inputmode="q.clavier === 'simple' ? 'decimal' : 'text'"
          autocomplete="off"
          autocapitalize="off"
          spellcheck="false"
          :placeholder="q.placeholder || (q.nature === 'expression' ? `Ex. : 2${variable} + 1` : 'Ta réponse')"
          :disabled="valide"
          aria-label="Ta réponse"
          @keydown.enter.prevent="valider"
        />
        <span v-if="q.unite" class="qq-unite">{{ q.unite }}</span>
      </div>
      <div v-if="!valide" class="qq-touches" aria-label="Symboles">
        <button
          v-for="t in touches"
          :key="t.l"
          type="button"
          class="qq-touche"
          :aria-label="t.a || t.l"
          @mousedown.prevent
          @click="inserer(t.v)"
          v-html="t.l"
        ></button>
      </div>
      <p v-if="!valide && saisie.trim() && lecture.erreur" class="qq-apercu qq-apercu--erreur">{{ lecture.erreur }}</p>
      <p v-else-if="saisie.trim()" class="qq-apercu">
        <span>Tu as écrit</span>
        <span ref="apercu" :class="['qq-apercu__math', { 'is-pret': apercuPret }]" v-html="apercuHtml"></span>
      </p>
    </div>

    <!-- Associer -->
    <div v-else-if="q.type === 'associer'" class="qq-assoc">
      <ul :class="['qq-assoc__cibles', { 'qq-assoc__cibles--figures': q.droite_figures }]">
        <li v-for="(k, pos) in ordreDroite" :key="k" class="qq-cible">
          <span class="qq-lettre">{{ LETTRES[pos] }}</span>
          <QuizFigure v-if="q.droite_figures" :f="q.droite_figures[k]" />
          <span v-else class="qq-cible__txt" v-html="inline(q.droite[k])"></span>
        </li>
      </ul>
      <ul class="qq-assoc__lignes">
        <li v-for="(g, i) in q.gauche" :key="i" :class="['qq-ligne', etatLigne(i)]">
          <span class="qq-ligne__txt" v-html="inline(g)"></span>
          <span class="qq-ligne__choix" role="radiogroup" :aria-label="`Lettre associée à la ligne ${i + 1}`">
            <button
              v-for="(k, pos) in ordreDroite"
              :key="k"
              type="button"
              role="radio"
              :data-k="k"
              :aria-checked="associations[i] === k"
              :class="['qq-lettre-btn', {
                'is-on': associations[i] === k,
                'is-prise': !valide && associations[i] !== k && lettrePrise(k),
                'is-bonne': valide && k === i && associations[i] !== i
              }]"
              :disabled="valide"
              @click="associer(i, k)"
            >{{ LETTRES[pos] }}</button>
          </span>
        </li>
      </ul>
    </div>

    <!-- Remettre dans l'ordre -->
    <ol v-else-if="q.type === 'ordre'" class="qq-ordre">
      <TransitionGroup name="qq-glisse">
        <li v-for="(k, pos) in ordreEtapes" :key="k" :data-k="k" :class="['qq-etape', etatEtape(k, pos)]">
          <span class="qq-etape__num">{{ pos + 1 }}</span>
          <span class="qq-etape__txt" v-html="inline(q.etapes[k])"></span>
          <span v-if="!valide" class="qq-etape__btns">
            <button type="button" :disabled="pos === 0" :aria-label="`Monter l’étape ${pos + 1}`" @click="deplacer(pos, -1)"><ChevronUpIcon aria-hidden="true" /></button>
            <button type="button" :disabled="pos === ordreEtapes.length - 1" :aria-label="`Descendre l’étape ${pos + 1}`" @click="deplacer(pos, 1)"><ChevronDownIcon aria-hidden="true" /></button>
          </span>
        </li>
      </TransitionGroup>
    </ol>

    <!-- Correction -->
    <section v-if="valide" ref="correction" class="qq-correction" aria-live="polite">
      <p :class="['qq-verdict', passee ? 'is-passee' : juste ? 'is-ok' : 'is-ko']">
        <LightBulbIcon v-if="passee" aria-hidden="true" />
        <CheckCircleIcon v-else-if="juste" aria-hidden="true" />
        <XCircleIcon v-else aria-hidden="true" />
        <span>{{ passee ? 'Pas de souci, voici la correction.' : juste ? bravo : 'Pas tout à fait.' }}</span>
      </p>
      <p v-if="!juste && bonneReponseHtml" :class="['qq-attendu', { 'qq-attendu--paires': q.type === 'associer' }]">
        <span class="qq-attendu__label">Réponse attendue</span>
        <span class="qq-attendu__valeur" v-html="bonneReponseHtml"></span>
      </p>
      <div v-if="!juste && q.type === 'ordre'" class="qq-attendu qq-attendu--ordre">
        <span class="qq-attendu__label">Le bon ordre</span>
        <ol class="qq-ordre qq-ordre--corrige">
          <li v-for="(e, i) in q.etapes" :key="i" class="qq-etape is-bonne">
            <span class="qq-etape__num">{{ i + 1 }}</span>
            <span class="qq-etape__txt" v-html="inline(e)"></span>
          </li>
        </ol>
      </div>
      <p class="qq-correction__kicker">Correction</p>
      <div class="qq-explication" v-html="doc(q.explication, 'solution')"></div>
      <QuizFigure v-if="q.figure_corrige" :f="q.figure_corrige" class="qq-fig" />
    </section>

    <footer :class="['qq-actions', { 'qq-actions--fin': valide }]">
      <template v-if="!valide">
        <button type="button" class="es-btn es-btn--ghost" @click="passer">Je ne sais pas</button>
        <button type="button" class="es-btn" :disabled="!pret" @click="valider">
          Valider
        </button>
      </template>
      <button v-else ref="suivantBtn" type="button" class="es-btn" @click="continuer">
        {{ dernier ? 'Voir mon résultat' : 'Question suivante' }}
        <ArrowRightIcon aria-hidden="true" />
      </button>
    </footer>
  </article>
</template>

<script setup>
import { computed, nextTick, onBeforeUnmount, onMounted, reactive, ref, watch } from 'vue'
import {
  ArrowRightIcon,
  ArrowsUpDownIcon,
  CheckCircleIcon,
  CheckIcon,
  ChevronDownIcon,
  ChevronUpIcon,
  CursorArrowRaysIcon,
  LightBulbIcon,
  LinkIcon,
  ListBulletIcon,
  PencilIcon,
  ScaleIcon,
  XCircleIcon,
  XMarkIcon
} from '@heroicons/vue/24/outline'
import QuizFigure from './QuizFigure.vue'
import { OPTITAB_MARKER, isOptitabDoc, renderInline, renderOptitabDoc } from '@/utils/optitabDoc'
import { comparer, lire, nettoyerSaisie, versTex } from '@/utils/quizMath'
import { tuneMathOverflow, typesetElements } from '@/utils/scientificRenderer'
import { amener } from '@/utils/quizEcran'

const props = defineProps({
  q: { type: Object, required: true },
  numero: { type: Number, required: true },
  total: { type: Number, required: true },
  dernier: { type: Boolean, default: false }
})
const emit = defineEmits(['reponse', 'suivant'])

const LETTRES = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
// Touches d'aide à la saisie. Expression : la première touche est la variable
// de la question (x, t, n…) ; nombre : pas de variable, π à la place.
const touchesExpression = (variable) => [
  { l: variable, v: variable, a: `variable ${variable}` },
  { l: 'e<sup>□</sup>', v: 'e^(', a: 'e puissance' },
  { l: 'ln', v: 'ln(', a: 'logarithme népérien' },
  { l: '√', v: '√(', a: 'racine carrée' },
  { l: '(', v: '(', a: 'parenthèse ouvrante' },
  { l: ')', v: ')', a: 'parenthèse fermante' },
  { l: 'a<sup>n</sup>', v: '^', a: 'puissance' },
  { l: '/', v: '/', a: 'divisé par' }
]
const TOUCHES_NOMBRE = [
  { l: 'e<sup>□</sup>', v: 'e^(', a: 'e puissance' },
  { l: 'ln', v: 'ln(', a: 'logarithme népérien' },
  { l: '√', v: '√(', a: 'racine carrée' },
  { l: 'π', v: 'π', a: 'pi' },
  { l: '(', v: '(', a: 'parenthèse ouvrante' },
  { l: ')', v: ')', a: 'parenthèse fermante' },
  { l: 'a<sup>n</sup>', v: '^', a: 'puissance' },
  { l: '/', v: '/', a: 'divisé par' }
]
// De la 6e au CE1 (clavier « simple », ajouté par construire_quiz.py) : seulement la virgule et la barre de fraction
const TOUCHES_SIMPLES = [
  { l: ',', v: ',', a: 'virgule' },
  { l: '/', v: '/', a: 'barre de fraction' }
]
const BRAVOS = ['Bonne réponse !', 'Exact !', 'Bravo !', 'Parfait !', 'Bien vu !']

const racine = ref(null)
const champ = ref(null)
const apercu = ref(null)
const correction = ref(null)
const suivantBtn = ref(null)
const valide = ref(false)
const juste = ref(false)
const passee = ref(false)
const bravo = BRAVOS[Math.floor(Math.random() * BRAVOS.length)]

// Ordres mélangés une fois pour toutes à l'affichage de la question
function melange(n) {
  const t = Array.from({ length: n }, (_, i) => i)
  for (let i = n - 1; i > 0; i -= 1) {
    const j = Math.floor(Math.random() * (i + 1))
    ;[t[i], t[j]] = [t[j], t[i]]
  }
  return t
}
function melangeDifferent(n) {
  // jamais déjà dans le bon ordre
  let t = melange(n)
  for (let k = 0; k < 10 && t.every((v, i) => v === i); k += 1) t = melange(n)
  return t
}

const aFigures = computed(() => Array.isArray(props.q.choix_figures) && props.q.choix_figures.length > 0)
const ordreChoix = melange((props.q.choix_figures || props.q.choix || []).length)
const ordreDroite = melange((props.q.droite_figures || props.q.droite || []).length)
const ordreEtapes = ref(props.q.type === 'ordre' ? melangeDifferent(props.q.etapes.length) : [])

const choisis = ref([])
const reponseVF = ref(null)
const saisie = ref('')
const associations = reactive({})

const niveauClasse = computed(() => ({
  Découverte: 'es-pill--done',
  Entraînement: 'es-pill--progress',
  Approfondissement: 'es-pill--review'
}[props.q.niveau] || ''))

const consigne = computed(() => ({
  qcm: 'Choisis la bonne réponse.',
  multi: 'Coche toutes les bonnes réponses (il peut y en avoir plusieurs).',
  vf: 'Vrai ou faux ?',
  saisie: props.q.nature === 'expression' ? 'Écris ta réponse comme sur une calculatrice.' : 'Écris ta réponse.',
  associer: 'Associe chaque ligne à la bonne lettre.',
  ordre: 'Remets les étapes dans le bon ordre avec les flèches.'
}[props.q.type]))
const iconeConsigne = computed(() => ({
  qcm: CursorArrowRaysIcon,
  multi: ListBulletIcon,
  vf: ScaleIcon,
  saisie: PencilIcon,
  associer: LinkIcon,
  ordre: ArrowsUpDownIcon
}[props.q.type] || CursorArrowRaysIcon))
const variable = computed(() => props.q.variable || 'x')
const touches = computed(() => (props.q.clavier === 'simple' ? TOUCHES_SIMPLES
  : props.q.nature === 'expression' ? touchesExpression(variable.value) : TOUCHES_NOMBRE))

const doc = (texte, context) => renderOptitabDoc(isOptitabDoc(texte) ? texte : `${OPTITAB_MARKER}\n${texte || ''}`, { context })
const inline = (texte) => renderInline(texte || '')

/* ---------- Saisie ---------- */
const lecture = computed(() => lire(nettoyerSaisie(saisie.value, props.q), props.q.nature === 'expression' ? variable.value : null))
const apercuHtml = computed(() => (lecture.value.arbre ? `$${versTex(lecture.value.arbre)}$` : ''))

function inserer(v) {
  const el = champ.value
  if (!el) return
  const debut = el.selectionStart ?? saisie.value.length
  const fin = el.selectionEnd ?? debut
  saisie.value = saisie.value.slice(0, debut) + v + saisie.value.slice(fin)
  nextTick(() => {
    el.focus()
    el.setSelectionRange(debut + v.length, debut + v.length)
  })
}

/* ---------- Choix ---------- */
const estChoisi = (k) => choisis.value.includes(k)
function choisir(k) {
  if (valide.value) return
  if (props.q.type === 'qcm') choisis.value = [k]
  else choisis.value = estChoisi(k) ? choisis.value.filter((x) => x !== k) : [...choisis.value, k]
}
function deplacer(pos, d) {
  const t = [...ordreEtapes.value]
  ;[t[pos], t[pos + d]] = [t[pos + d], t[pos]]
  ordreEtapes.value = t
}
// Associer : une lettre ne va qu'avec une seule ligne (la reprendre la retire de l'autre)
const lettrePrise = (k) => Object.values(associations).includes(k)
function associer(i, k) {
  if (valide.value) return
  Object.keys(associations).forEach((j) => {
    if (Number(j) !== i && associations[j] === k) delete associations[j]
  })
  associations[i] = k
}

const pret = computed(() => {
  switch (props.q.type) {
    case 'qcm':
    case 'multi':
      return choisis.value.length > 0
    case 'vf':
      return reponseVF.value !== null
    case 'saisie':
      return !!saisie.value.trim() && !lecture.value.erreur
    case 'associer':
      return props.q.gauche.every((_, i) => associations[i] !== undefined)
    case 'ordre':
      return true
    default:
      return false
  }
})

function corriger() {
  const q = props.q
  switch (q.type) {
    case 'qcm':
      return choisis.value[0] === q.bonne
    case 'multi': {
      const b = [...q.bonnes].sort((x, y) => x - y).join()
      return [...choisis.value].sort((x, y) => x - y).join() === b
    }
    case 'vf':
      return reponseVF.value === q.reponse
    case 'saisie':
      return comparer(saisie.value, q).ok
    case 'associer':
      return q.gauche.every((_, i) => associations[i] === i)
    case 'ordre':
      return ordreEtapes.value.every((k, i) => k === i)
    default:
      return false
  }
}

function valider() {
  if (!pret.value || valide.value) return
  juste.value = corriger()
  valide.value = true
  emit('reponse', juste.value, false)
}

// Un double clic sur le bouton qui a fait apparaître cette question (Commencer,
// Question suivante) ne doit pas choisir aussitôt une réponse au même endroit
const monteeA = Date.now()
function filtrerClic(e) {
  if (Date.now() - monteeA < 300) {
    e.preventDefault()
    e.stopPropagation()
  }
}

// « Question suivante » : une seule fois, même en cas de double clic pendant le fondu
let parti = false
function continuer() {
  if (parti || !valide.value) return
  parti = true
  emit('suivant')
}

// « Je ne sais pas » : la correction s'affiche, la question compte comme à revoir
function passer() {
  if (valide.value) return
  passee.value = true
  juste.value = false
  valide.value = true
  emit('reponse', false, true)
}

/* ---------- États visuels après correction ---------- */
const estBonne = (k) => (props.q.type === 'qcm' ? k === props.q.bonne : props.q.bonnes.includes(k))
function etatOption(k) {
  const choisi = estChoisi(k)
  if (!valide.value) return { 'is-on': choisi }
  const bon = estBonne(k)
  // une bonne réponse que l'élève n'a pas choisie : bordure verte en pointillés
  return { 'is-bonne': bon && choisi, 'is-oubliee': bon && !choisi, 'is-fausse': choisi && !bon, 'is-terne': !bon && !choisi }
}
function noteOption(k) {
  if (!estBonne(k)) return 'fausse'
  if (estChoisi(k)) return 'juste'
  return props.q.type === 'multi' && !passee.value ? 'oubliée' : 'bonne réponse'
}
function etatVF(v) {
  if (!valide.value) return { 'is-on': reponseVF.value === v }
  return { 'is-bonne': v === props.q.reponse, 'is-fausse': reponseVF.value === v && v !== props.q.reponse, 'is-terne': v !== props.q.reponse && reponseVF.value !== v }
}
function etatLigne(i) {
  if (!valide.value) return {}
  return associations[i] === i ? 'is-bonne' : 'is-fausse'
}
function etatEtape(k, pos) {
  if (!valide.value) return {}
  return k === pos ? 'is-bonne' : 'is-fausse'
}

const bonneReponseHtml = computed(() => {
  const q = props.q
  if (q.type === 'saisie') {
    const l = lire(q.reponses[0], q.nature === 'expression' ? variable.value : null)
    return l.arbre ? `$${versTex(l.arbre)}$${q.unite ? ` ${q.unite}` : ''}` : ''
  }
  if (q.type === 'associer') {
    return q.gauche
      .map((g, i) => `<span class="qq-paire"><span class="qq-paire__gauche">${inline(g)}</span> <span class="qq-paire__lettre"><span aria-hidden="true">→</span>&nbsp;<strong>${LETTRES[ordreDroite.indexOf(i)]}</strong></span></span>`)
      .join('')
  }
  return ''
})

/* ---------- Clavier ---------- */
// A, B, C… (ou 1, 2, 3…) choisissent une réponse ; V et F pour vrai/faux ;
// Entrée valide. Seulement quand l'onglet Quiz est affiché et hors d'une case.
function touche(e) {
  if (e.defaultPrevented || e.altKey || e.ctrlKey || e.metaKey || valide.value) return
  const el = racine.value
  if (!el || el.offsetParent === null) return
  const cible = e.target
  if (cible?.closest?.('input, textarea, select, [contenteditable="true"]')) return
  if (cible?.closest?.('.qq') && cible.closest('.qq') !== el) return
  const k = (e.key || '').toLowerCase()
  if (e.key === 'Enter') {
    if (cible?.closest?.('button, a, summary')) return
    if (pret.value) {
      e.preventDefault()
      valider()
    }
    return
  }
  if (props.q.type === 'qcm' || props.q.type === 'multi') {
    let pos = LETTRES.findIndex((l) => l.toLowerCase() === k)
    if (pos < 0 && /^[1-8]$/.test(k)) pos = Number(k) - 1
    if (pos >= 0 && pos < ordreChoix.length) {
      e.preventDefault()
      choisir(ordreChoix[pos])
    }
  } else if (props.q.type === 'vf' && (k === 'v' || k === 'f')) {
    e.preventDefault()
    reponseVF.value = k === 'v'
  }
}

/* ---------- Formules ---------- */
async function composer(el) {
  if (!el) return
  try {
    await typesetElements([el])
  } catch (e) {
    console.warn('[Quiz] MathJax :', e)
  }
  tuneMathOverflow(el)
}

// Aperçu « Tu as écrit » : montré seulement une fois la formule composée, pour
// ne jamais afficher le code brut ($13$) pendant la frappe.
const apercuPret = ref(false)
let minuterie = null
let tourApercu = 0
watch(apercuHtml, () => {
  apercuPret.value = false
  clearTimeout(minuterie)
  const tour = ++tourApercu
  minuterie = setTimeout(() => nextTick(async () => {
    try {
      await composer(apercu.value)
    } finally {
      // Même si la composition échoue, le texte reste lisible
      if (tour === tourApercu) apercuPret.value = true
    }
  }), 120)
})
// Après la réponse : formules de la correction, puis la correction amenée à
// l'écran et le bouton « Question suivante » prêt (Entrée pour continuer).
watch(valide, async () => {
  await nextTick()
  suivantBtn.value?.focus({ preventScroll: true })
  await composer(correction.value)
  amener(correction.value, { seulementSiCache: true })
})
onMounted(() => {
  composer(racine.value)
  window.addEventListener('keydown', touche)
  // Le focus passe sur la nouvelle question (lecteurs d'écran, clavier) ; jamais
  // sur la case de saisie, qui ouvrirait le clavier du téléphone sur l'énoncé.
  racine.value?.focus({ preventScroll: true })
})
onBeforeUnmount(() => {
  window.removeEventListener('keydown', touche)
  clearTimeout(minuterie)
})
</script>

<style scoped>
.qq {
  padding: 24px 28px;
  outline: none;
  transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

.qq:focus,
.qq:focus-visible {
  outline: none;
}

.qq.is-ok {
  border-color: rgba(59, 133, 68, 0.45);
}

.qq.is-ko {
  border-color: rgba(232, 145, 45, 0.55);
}

.qq.is-passee {
  border-color: rgba(27, 60, 142, 0.3);
}

.qq-head {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 8px 12px;
  margin-bottom: 16px;
}

.qq-num {
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  color: var(--es-navy);
}

.qq-num small {
  font-size: 13px;
  font-weight: 600;
  color: var(--es-muted);
}

.qq-tags {
  display: inline-flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 6px 10px;
}

.qq-theme {
  font-size: 12px;
  font-weight: 600;
  color: var(--es-muted);
}

.qq-enonce {
  font-size: 17px;
  line-height: 1.65;
  color: var(--es-ink);
}

.qq-fig {
  margin: 16px auto 4px;
}

.qq-consigne {
  display: flex;
  align-items: center;
  gap: 8px;
  margin: 18px 0 12px !important;
  font-size: 14px;
  font-weight: 600;
  color: var(--es-muted);
}

.qq-consigne svg {
  width: 18px;
  height: 18px;
  flex-shrink: 0;
  color: var(--es-navy);
}

/* ---------- Choix ---------- */
.qq-choix {
  display: grid;
  gap: 10px;
}

.qq-choix--figures {
  grid-template-columns: repeat(2, minmax(0, 1fr));
}

.qq-option {
  display: flex;
  align-items: center;
  gap: 12px;
  width: 100%;
  min-height: 54px;
  padding: 10px 14px;
  border: 1.5px solid var(--es-line-strong);
  border-radius: 14px;
  background: #fff;
  font: 500 16px/1.45 var(--es-font);
  color: var(--es-ink);
  text-align: left;
  cursor: pointer;
  transition: border-color 0.15s ease, background-color 0.15s ease, box-shadow 0.15s ease, opacity 0.15s ease;
}

@media (hover: hover) {
  .qq-option:not(:disabled):not(.is-on):hover {
    border-color: var(--es-navy);
    background: #f8f9fd;
  }
}

.qq-option:disabled {
  cursor: default;
}

.qq-option.is-on {
  border-color: var(--es-navy);
  background: var(--es-navy-50);
  box-shadow: 0 0 0 3px rgba(27, 60, 142, 0.12);
}

.qq-option.is-bonne {
  border-color: var(--es-green-700);
  background: var(--es-green-50);
  box-shadow: none;
}

.qq-option.is-oubliee {
  border-color: var(--es-green-700);
  border-style: dashed;
  background: #fff;
  box-shadow: none;
}

.qq-option.is-fausse {
  border-color: var(--es-orange);
  background: var(--es-orange-50);
  box-shadow: none;
}

.qq-option.is-terne {
  opacity: 0.55;
}

.qq-option__note {
  margin-left: auto;
  flex-shrink: 0;
  padding: 2px 8px;
  border-radius: 999px;
  background: #fff;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  color: var(--es-green-700);
}

.qq-option.is-fausse .qq-option__note {
  color: var(--es-orange-700);
}

.qq-option__mark {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  width: 32px;
  height: 32px;
  border: 1.5px solid var(--es-line-strong);
  border-radius: 10px;
  background: #fff;
  font-size: 14px;
  font-weight: 700;
  color: var(--es-muted);
  transition: background-color 0.15s ease, border-color 0.15s ease, color 0.15s ease;
}

.qq-option__mark--case {
  width: 26px;
  height: 26px;
  margin: 0 3px;
  border-radius: 7px;
}

.qq-option__mark svg {
  width: 18px;
  height: 18px;
}

.qq-option.is-on .qq-option__mark {
  border-color: var(--es-navy);
  background: var(--es-navy);
  color: #fff;
}

.qq-option.is-bonne .qq-option__mark {
  border-color: var(--es-green-700);
  background: var(--es-green-700);
  color: #fff;
}

.qq-option.is-oubliee .qq-option__mark {
  border-color: var(--es-green-700);
  color: var(--es-green-700);
}

.qq-option.is-fausse .qq-option__mark {
  border-color: var(--es-orange);
  background: var(--es-orange);
  color: #fff;
}

.qq-choix--figures .qq-option {
  position: relative;
  flex-direction: column;
  align-items: stretch;
  padding: 10px;
}

.qq-choix--figures .qq-option__mark {
  align-self: flex-start;
}

.qq-choix--figures .qq-option__note {
  position: absolute;
  top: 12px;
  right: 10px;
}

.qq-option__txt {
  min-width: 0;
}

/* Le fond blanc des figures se fond dans la couleur du choix (vert, orange) */
.qq-option :deep(img),
.qq-cible :deep(img) {
  mix-blend-mode: multiply;
}

/* ---------- Vrai / faux ---------- */
.qq-vf {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 10px;
}

.qq-option--vf {
  justify-content: center;
  min-height: 56px;
  font-weight: 700;
}

.qq-option--vf svg {
  width: 20px;
  height: 20px;
}

.qq-option--vf .qq-option__note {
  display: none;
}

/* ---------- Saisie ---------- */
.qq-champ {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 0 16px;
  border: 1.5px solid var(--es-line-strong);
  border-radius: 14px;
  background: #fff;
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

.qq-champ:focus-within {
  border-color: var(--es-navy);
  box-shadow: 0 0 0 3px rgba(27, 60, 142, 0.12);
}

.qq-champ.is-ok {
  border-color: var(--es-green-700);
  background: var(--es-green-50);
}

.qq-champ.is-ko {
  border-color: var(--es-orange);
  background: var(--es-orange-50);
}

.qq-champ input {
  flex: 1;
  min-width: 0;
  height: 54px;
  border: 0;
  outline: 0;
  background: transparent;
  font: 500 18px var(--es-font);
  color: var(--es-ink);
}

.qq-champ input::placeholder {
  color: #98a2b3;
}

.qq-unite {
  font-weight: 600;
  color: var(--es-muted);
}

.qq-touches {
  display: grid;
  grid-template-columns: repeat(8, minmax(0, 1fr));
  gap: 6px;
  margin-top: 10px;
}

.qq-touche {
  height: 42px;
  padding: 0 6px;
  border: 1px solid var(--es-line-strong);
  border-radius: 10px;
  background: var(--es-bg);
  font: 600 16px var(--es-font);
  color: var(--es-navy);
  cursor: pointer;
  transition: border-color 0.15s ease, background-color 0.15s ease;
}

.qq-touche:hover {
  border-color: var(--es-navy);
  background: var(--es-navy-50);
}

.qq-touche :deep(sup) {
  font-size: 11px;
}

.qq-apercu {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 6px 12px;
  margin-top: 12px !important;
  padding: 10px 14px;
  border-radius: 12px;
  background: var(--es-bg);
  font-size: 13px;
  font-weight: 600;
  color: var(--es-muted);
}

.qq-apercu__math {
  font-size: 17px;
  font-weight: 400;
  color: var(--es-ink);
}

.qq-apercu__math:not(.is-pret) {
  visibility: hidden;
}

.qq-apercu--erreur {
  background: var(--es-orange-50);
  color: var(--es-orange-700);
}

/* ---------- Associer ---------- */
.qq-assoc__cibles {
  display: grid;
  gap: 8px;
  margin: 0 0 14px;
  padding: 0;
  list-style: none;
}

.qq-assoc__cibles--figures {
  grid-template-columns: repeat(2, minmax(0, 1fr));
}

.qq-cible {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 12px;
  border: 1px solid var(--es-line);
  border-radius: 12px;
  background: var(--es-bg);
}

.qq-cible__txt {
  min-width: 0;
}

.qq-assoc__cibles--figures .qq-cible {
  flex-direction: column;
  align-items: stretch;
  background: #fff;
}

.qq-lettre {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  width: 28px;
  height: 28px;
  border-radius: 8px;
  background: var(--es-navy);
  font-size: 14px;
  font-weight: 700;
  color: #fff;
}

.qq-assoc__lignes {
  display: grid;
  gap: 8px;
  margin: 0;
  padding: 0;
  list-style: none;
}

.qq-ligne {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 8px 12px;
  padding: 10px 12px;
  border: 1.5px solid var(--es-line-strong);
  border-radius: 12px;
  background: #fff;
}

.qq-ligne.is-bonne {
  border-color: var(--es-green-700);
  background: var(--es-green-50);
}

.qq-ligne.is-fausse {
  border-color: var(--es-orange);
  background: var(--es-orange-50);
}

.qq-ligne__txt {
  min-width: 0;
  font-size: 16px;
}

.qq-ligne__choix {
  display: inline-flex;
  flex-wrap: wrap;
  gap: 6px;
}

.qq-lettre-btn {
  width: 42px;
  height: 42px;
  border: 1.5px solid var(--es-line-strong);
  border-radius: 10px;
  background: #fff;
  font: 700 15px var(--es-font);
  color: var(--es-navy);
  cursor: pointer;
  transition: background-color 0.15s ease, border-color 0.15s ease, color 0.15s ease, opacity 0.15s ease;
}

.qq-lettre-btn:not(:disabled):hover {
  border-color: var(--es-navy);
  background: var(--es-navy-50);
}

.qq-lettre-btn.is-on,
.qq-lettre-btn.is-on:hover {
  border-color: var(--es-navy);
  background: var(--es-navy);
  color: #fff;
}

.qq-lettre-btn.is-prise {
  opacity: 0.45;
}

.qq-ligne.is-bonne .qq-lettre-btn.is-on {
  border-color: var(--es-green-700);
  background: var(--es-green-700);
}

.qq-ligne.is-fausse .qq-lettre-btn.is-on {
  border-color: var(--es-orange);
  background: var(--es-orange);
}

.qq-lettre-btn.is-bonne {
  border-color: var(--es-green-700);
  border-style: dashed;
  color: var(--es-green-700);
}

.qq-lettre-btn:disabled {
  cursor: default;
}

.qq-lettre-btn:disabled:not(.is-on):not(.is-bonne) {
  opacity: 0.4;
}

/* ---------- Ordre ---------- */
.qq-ordre {
  display: grid;
  gap: 8px;
  margin: 0;
  padding: 0;
  list-style: none;
}

.qq-etape {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 12px;
  border: 1.5px solid var(--es-line-strong);
  border-radius: 12px;
  background: #fff;
}

.qq-etape.is-bonne {
  border-color: var(--es-green-700);
  background: var(--es-green-50);
}

.qq-etape.is-fausse {
  border-color: var(--es-orange);
  background: var(--es-orange-50);
}

.qq-etape__num {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  width: 28px;
  height: 28px;
  border-radius: 50%;
  background: var(--es-navy-50);
  font-size: 14px;
  font-weight: 700;
  color: var(--es-navy);
}

.qq-etape.is-bonne .qq-etape__num {
  background: var(--es-green-700);
  color: #fff;
}

.qq-etape.is-fausse .qq-etape__num {
  background: var(--es-orange);
  color: #fff;
}

.qq-etape__txt {
  flex: 1;
  min-width: 0;
  font-size: 16px;
}

.qq-etape__btns {
  display: inline-flex;
  flex-direction: column;
  gap: 4px;
}

.qq-etape__btns button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 40px;
  height: 30px;
  border: 1px solid var(--es-line-strong);
  border-radius: 8px;
  background: #fff;
  color: var(--es-navy);
  cursor: pointer;
}

.qq-etape__btns button:not(:disabled):hover {
  border-color: var(--es-navy);
  background: var(--es-navy-50);
}

.qq-etape__btns button:disabled {
  opacity: 0.3;
  cursor: default;
}

.qq-etape__btns svg {
  width: 16px;
  height: 16px;
}

.qq-glisse-move {
  transition: transform 0.2s ease;
}

/* ---------- Correction ---------- */
.qq-correction {
  margin-top: 20px;
  scroll-margin-top: 140px;
}

.qq-verdict {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 12px 14px;
  border-radius: 12px;
  font-size: 17px;
  font-weight: 700;
}

.qq-verdict svg {
  width: 26px;
  height: 26px;
  flex-shrink: 0;
}

.qq-verdict.is-ok {
  background: var(--es-green-50);
  color: var(--es-green-700);
}

.qq-verdict.is-ko {
  background: var(--es-orange-50);
  color: var(--es-orange-700);
}

.qq-verdict.is-passee {
  background: var(--es-navy-50);
  color: var(--es-navy);
}

.qq-attendu {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  gap: 4px 10px;
  margin-top: 12px !important;
  font-size: 16px;
}

.qq-attendu__label {
  font-size: 13px;
  font-weight: 700;
  color: var(--es-ink-soft);
}

.qq-attendu__label::after {
  content: ' :';
}

.qq-attendu__valeur {
  display: inline-flex;
  flex-wrap: wrap;
  gap: 4px 16px;
  min-width: 0;
  max-width: 100%;
  overflow-wrap: break-word;
}

/* Associer : une paire par ligne ; le texte passe à la ligne, « → A » reste collé */
.qq-attendu--paires .qq-attendu__valeur {
  display: flex;
  flex-direction: column;
  flex-basis: 100%;
  gap: 8px;
}

.qq-attendu__valeur :deep(.qq-paire__lettre) {
  white-space: nowrap;
}

.qq-attendu--ordre {
  display: block;
}

.qq-ordre--corrige {
  margin-top: 8px;
}

.qq-correction__kicker {
  margin-top: 18px !important;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--es-muted);
}

.qq-explication {
  margin-top: 6px;
  font-size: 16px;
  line-height: 1.65;
}

/* Formule en ligne haute (fraction) : un peu d'air au-dessus, pour qu'une formule coupée
   sur deux lignes ne touche pas la fraction de la ligne précédente. Marge en haut seulement :
   la ligne de base d'un SVG est son bord bas, la formule reste donc alignée sur le texte ;
   les formules ordinaires tiennent dans l'interligne et ne bougent pas. */
.qq :deep(mjx-container:not([display='true']) > svg) {
  margin-top: 5px;
}

/* ---------- Actions ---------- */
.qq-actions {
  display: flex;
  justify-content: space-between;
  gap: 10px;
  margin-top: 22px;
  padding-top: 18px;
  border-top: 1px solid var(--es-line);
}

.qq-actions .es-btn {
  min-width: 150px;
}

.qq-actions--fin {
  justify-content: flex-end;
}

.qq-actions--fin .es-btn {
  min-width: 220px;
}

@media (max-width: 640px) {
  .qq {
    padding: 18px 16px;
  }

  .qq-enonce {
    font-size: 16px;
  }

  .qq-option {
    font-size: 15px;
  }

  /* Correction sur téléphone : la mention « bonne réponse / fausse » passe sous le texte du choix,
     qui garde toute la largeur (sinon les formules et équations longues sont réduites). */
  .qq-choix:not(.qq-choix--figures) .qq-option {
    flex-wrap: wrap;
    row-gap: 2px;
  }

  .qq-choix:not(.qq-choix--figures) .qq-option__txt {
    flex: 1 1 0;
  }

  .qq-choix:not(.qq-choix--figures) .qq-option__note {
    flex: 0 0 calc(100% - 44px);
    margin-left: 44px;
    padding: 0;
    background: transparent;
  }

  .qq-touches {
    grid-template-columns: repeat(4, minmax(0, 1fr));
  }

  .qq-actions .es-btn {
    flex: 1;
    min-width: 0;
    padding: 0 12px;
  }

  .qq-ligne__choix {
    width: 100%;
  }

  .qq-lettre-btn {
    flex: 1;
    max-width: 56px;
  }
}

@media (max-width: 420px) {
  .qq-choix--figures,
  .qq-assoc__cibles--figures {
    grid-template-columns: minmax(0, 1fr);
  }
}

@media (prefers-reduced-motion: reduce) {
  .qq-glisse-move {
    transition: none;
  }
}
</style>
