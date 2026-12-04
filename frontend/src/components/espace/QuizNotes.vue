<template>
  <section v-if="visible" ref="carte" class="es-card qn" :aria-labelledby="idTitre">
    <div class="es-card__head qn-tete">
      <h2 :id="idTitre" class="es-h2">{{ parent ? 'Notes aux quiz' : 'Mes quiz' }}</h2>
      <span
        v-if="notes.length"
        :class="['qn-moyenne', `qn-ton--${ton(moyenne)}`]"
        :title="`Moyenne des dernières notes sur ${notes.length} chapitre${notes.length > 1 ? 's' : ''}`"
      >
        Moyenne <strong>{{ virgule(moyenne) }}</strong><small>/20</small>
      </span>
    </div>

    <div class="es-card__body qn-corps">
      <ul v-if="notes.length" class="qn-liste">
        <li v-for="c in notes.slice(0, 4)" :key="c.id">
          <component
            :is="parent ? 'div' : 'router-link'"
            :to="parent ? undefined : chapitreLink(c.id, 'quiz')"
            :class="['qn-ligne', { 'qn-ligne--lien': !parent }]"
          >
            <span :class="['qn-note', `qn-ton--${ton(c.quiz.derniere)}`]">
              <strong>{{ virgule(c.quiz.derniere) }}</strong><small>/20</small>
            </span>

            <span class="qn-texte">
              <span class="qn-titre">{{ c.titre }}</span>
              <span class="qn-meta">
                <span class="qn-pastilles" role="img" :aria-label="`${nbFaits(c)} quiz faits sur ${numerosQuiz(c.id).length}`">
                  <i
                    v-for="n in numerosQuiz(c.id)"
                    :key="n"
                    :class="['qn-pastille', pastille(c, n)]"
                    :title="infoQuiz(c, n)"
                  ></i>
                </span>
                <span>{{ nbFaits(c) }}/{{ numerosQuiz(c.id).length }} · {{ depuis(c.quiz.quand) }}</span>
              </span>
              <span v-if="c.quiz.a_revoir?.length" class="qn-revoir">
                <span class="qn-revoir__txt" v-html="`À revoir : ${inline(c.quiz.a_revoir[0])}`"></span>
                <span v-if="c.quiz.a_revoir.length > 1" class="qn-revoir__plus" :title="`${c.quiz.a_revoir.length} parties à revoir`">
                  +{{ c.quiz.a_revoir.length - 1 }}
                </span>
              </span>
            </span>

            <ChevronRightIcon v-if="!parent" class="qn-chev" aria-hidden="true" />
          </component>
        </li>
      </ul>

      <div v-else class="qn-vide">
        <span class="qn-vide__ico"><BoltIcon aria-hidden="true" /></span>
        <template v-if="parent">
          <strong>Pas encore de quiz</strong>
          <span>Les notes sur 20 des quiz de chapitre apparaîtront ici.</span>
        </template>
        <template v-else>
          <strong>Teste-toi en 5 minutes</strong>
          <span>{{ nbQuizCourts }} quiz de 5 questions{{ avecEpreuve ? ' et une épreuve de synthèse' : '' }} par chapitre, corrigés tout de suite, notés sur 20.</span>
          <router-link v-if="suggestion" :to="chapitreLink(suggestion.id, 'quiz')" class="es-btn es-btn--sm es-btn--green qn-vide__btn">
            Quiz : {{ suggestion.titre }}
          </router-link>
        </template>
      </div>

      <router-link v-if="lienBulletin && notes.length" :to="lienBulletin" class="es-link qn-bulletin">
        <DocumentChartBarIcon aria-hidden="true" />
        Voir le bulletin complet
      </router-link>
    </div>
  </section>
</template>

<script setup>
import { computed, nextTick, onMounted, ref, watch } from 'vue'
import { BoltIcon, ChevronRightIcon, DocumentChartBarIcon } from '@heroicons/vue/24/outline'
import { EPREUVE_NUMERO, aUnQuiz, aUneEpreuve, numerosQuiz } from '@/data/quiz'
import { chapitreLink } from '@/config/espace'
import { depuis } from '@/utils/espaceFormat'
import { renderInline } from '@/utils/optitabDoc'
import { typesetElements } from '@/utils/scientificRenderer'

// Notes des quiz de chapitre (tableau de bord élève, suivi parent et professeur) :
// dernière note de chaque chapitre (moyenne de ses quiz passés, comme au bulletin),
// une pastille par quiz (1, 2, 3 ou 1, 2 de la 6e au CE1, puis l'épreuve sauf du CM2 au CE1), la première partie à revoir.
const props = defineProps({
  chapitres: { type: Array, default: () => [] },
  parent: { type: Boolean, default: false },
  // chapitre proposé en premier quand aucun quiz n'est encore fait
  prefere: { type: [Number, String], default: null },
  // page du bulletin complet (élève : /bulletin ; parent : /child/<id>/bulletin)
  lienBulletin: { type: [String, Object], default: null }
})

const carte = ref(null)
const idTitre = `qn-${Math.random().toString(36).slice(2, 8)}`
const notes = computed(() => props.chapitres
  .filter((c) => c.quiz)
  .sort((a, b) => String(b.quiz.quand).localeCompare(String(a.quiz.quand))))
const moyenne = computed(() => notes.value.reduce((s, c) => s + c.quiz.derniere, 0) / (notes.value.length || 1))
const avecQuiz = computed(() => props.chapitres.filter((c) => aUnQuiz(c.id)))
const suggestion = computed(() => avecQuiz.value.find((c) => String(c.id) === String(props.prefere)) || avecQuiz.value[0] || null)
// Carte cachée tant qu'aucun chapitre de la classe n'a de quiz
const visible = computed(() => notes.value.length > 0 || (!props.parent && avecQuiz.value.length > 0))
// Quiz de cours par chapitre (sans l'épreuve) : 3, ou 2 de la 6e au CE1 ; épreuve sauf du CM2 au CE1
const nbQuizCourts = computed(() => numerosQuiz(suggestion.value?.id).filter((n) => n !== EPREUVE_NUMERO).length)
const avecEpreuve = computed(() => aUneEpreuve(suggestion.value?.id))

const virgule = (n) => (Math.round(n * 10) / 10).toLocaleString('fr-FR', { maximumFractionDigits: 1 })
// Mêmes seuils que le bulletin et l'onglet Quiz : 14 et 10
const ton = (n) => (n >= 14 ? 'ok' : n >= 10 ? 'moyen' : 'faible')
const inline = (t) => renderInline(t || '')

const noteQuiz = (c, n) => c.quiz?.par_quiz?.[String(n)]?.derniere ?? null
const nbFaits = (c) => (c.quiz?.par_quiz ? Object.keys(c.quiz.par_quiz).length : (c.quiz?.faits || [1]).length)
function pastille(c, n) {
  const note = noteQuiz(c, n)
  if (note !== null) return `qn-ton--${ton(note)}`
  // ancien format sans détail par quiz : seulement « fait / pas fait »
  if (!c.quiz?.par_quiz && (c.quiz?.faits || [1]).includes(n)) return 'qn-ton--fait'
  return 'qn-pastille--vide'
}
function infoQuiz(c, n) {
  const nom = n === EPREUVE_NUMERO ? 'Épreuve de synthèse' : `Quiz ${n}`
  const note = noteQuiz(c, n)
  return note !== null ? `${nom} : ${virgule(note)}/20` : `${nom} : pas encore fait`
}

// Les noms de parties peuvent contenir une formule ($e^{u}$)
async function composer() {
  await nextTick()
  if (!carte.value) return
  try {
    await typesetElements([carte.value])
  } catch {
    /* texte laissé tel quel */
  }
}
onMounted(composer)
watch(notes, composer)
</script>

<style scoped>
.qn {
  min-width: 0;
}

.qn-tete {
  align-items: baseline;
}

.qn-moyenne {
  flex-shrink: 0;
  font-size: 13px;
  font-weight: 600;
  color: var(--es-muted);
  white-space: nowrap;
}

.qn-moyenne strong {
  margin-left: 2px;
  font-size: 17px;
  font-weight: 700;
  color: var(--ton);
}

.qn-moyenne small {
  font-size: 12px;
  font-weight: 600;
}

.qn-corps {
  padding-top: 10px;
}

/* Une colonne qui ne s'élargit jamais au-delà de la carte */
.qn-liste {
  display: grid;
  grid-template-columns: minmax(0, 1fr);
  margin: 0;
  padding: 0;
  list-style: none;
}

.qn-liste li {
  min-width: 0;
}

.qn-liste li + li {
  border-top: 1px solid var(--es-line);
}

.qn-ligne {
  display: flex;
  align-items: center;
  gap: 12px;
  min-width: 0;
  margin: 0 -8px;
  padding: 10px 8px;
  border-radius: 12px;
  color: inherit;
  text-decoration: none;
  transition: background-color 0.15s ease;
}

.qn-ligne--lien:hover {
  background: var(--es-bg);
}

/* Couleurs selon la note (vert ≥ 14, bleu ≥ 10, orange en dessous) */
.qn-ton--ok {
  --ton: var(--es-green-700);
  --ton-fond: var(--es-green-50);
  --ton-plein: var(--es-green);
}

.qn-ton--moyen {
  --ton: var(--es-navy);
  --ton-fond: var(--es-navy-50);
  --ton-plein: var(--es-navy);
}

.qn-ton--faible {
  --ton: var(--es-orange-700);
  --ton-fond: var(--es-orange-50);
  --ton-plein: var(--es-orange);
}

.qn-ton--fait {
  --ton-plein: var(--es-navy);
}

.qn-note {
  display: inline-flex;
  align-items: baseline;
  justify-content: center;
  flex-shrink: 0;
  width: 60px;
  padding: 9px 4px;
  border-radius: 12px;
  background: var(--ton-fond);
  line-height: 1;
  color: var(--ton);
}

.qn-note strong {
  font-size: 18px;
  font-weight: 700;
}

.qn-note small {
  font-size: 11px;
  font-weight: 600;
  opacity: 0.8;
}

.qn-texte {
  display: flex;
  flex: 1;
  flex-direction: column;
  gap: 3px;
  min-width: 0;
}

/* Titre du chapitre : deux lignes au plus, jamais hors de la carte */
.qn-titre {
  display: -webkit-box;
  overflow: hidden;
  -webkit-box-orient: vertical;
  -webkit-line-clamp: 2;
  line-clamp: 2;
  font-size: 14px;
  font-weight: 700;
  line-height: 1.3;
  color: var(--es-ink);
  overflow-wrap: anywhere;
}

.qn-meta {
  display: flex;
  align-items: center;
  gap: 8px;
  min-width: 0;
  font-size: 12px;
  font-weight: 600;
  color: var(--es-muted);
  white-space: nowrap;
}

.qn-pastilles {
  display: inline-flex;
  flex-shrink: 0;
  gap: 3px;
}

.qn-pastille {
  width: 14px;
  height: 6px;
  border-radius: 3px;
  background: var(--ton-plein, var(--es-line));
}

.qn-pastille--vide {
  background: var(--es-line);
}

.qn-revoir {
  display: flex;
  align-items: center;
  gap: 6px;
  min-width: 0;
  font-size: 12px;
  color: var(--es-orange-700);
}

.qn-revoir__txt {
  min-width: 0;
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.qn-revoir__plus {
  flex-shrink: 0;
  padding: 1px 6px;
  border-radius: 999px;
  background: var(--es-orange-50);
  font-size: 11px;
  font-weight: 700;
}

.qn-chev {
  width: 18px;
  height: 18px;
  flex-shrink: 0;
  color: var(--es-muted);
}

.qn-vide {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
  padding: 6px 4px 4px;
  font-size: 13px;
  color: var(--es-muted);
  text-align: center;
}

.qn-vide strong {
  font-size: 15px;
  color: var(--es-ink);
}

.qn-vide__ico {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 42px;
  height: 42px;
  margin-bottom: 6px;
  border-radius: 12px;
  background: var(--es-green-50);
  color: var(--es-green-700);
}

.qn-vide__ico svg {
  width: 22px;
  height: 22px;
}

/* Titre de chapitre long : le bouton passe sur deux lignes au lieu de couper le texte */
.qn-vide__btn {
  max-width: 100%;
  height: auto;
  margin-top: 10px;
  padding-top: 8px;
  padding-bottom: 8px;
  line-height: 1.3;
  text-align: center;
  white-space: normal;
}

.qn-bulletin {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  margin-top: 12px;
  font-size: 13px;
  font-weight: 600;
}

.qn-bulletin svg {
  width: 18px;
  height: 18px;
}
</style>
