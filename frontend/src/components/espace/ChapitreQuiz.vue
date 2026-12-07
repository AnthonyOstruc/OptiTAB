<template>
  <div ref="racine" class="cq">
    <!-- Chargement -->
    <div v-if="loading" class="cq-chargement" aria-busy="true" aria-label="Chargement du quiz">
      <div class="es-card cq-intro">
        <div class="es-skeleton" style="height: 56px; width: 56px; border-radius: 16px"></div>
        <div style="flex: 1">
          <div class="es-skeleton" style="height: 14px; width: 30%"></div>
          <div class="es-skeleton" style="height: 22px; width: 70%; margin-top: 10px"></div>
          <div class="es-skeleton" style="height: 14px; width: 85%; margin-top: 10px"></div>
        </div>
      </div>
      <div class="es-card cq-parcours">
        <div v-for="n in 3" :key="n" class="es-skeleton" style="height: 84px; margin: 6px 0"></div>
      </div>
    </div>

    <div v-else-if="!quiz" class="es-empty cq-empty">
      <strong>Le quiz de ce chapitre arrive bientôt</strong>
      Le cours, la fiche et les exercices sont déjà disponibles.
    </div>

    <!-- ===================== Les quiz du chapitre ===================== -->
    <section v-else-if="etat === 'liste'" ref="listeRef" class="cq-liste" aria-labelledby="cq-liste-titre">
      <header class="es-card cq-intro">
        <span class="cq-intro__ico" aria-hidden="true"><BoltIcon /></span>
        <div class="cq-intro__texte">
          <p class="es-kicker">Quiz du chapitre</p>
          <h2 id="cq-liste-titre" class="cq-intro__titre">Vérifie que tu maîtrises le chapitre</h2>
          <p class="cq-intro__sous">{{ resume }}</p>
          <ul class="cq-intro__faits">
            <li><CheckBadgeIcon aria-hidden="true" />Correction expliquée à chaque réponse</li>
            <li><TrophyIcon aria-hidden="true" />Une note sur 20 par quiz</li>
            <li v-if="xpRestants" class="is-xp"><SparklesIcon aria-hidden="true" />Jusqu’à {{ xpRestants }} XP à gagner</li>
          </ul>
        </div>
        <div class="cq-intro__suivi">
          <ProgressRing :value="nbFaits" :max="blocs.length" :size="76" :epaisseur="7" :class="['cq-anneau', `is-${nbFaits === blocs.length ? 'ok' : 'moyen'}`]">
            <span class="cq-intro__compte"><strong>{{ nbFaits }}</strong><small>/{{ blocs.length }}</small></span>
          </ProgressRing>
          <div class="cq-intro__legende">
            <span>{{ nbFaits > 1 ? 'quiz faits' : 'quiz fait' }}</span>
            <strong v-if="moyenne !== null" :class="`is-${ton(moyenne)}`">Moyenne {{ virgule(moyenne) }}/20</strong>
            <span v-else class="cq-intro__aide">Commence par le quiz 1</span>
          </div>
        </div>
      </header>

      <ol class="es-card cq-parcours cq-quizs">
        <li
          v-for="(b, i) in blocs"
          :key="b.numero"
          :class="['cq-quiz', {
            'avec-trait': i < blocs.length - 1 && !blocs[i + 1].exercice,
            'is-fait': !!records[b.numero],
            'is-conseille': b.numero === conseille,
            'cq-quiz--exercice': b.exercice
          }]"
        >
          <div class="cq-quiz__ligne">
            <span class="cq-quiz__num" aria-hidden="true">
              <CheckIcon v-if="records[b.numero]" />
              <DocumentTextIcon v-else-if="b.exercice" />
              <template v-else>{{ b.numero }}</template>
            </span>
            <div class="cq-quiz__corps">
              <p class="cq-quiz__kicker">
                <template v-if="b.exercice">Épreuve de synthèse · type examen</template>
                <template v-else>Quiz {{ b.numero }} sur {{ nbQuizCourts }}</template>
                <span v-if="b.numero === conseille" class="cq-quiz__conseil">{{ nbFaits ? 'À faire ensuite' : 'Pour commencer' }}</span>
              </p>
              <h3 class="cq-quiz__titre" v-html="inline(titreDe(b))"></h3>
              <p v-if="b.intro || b.parties?.length" class="cq-quiz__intro" v-html="inline(b.intro || b.parties.join(' · '))"></p>
              <ul class="cq-quiz__infos">
                <li><QuestionMarkCircleIcon aria-hidden="true" />{{ b.questions.length }} questions</li>
                <li v-if="b.duree"><ClockIcon aria-hidden="true" />{{ b.exercice ? 'environ ' : '' }}{{ b.duree }} min</li>
                <li v-if="xpVisible(b)" class="is-xp"><SparklesIcon aria-hidden="true" />jusqu’à {{ xpMaxDe(b) }} XP</li>
              </ul>
            </div>
            <div class="cq-quiz__action">
              <div v-if="records[b.numero]" class="cq-quiz__resultat">
                <span :class="['cq-note-pastille', `is-${ton(records[b.numero].derniere)}`]">
                  <strong>{{ virgule(records[b.numero].derniere) }}</strong><small>/20</small>
                </span>
                <span v-if="records[b.numero].meilleure > records[b.numero].derniere" class="cq-quiz__meilleure">
                  meilleure {{ virgule(records[b.numero].meilleure) }}/20
                </span>
              </div>
              <button
                type="button"
                :class="['es-btn', b.numero === conseille ? 'es-btn--green' : 'es-btn--ghost', 'cq-quiz__go']"
                :aria-label="`${records[b.numero] ? 'Refaire' : 'Commencer'} ${b.exercice ? 'l’épreuve de synthèse' : `le quiz ${b.numero}`}`"
                @click="demarrer(null, b.numero)"
              >
                <ArrowPathIcon v-if="records[b.numero]" aria-hidden="true" />
                {{ records[b.numero] ? 'Refaire' : 'Commencer' }}
                <ArrowRightIcon v-if="!records[b.numero]" aria-hidden="true" />
              </button>
            </div>
          </div>
        </li>
      </ol>
    </section>

    <!-- ===================== Questions ===================== -->
    <section v-else-if="etat === 'jeu'" ref="jeuRef" class="cq-jeu" :aria-label="libelleBloc(bloc)">
      <div class="cq-jeu__tete">
        <button type="button" class="cq-jeu__quitter" aria-label="Quitter le quiz" title="Quitter le quiz" @click="demanderQuitter">
          <XMarkIcon aria-hidden="true" />
        </button>
        <div class="cq-jeu__titres">
          <p class="cq-jeu__kicker">{{ revision ? 'Je refais mes erreurs' : libelleBloc(bloc) }}</p>
          <p ref="titreJeuRef" class="cq-jeu__nom" v-html="inline(titreDe(bloc))"></p>
        </div>
        <span v-if="serieBonnes >= 3" class="cq-flamme" role="status">
          <FireIcon aria-hidden="true" />{{ serieBonnes }} de suite
        </span>
      </div>

      <div
        class="cq-barre"
        role="progressbar"
        :aria-valuenow="position + 1"
        aria-valuemin="1"
        :aria-valuemax="serie.length"
        :aria-valuetext="`Question ${position + 1} sur ${serie.length}`"
      >
        <span
          v-for="(idx, i) in serie"
          :key="idx"
          :class="['cq-barre__seg', {
            'is-ok': resultats[idx] === true,
            'is-ko': resultats[idx] === false,
            'is-now': i === position && resultats[idx] === undefined
          }]"
        ></span>
      </div>

      <div v-if="confirmation" class="cq-confirme" role="alertdialog" aria-labelledby="cq-confirme-titre" aria-describedby="cq-confirme-texte">
        <p>
          <strong id="cq-confirme-titre">Quitter {{ bloc.exercice ? 'l’épreuve' : 'ce quiz' }} ?</strong>
          <span id="cq-confirme-texte">Tes réponses ne seront pas enregistrées.</span>
        </p>
        <div class="cq-confirme__btns">
          <button ref="continuerRef" type="button" class="es-btn es-btn--sm" @click="confirmation = false">Continuer</button>
          <button type="button" class="es-btn es-btn--sm es-btn--ghost" @click="quitter">Quitter</button>
        </div>
      </div>

      <!-- Épreuve de synthèse : l'énoncé commun reste visible à chaque question -->
      <details v-if="bloc.exercice && (bloc.contexte || bloc.contexte_figure)" ref="contexteRef" class="es-card cq-contexte" :open="contexteOuvert" @toggle="contexteOuvert = $event.target.open">
        <summary>
          <DocumentTextIcon aria-hidden="true" />
          <span>Énoncé de l’épreuve</span>
          <ChevronDownIcon class="cq-contexte__chevron" aria-hidden="true" />
        </summary>
        <div class="cq-contexte__corps">
          <div v-if="bloc.contexte" class="cq-contexte__texte" v-html="contexteHtml"></div>
          <QuizFigure v-if="bloc.contexte_figure" :f="bloc.contexte_figure" class="cq-contexte__fig" />
        </div>
      </details>

      <Transition name="cq-q" mode="out-in" @enter="calerQuestion">
        <QuizQuestion
          :key="`${essai}-${serie[position]}`"
          :q="questions[serie[position]]"
          :numero="position + 1"
          :total="serie.length"
          :dernier="position === serie.length - 1"
          @reponse="noter"
          @suivant="suivant"
        />
      </Transition>
    </section>

    <!-- ===================== Résultat ===================== -->
    <section v-else ref="finRef" class="es-card cq-card cq-fin" aria-labelledby="cq-fin-titre" @click.capture="filtrerClic">
      <p class="es-kicker">{{ revision ? 'Je refais mes erreurs' : libelleBloc(bloc) }}</p>
      <p class="cq-fin__quiz" v-html="inline(titreDe(bloc))"></p>

      <ProgressRing :value="bonnes" :max="serie.length" :size="140" :epaisseur="11" :class="['cq-anneau', `is-${tonFin}`]">
        <span v-if="!revision" class="cq-note">
          <strong>{{ virgule(note) }}</strong>
          <small>/ 20</small>
        </span>
        <span v-else class="cq-note">
          <strong>{{ bonnes }}</strong>
          <small>/ {{ serie.length }}</small>
        </span>
      </ProgressRing>

      <h2 id="cq-fin-titre" class="cq-fin__titre">{{ message.titre }}</h2>
      <p class="cq-fin__score">
        {{ bonnes }} bonne{{ bonnes > 1 ? 's' : '' }} réponse{{ bonnes > 1 ? 's' : '' }} sur {{ serie.length }}
      </p>
      <p class="cq-fin__texte">{{ message.texte }}</p>

      <div v-if="xpGagnes || nouveauRecord || objectifAtteint || badgeGagne" class="cq-fin__badges" role="status">
        <span v-if="xpGagnes" class="cq-badge cq-badge--xp">
          <SparklesIcon aria-hidden="true" />
          <strong>+{{ xpGagnes }} XP</strong>
          <span v-if="niveauAtteint">· niveau {{ niveauAtteint }} atteint !</span>
        </span>
        <span v-if="objectifAtteint" class="cq-badge cq-badge--objectif">
          <FireIcon aria-hidden="true" />Objectif du jour atteint (+{{ objectifAtteint }} XP)
        </span>
        <span v-if="badgeGagne" class="cq-badge cq-badge--record">
          <TrophyIcon aria-hidden="true" />{{ badgeGagne }}
        </span>
        <span v-if="nouveauRecord" class="cq-badge cq-badge--record">
          <TrophyIcon aria-hidden="true" />Nouvelle meilleure note
        </span>
      </div>

      <!-- Bilan : les questions rangées par partie du cours -->
      <div class="cq-recap">
        <h3 class="cq-recap__titre">{{ revision ? 'Tes réponses' : 'Ton bilan par partie du cours' }}</h3>
        <ul class="cq-recap__groupes">
          <li v-for="g in recap" :key="g.nom || 'tout'" class="cq-groupe">
            <div v-if="g.nom" class="cq-groupe__tete">
              <span class="cq-groupe__nom" v-html="inline(g.nom)"></span>
              <span v-if="g.etat" :class="['es-pill', g.etat.pill]">{{ g.etat.label }}</span>
            </div>
            <ul class="cq-groupe__questions">
              <li v-for="item in g.questions" :key="item.idx" :class="['cq-rq', `is-${item.statut}`]">
                <CheckCircleIcon v-if="item.statut === 'ok'" aria-hidden="true" />
                <LightBulbIcon v-else-if="item.statut === 'passee'" aria-hidden="true" />
                <XCircleIcon v-else aria-hidden="true" />
                <span class="cq-rq__num">Q{{ item.num }}</span>
                <span class="cq-rq__theme" v-html="inline(item.theme)"></span>
                <span class="cq-rq__statut">{{ { ok: 'juste', ko: 'erreur', passee: 'passée' }[item.statut] }}</span>
              </li>
            </ul>
          </li>
        </ul>
        <button
          v-if="!revision && recap.some((g) => g.etat && g.etat.cle !== 'acquis')"
          type="button"
          class="es-link cq-recap__cours"
          @click="$emit('go', 'cours')"
        >
          <BookOpenIcon aria-hidden="true" />Relire ces parties dans le cours
        </button>
      </div>

      <div class="cq-fin__actions">
        <button v-if="primaire === 'suivant'" type="button" class="es-btn es-btn--green" @click="demarrer(null, suivantBloc.numero)">
          {{ suivantBloc.exercice ? 'Passer à l’épreuve de synthèse' : `Passer au quiz ${suivantBloc.numero}` }}
          <ArrowRightIcon aria-hidden="true" />
        </button>
        <button v-if="primaire === 'exercices'" type="button" class="es-btn es-btn--green" @click="$emit('go', 'exercices')">
          Passer aux exercices
          <ArrowRightIcon aria-hidden="true" />
        </button>
        <button v-if="erreurs.length" type="button" :class="['es-btn', primaire === 'erreurs' ? 'es-btn--green' : 'es-btn--ghost']" @click="demarrer(erreurs)">
          <ArrowPathIcon aria-hidden="true" />
          Refaire {{ erreurs.length > 1 ? `mes ${erreurs.length} erreurs` : 'mon erreur' }}
        </button>
        <span class="cq-fin__saut" aria-hidden="true"></span>
        <button type="button" :class="['es-btn', primaire === 'recommencer' ? 'es-btn--green' : 'es-btn--ghost']" @click="demarrer()">
          {{ revision ? `Refaire ${bloc.exercice ? 'l’épreuve' : 'le quiz'} en entier` : `Recommencer ${bloc.exercice ? 'l’épreuve' : 'ce quiz'}` }}
        </button>
        <button type="button" class="es-btn es-btn--ghost" @click="retourListe">Tous les quiz du chapitre</button>
      </div>

      <p v-if="userStore.isAuthenticated && !revision" :class="['cq-enreg', `is-${enregistrement}`]" role="status">
        <template v-if="enregistrement === 'envoi'">Enregistrement de ta note…</template>
        <template v-else-if="enregistrement === 'ok'">
          <CheckCircleIcon aria-hidden="true" />Note enregistrée.
          <router-link to="/bulletin" class="es-link">Voir mon bulletin</router-link>
        </template>
        <template v-else-if="enregistrement === 'erreur'">
          <ExclamationTriangleIcon aria-hidden="true" />Ta note n’a pas pu être enregistrée (connexion).
          <button type="button" class="es-link" @click="envoyer">Réessayer</button>
        </template>
      </p>

      <nav class="cq-fin__liens" aria-label="Continuer dans le chapitre">
        <button type="button" class="es-link" @click="$emit('go', 'cours')">Revoir le cours</button>
        <button type="button" class="es-link" @click="$emit('go', 'fiche')">Relire la fiche</button>
        <button v-if="primaire !== 'exercices'" type="button" class="es-link" @click="$emit('go', 'exercices')">Faire les exercices</button>
      </nav>
    </section>
  </div>
</template>

<script setup>
import { computed, nextTick, onMounted, reactive, ref, watch } from 'vue'
import {
  ArrowPathIcon,
  ArrowRightIcon,
  BoltIcon,
  BookOpenIcon,
  CheckBadgeIcon,
  CheckCircleIcon,
  CheckIcon,
  ChevronDownIcon,
  ClockIcon,
  DocumentTextIcon,
  ExclamationTriangleIcon,
  FireIcon,
  LightBulbIcon,
  QuestionMarkCircleIcon,
  SparklesIcon,
  TrophyIcon,
  XCircleIcon,
  XMarkIcon
} from '@heroicons/vue/24/outline'
import ProgressRing from './ProgressRing.vue'
import QuizFigure from './QuizFigure.vue'
import QuizQuestion from './QuizQuestion.vue'
import { chargerQuiz } from '@/data/quiz'
import { enregistrerNoteQuiz } from '@/api/progression'
import { useProgression } from '@/composables/useProgression'
import { useUserStore } from '@/stores/user'
import { OPTITAB_MARKER, isOptitabDoc, renderInline, renderOptitabDoc } from '@/utils/optitabDoc'
import { tuneMathOverflow, typesetElements } from '@/utils/scientificRenderer'
import { amener } from '@/utils/quizEcran'

const props = defineProps({
  notionId: { type: [String, Number], required: true }
})
defineEmits(['go'])

// Un chapitre = 3 quiz de 5 questions (consigne du 2026-12-02, 10 h 50) puis une
// « Épreuve de synthèse » de type examen (numéro 4, `exercice: true`, 11 h 25 et
// 11 h 40) dont l'énoncé commun (`contexte`) reste affiché au-dessus de chaque question.
const loading = ref(true)
const quiz = ref(null)
const etat = ref('liste')           // liste | jeu | fin
const numero = ref(1)               // quiz en cours
const serie = ref([])               // indices des questions jouées, dans l'ordre
const position = ref(0)
const resultats = reactive({})      // indice -> juste ?
const passees = reactive({})        // indice -> « Je ne sais pas »
const essai = ref(0)
const revision = ref(false)         // « Refaire mes erreurs »
const serieBonnes = ref(0)
const confirmation = ref(false)
const contexteOuvert = ref(true)

// Notes : records[numéro] = { derniere, meilleure, essais } (comme le bulletin)
const records = reactive({})
const faits = reactive({})          // numéro -> déjà passé selon le serveur (XP du premier passage)
const moyenneServeur = ref(null)
const nouveauRecord = ref(false)
const xpGagnes = ref(0)
const niveauAtteint = ref(null)
const objectifAtteint = ref(0)      // bonus de l'objectif du jour, s'il vient d'être atteint
const badgeGagne = ref('')
const enregistrement = ref('')      // '' | envoi | ok | erreur
let dernierEnvoi = null

const userStore = useUserStore()
const { progression, charger: chargerProgression, invalider } = useProgression()

/* ---------- Données ---------- */
const blocs = computed(() => quiz.value?.quiz || [])
const bloc = computed(() => blocs.value.find((b) => b.numero === numero.value) || blocs.value[0] || null)
const suivantBloc = computed(() => {
  const i = blocs.value.indexOf(bloc.value)
  return i >= 0 ? blocs.value[i + 1] || null : null
})
const questions = computed(() => bloc.value?.questions || [])
const quizCourts = computed(() => blocs.value.filter((b) => !b.exercice))
const nbQuizCourts = computed(() => quizCourts.value.length)
const exercice = computed(() => blocs.value.find((b) => b.exercice) || null)
const nbFaits = computed(() => blocs.value.filter((b) => records[b.numero]).length)
// Le premier quiz pas encore fait, dans l'ordre : c'est lui qu'on met en avant
const conseille = computed(() => blocs.value.find((b) => !records[b.numero])?.numero ?? null)

const libelleBloc = (b) => (!b ? '' : b.exercice ? 'Épreuve de synthèse · type examen' : `Quiz ${b.numero} sur ${nbQuizCourts.value}`)
// Le titre de l'épreuve commence par « Épreuve de synthèse : » : déjà dit au-dessus
const titreDe = (b) => {
  const t = String(b?.titre || '')
  if (!b?.exercice) return t
  const court = t.replace(/^\s*épreuve de synthèse\s*[:：-]\s*/i, '')
  return court ? court.charAt(0).toUpperCase() + court.slice(1) : t
}

const resume = computed(() => {
  const n = nbQuizCourts.value
  const tailles = [...new Set(quizCourts.value.map((b) => b.questions.length))]
  const q = tailles.length === 1 ? `${tailles[0]} questions` : 'quelques questions'
  const debut = n > 1
    ? `${n} quiz courts de ${q}, chacun sur une partie du cours : ensemble, ils couvrent tout le chapitre.`
    : `Un quiz de ${q} sur le chapitre.`
  return exercice.value ? `${debut} Pour finir, une épreuve de synthèse de type examen.` : debut
})

/* ---------- Notes ---------- */
// XP : le premier passage complet de CHAQUE quiz en rapporte (2 par bonne réponse, +5 sans faute).
const xpMaxDe = (b) => 2 * b.questions.length + 5
const xpVisible = (b) => userStore.isAuthenticated && faits[b.numero] === false
const xpRestants = computed(() => blocs.value.filter(xpVisible).reduce((s, b) => s + xpMaxDe(b), 0))

const repondues = computed(() => serie.value.filter((i) => resultats[i] !== undefined).length)
const bonnes = computed(() => serie.value.filter((i) => resultats[i] === true).length)
const erreurs = computed(() => serie.value.filter((i) => resultats[i] === false))
const note = computed(() => (serie.value.length ? (20 * bonnes.value) / serie.value.length : 0))

// Mêmes seuils que le bulletin et les cartes « Mes quiz » : 14 et 10
const ton = (n) => (n >= 14 ? 'ok' : n >= 10 ? 'moyen' : 'faible')
const tonFin = computed(() => ton(note.value))
const virgule = (n) => (Math.round(n * 10) / 10).toLocaleString('fr-FR', { maximumFractionDigits: 1 })
const inline = (texte) => renderInline(texte || '')

// Moyenne du chapitre : celle du serveur (moyenne des dernières notes, comme au
// bulletin) ; à défaut, la même moyenne calculée ici.
const moyenne = computed(() => {
  if (moyenneServeur.value !== null) return moyenneServeur.value
  const notes = blocs.value.map((b) => records[b.numero]?.derniere).filter((n) => typeof n === 'number')
  return notes.length ? notes.reduce((s, n) => s + n, 0) / notes.length : null
})

const ETATS = {
  acquis: { cle: 'acquis', label: 'Acquis', pill: 'es-pill--done' },
  encours: { cle: 'encours', label: 'En cours', pill: 'es-pill--progress' },
  revoir: { cle: 'revoir', label: 'À revoir', pill: 'es-pill--review' }
}
const bilanParties = computed(() => (bloc.value?.parties || [])
  .map((nom) => {
    const ids = serie.value.filter((i) => questions.value[i]?.partie === nom)
    const ok = ids.filter((i) => resultats[i] === true).length
    const etat = ok === ids.length ? ETATS.acquis : ok * 2 >= ids.length ? ETATS.encours : ETATS.revoir
    return { nom, total: ids.length, bonnes: ok, etat, ids }
  })
  .filter((p) => p.total > 0))

const itemRecap = (i) => ({
  idx: i,
  num: serie.value.indexOf(i) + 1,
  theme: questions.value[i]?.theme || 'Question',
  statut: resultats[i] === true ? 'ok' : passees[i] ? 'passee' : 'ko'
})
const recap = computed(() => {
  if (revision.value) return [{ nom: null, etat: null, questions: serie.value.map(itemRecap) }]
  const groupes = bilanParties.value.map((p) => ({ nom: p.nom, etat: p.etat, questions: p.ids.map(itemRecap) }))
  const rangees = new Set(bilanParties.value.flatMap((p) => p.ids))
  const autres = serie.value.filter((i) => !rangees.has(i))
  if (autres.length) groupes.push({ nom: 'Autres questions', etat: null, questions: autres.map(itemRecap) })
  return groupes
})

const message = computed(() => {
  const n = serie.value.length
  const r = n ? bonnes.value / n : 0
  const e = erreurs.value.length
  const tes = e > 1 ? 'tes erreurs' : 'ton erreur'
  if (revision.value) {
    return r === 1
      ? { titre: 'Toutes tes erreurs sont corrigées !', texte: 'Bravo, tu as retenu la leçon. Refais le quiz en entier dans quelques jours pour bien l’ancrer.' }
      : { titre: 'Encore un petit effort', texte: `Relis la correction de ${tes}, puis réessaie : chaque correction t’explique la méthode.` }
  }
  if (r === 1) {
    const texte = suivantBloc.value
      ? (suivantBloc.value.exercice ? 'Sans faute ! Place à l’épreuve de synthèse, en conditions d’examen.' : `Sans faute ! Enchaîne avec le quiz ${suivantBloc.value.numero}.`)
      : 'Tu maîtrises ce chapitre. Les exercices corrigés t’attendent pour aller plus loin.'
    return { titre: 'Parfait !', texte }
  }
  if (note.value >= 14) return { titre: 'Très bien !', texte: `Presque tout est acquis. Refais ${tes} pour viser le sans-faute.` }
  if (note.value >= 10) return { titre: 'C’est un bon début', texte: `Relis la correction de ${tes}, puis refais-${e > 1 ? 'les' : 'la'} : chaque correction t’explique la méthode.` }
  return { titre: 'Continue, tu vas y arriver', texte: 'Relis dans le cours les parties à revoir, puis retente ce quiz : tu verras la différence.' }
})

// Bouton principal de la fin : quiz suivant, sinon refaire ses erreurs, sinon les exercices
const primaire = computed(() => {
  if (suivantBloc.value && !revision.value) return 'suivant'
  if (erreurs.value.length) return 'erreurs'
  if (!revision.value) return 'exercices'
  return 'recommencer'
})

/* ---------- Notes enregistrées ---------- */
// Élève connecté : la note de chaque quiz complet est enregistrée sur son compte
// (tableau de bord, bulletin, suivi parent) ; les notes affichées viennent du
// serveur. Sans compte (aperçu local), elles sont gardées sur l'appareil.
const cleLocale = (num) => `optitab.quiz.invite.${props.notionId}.${num}`
function lireLocal(num) {
  try {
    const r = JSON.parse(localStorage.getItem(cleLocale(num)) || 'null')
    return r && typeof r.derniere === 'number' ? { derniere: r.derniere, meilleure: r.meilleure ?? r.derniere, essais: r.essais || 1 } : null
  } catch {
    return null
  }
}
function ecrireLocal(num, rec) {
  try {
    localStorage.setItem(cleLocale(num), JSON.stringify({ ...rec, date: new Date().toISOString() }))
  } catch {
    /* stockage indisponible : la note reste pour cette visite */
  }
}

async function lireRecords({ force = false } = {}) {
  let chapitre = null
  if (userStore.isAuthenticated) {
    const p = await chargerProgression({ force }).catch(() => null)
    chapitre = (p?.chapitres || progression.value?.chapitres || []).find((c) => String(c.id) === String(props.notionId)) || null
  }
  blocs.value.forEach((b) => {
    let rec = null
    if (chapitre) {
      const pq = chapitre.quiz?.par_quiz?.[String(b.numero)]
      faits[b.numero] = !!pq
      if (pq) rec = { derniere: pq.derniere, meilleure: pq.meilleure, essais: pq.essais }
    } else {
      delete faits[b.numero]
      if (!userStore.isAuthenticated) rec = lireLocal(b.numero)
    }
    // Le serveur injoignable n'efface pas une note obtenue pendant cette visite
    if (rec) records[b.numero] = rec
    else if (chapitre || !userStore.isAuthenticated) delete records[b.numero]
  })
  moyenneServeur.value = chapitre?.quiz ? chapitre.quiz.derniere : null
}

function enregistrer() {
  const n = Math.round(note.value * 10) / 10
  const num = numero.value
  const avant = records[num]
  nouveauRecord.value = !!avant && n > avant.meilleure
  const rec = { derniere: n, meilleure: Math.max(n, avant?.meilleure ?? n), essais: (avant?.essais || 0) + 1 }
  records[num] = rec
  moyenneServeur.value = null
  if (!userStore.isAuthenticated) {
    ecrireLocal(num, rec)
    return
  }
  dernierEnvoi = {
    notion: Number(props.notionId),
    quiz: num,
    bonnes: bonnes.value,
    total: serie.value.length,
    parties: bilanParties.value.map((p) => ({ nom: p.nom, bonnes: p.bonnes, total: p.total, etat: p.etat.cle }))
  }
  envoyer()
}

function envoyer() {
  if (!dernierEnvoi) return
  const envoi = dernierEnvoi
  enregistrement.value = 'envoi'
  enregistrerNoteQuiz(envoi)
    .then((res) => {
      if (dernierEnvoi !== envoi) return
      const d = res?.data?.data || {}
      enregistrement.value = 'ok'
      faits[envoi.quiz] = true
      if (d.xp_gagnes > 0 || d.bonus_objectif > 0) {
        const avant = Number(userStore.level || 0)
        xpGagnes.value = d.xp_gagnes || 0
        userStore.xp = Number(d.xp ?? Number(userStore.xp || 0) + d.xp_gagnes)
        if (d.level !== undefined) userStore.level = Number(d.level)
        if (d.xp_to_next !== undefined) userStore.xp_to_next = Number(d.xp_to_next)
        if (Number(d.level) > avant) niveauAtteint.value = d.niveau_nom ? `${Number(d.level)} (${d.niveau_nom})` : Number(d.level)
      }
      if (d.objectif_atteint) objectifAtteint.value = Number(d.bonus_objectif) || 0
      if (d.badge?.titre) badgeGagne.value = d.badge.titre
      invalider()
      lireRecords({ force: true })
    })
    .catch(() => {
      if (dernierEnvoi === envoi) enregistrement.value = 'erreur'
    })
}

/* ---------- Déroulé ---------- */
const racine = ref(null)
// Un double clic sur « Voir mon résultat » ne doit pas cliquer aussi sur l'écran
// de résultat qui apparaît au même endroit (recommencer, quitter…)
let finDepuis = 0
function filtrerClic(e) {
  if (Date.now() - finDepuis < 450) {
    e.preventDefault()
    e.stopPropagation()
  }
}
const jeuRef = ref(null)
const continuerRef = ref(null)

function demarrer(liste = null, num = null) {
  if (num !== null) numero.value = num
  revision.value = Array.isArray(liste)
  Object.keys(resultats).forEach((i) => delete resultats[i])
  Object.keys(passees).forEach((i) => delete passees[i])
  // Les questions gardent l'ordre du fichier (l'épreuve de synthèse s'enchaîne)
  serie.value = revision.value ? [...liste] : questions.value.map((_, i) => i)
  position.value = 0
  serieBonnes.value = 0
  confirmation.value = false
  contexteOuvert.value = true
  nouveauRecord.value = false
  xpGagnes.value = 0
  niveauAtteint.value = null
  objectifAtteint.value = 0
  badgeGagne.value = ''
  enregistrement.value = ''
  dernierEnvoi = null
  essai.value += 1
  etat.value = 'jeu'
  nextTick(() => amener(racine.value, { seulementSiCache: true }))
}

function noter(ok, passee = false) {
  const idx = serie.value[position.value]
  resultats[idx] = ok
  if (passee) passees[idx] = true
  else delete passees[idx]
  serieBonnes.value = ok ? serieBonnes.value + 1 : 0
}

function suivant() {
  if (etat.value !== 'jeu') return
  confirmation.value = false
  if (position.value < serie.value.length - 1) {
    position.value += 1 // le défilement se fait à l'apparition de la question (calerQuestion)
    return
  }
  if (!revision.value) enregistrer()
  finDepuis = Date.now()
  etat.value = 'fin'
  nextTick(() => amener(racine.value, { seulementSiCache: true }))
}

// Question suivante : la nouvelle question s'affiche directement en haut, sous les
// onglets. On défile d'un coup au moment où l'ancienne a fini de s'effacer et où la
// nouvelle est encore transparente : ni page à moitié vide (la correction lue était
// plus longue), ni va-et-vient de l'écran, surtout sur téléphone.
function calerQuestion() {
  amener(racine.value, { seulementSiCache: true, lisse: false })
}

// Quitter en cours de route : on demande confirmation dès qu'une réponse est donnée
function demanderQuitter() {
  if (!repondues.value) return quitter()
  confirmation.value = true
  nextTick(() => continuerRef.value?.focus())
}
function quitter() {
  confirmation.value = false
  retourListe()
}
function retourListe() {
  etat.value = 'liste'
  nextTick(() => amener(racine.value, { seulementSiCache: true }))
}

async function charger() {
  loading.value = true
  etat.value = 'liste'
  numero.value = 1
  Object.keys(records).forEach((k) => delete records[k])
  Object.keys(faits).forEach((k) => delete faits[k])
  moyenneServeur.value = null
  try {
    const q = await chargerQuiz(props.notionId)
    quiz.value = Array.isArray(q?.quiz) && q.quiz.length ? q : null
  } catch {
    quiz.value = null
  }
  if (quiz.value) await lireRecords()
  loading.value = false
  composer()
}

/* ---------- Formules ---------- */
// Titres, noms de parties et énoncé de l'épreuve peuvent contenir des formules
const listeRef = ref(null)
const finRef = ref(null)
const titreJeuRef = ref(null)
const contexteRef = ref(null)
const contexteHtml = computed(() => {
  const t = bloc.value?.contexte || ''
  return t ? renderOptitabDoc(isOptitabDoc(t) ? t : `${OPTITAB_MARKER}\n${t}`, { context: 'statement' }) : ''
})
async function composer() {
  await nextTick()
  const els = etat.value === 'liste' ? [listeRef.value] : etat.value === 'fin' ? [finRef.value] : [titreJeuRef.value, contexteRef.value]
  const cibles = els.filter(Boolean)
  if (!cibles.length) return
  try {
    await typesetElements(cibles)
    tuneMathOverflow(cibles)
  } catch {
    /* formules laissées en texte */
  }
}
watch(etat, composer)
watch(numero, () => { if (etat.value === 'jeu') composer() })

onMounted(charger)
watch(() => props.notionId, charger)
</script>

<style scoped>
.cq {
  max-width: 860px;
  margin: 0 auto;
}

.cq-card {
  padding: 28px 32px;
}

.cq-empty {
  padding: 40px 20px;
}

.cq-chargement {
  display: grid;
  gap: 14px;
}

/* ============ Les quiz du chapitre ============ */
.cq-liste {
  display: grid;
  gap: 14px;
}

.cq-intro {
  display: flex;
  align-items: center;
  gap: 20px;
  padding: 24px 28px;
  background:
    radial-gradient(520px 200px at 0% 0%, var(--es-green-50), transparent 70%),
    #fff;
}

.cq-intro__ico {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  align-self: flex-start;
  flex-shrink: 0;
  width: 56px;
  height: 56px;
  border-radius: 16px;
  background: var(--es-green-700);
  color: #fff;
  box-shadow: 0 8px 20px rgba(59, 133, 68, 0.22);
}

.cq-intro__ico svg {
  width: 28px;
  height: 28px;
}

.cq-intro__texte {
  flex: 1;
  min-width: 0;
}

.cq-intro__titre {
  margin-top: 4px !important;
  font-size: clamp(20px, 2.2vw, 24px);
  font-weight: 700;
  line-height: 1.25;
}

.cq-intro__sous {
  margin-top: 6px !important;
  font-size: 15px;
  line-height: 1.55;
  color: var(--es-ink-soft);
}

.cq-intro__faits {
  display: flex;
  flex-wrap: wrap;
  gap: 6px 18px;
  margin: 12px 0 0;
  padding: 0;
  font-size: 13px;
  font-weight: 600;
  color: var(--es-muted);
  list-style: none;
}

.cq-intro__faits li {
  display: inline-flex;
  align-items: center;
  gap: 6px;
}

.cq-intro__faits svg {
  width: 17px;
  height: 17px;
  color: var(--es-green-700);
}

.cq-intro__faits .is-xp {
  color: var(--es-green-700);
}

.cq-intro__suivi {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
  flex-shrink: 0;
  min-width: 128px;
  padding-left: 20px;
  border-left: 1px solid var(--es-line);
  text-align: center;
}

.cq-intro__compte {
  display: inline-flex;
  align-items: baseline;
  line-height: 1;
}

.cq-intro__compte strong {
  font-size: 24px;
  font-weight: 700;
}

.cq-intro__compte small {
  font-size: 14px;
  font-weight: 600;
  color: var(--es-muted);
}

.cq-intro__legende {
  display: flex;
  flex-direction: column;
  gap: 2px;
  font-size: 12px;
  font-weight: 600;
  color: var(--es-muted);
}

.cq-intro__legende strong {
  font-size: 14px;
}

.cq-intro__aide {
  font-weight: 500;
}

.is-ok {
  --ton: var(--es-green-700);
  --ton-fond: var(--es-green-50);
  --ton-trait: var(--es-green);
}

.is-moyen {
  --ton: var(--es-navy);
  --ton-fond: var(--es-navy-50);
  --ton-trait: var(--es-navy);
}

.is-faible {
  --ton: var(--es-orange-700);
  --ton-fond: var(--es-orange-50);
  --ton-trait: var(--es-orange);
}

.cq-intro__legende strong.is-ok,
.cq-intro__legende strong.is-moyen,
.cq-intro__legende strong.is-faible {
  color: var(--ton);
}

.cq-anneau :deep(.ring__fill) {
  stroke: var(--ton-trait, var(--es-navy));
}

/* Le parcours : une ligne par quiz, reliées par un trait */
.cq-parcours {
  margin: 0;
  padding: 10px 24px;
  list-style: none;
}

.cq-quiz {
  position: relative;
}

.cq-quiz__ligne {
  position: relative;
  display: grid;
  grid-template-columns: 44px minmax(0, 1fr) auto;
  align-items: center;
  gap: 18px;
  padding: 18px 0;
}

/* trait vertical d'un numéro au suivant (pas vers l'épreuve de synthèse) */
.cq-quiz.avec-trait .cq-quiz__ligne::after {
  content: '';
  position: absolute;
  left: 21px;
  top: 68px;
  bottom: -12px;
  width: 2px;
  border-radius: 2px;
  background: var(--es-line);
}

.cq-quiz.is-fait .cq-quiz__ligne::after {
  background: var(--es-green);
}

.cq-quiz__num {
  position: relative;
  z-index: 1;
  align-self: start;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 44px;
  height: 44px;
  border: 2px solid var(--es-line-strong);
  border-radius: 50%;
  background: #fff;
  font-size: 17px;
  font-weight: 700;
  color: var(--es-muted);
}

.cq-quiz__num svg {
  width: 22px;
  height: 22px;
}

.cq-quiz.is-conseille .cq-quiz__num {
  border-color: var(--es-green-700);
  background: var(--es-green-700);
  color: #fff;
  box-shadow: 0 0 0 5px var(--es-green-50);
}

.cq-quiz.is-fait .cq-quiz__num {
  border-color: var(--es-green);
  background: var(--es-green-50);
  color: var(--es-green-700);
}

.cq-quiz__corps {
  min-width: 0;
}

.cq-quiz__kicker {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 4px 10px;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  color: var(--es-muted);
}

.cq-quiz__conseil {
  padding: 2px 8px;
  border-radius: 999px;
  background: var(--es-green-50);
  font-size: 11px;
  letter-spacing: 0.02em;
  text-transform: none;
  color: var(--es-green-700);
}

.cq-quiz__titre {
  margin-top: 3px !important;
  font-size: 17px;
  font-weight: 700;
  line-height: 1.3;
}

.cq-quiz__intro {
  margin-top: 4px !important;
  font-size: 14px;
  line-height: 1.5;
  color: var(--es-ink-soft);
}

.cq-quiz__infos {
  display: flex;
  flex-wrap: wrap;
  gap: 4px 16px;
  margin: 8px 0 0;
  padding: 0;
  font-size: 13px;
  font-weight: 600;
  color: var(--es-muted);
  list-style: none;
}

.cq-quiz__infos li {
  display: inline-flex;
  align-items: center;
  gap: 5px;
}

.cq-quiz__infos svg {
  width: 16px;
  height: 16px;
}

.cq-quiz__infos .is-xp {
  color: var(--es-green-700);
}

.cq-quiz__action {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 8px;
}

.cq-quiz__resultat {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 2px;
}

.cq-note-pastille {
  display: inline-flex;
  align-items: baseline;
  gap: 1px;
  padding: 4px 10px;
  border-radius: 10px;
  background: var(--ton-fond);
  line-height: 1.1;
  color: var(--ton);
}

.cq-note-pastille strong {
  font-size: 18px;
  font-weight: 700;
}

.cq-note-pastille small {
  font-size: 12px;
  font-weight: 600;
}

.cq-quiz__meilleure {
  font-size: 12px;
  font-weight: 600;
  color: var(--es-muted);
}

.cq-quiz__go {
  min-width: 140px;
}

/* L'épreuve de synthèse : séparée des 3 quiz */
.cq-quiz--exercice {
  margin-top: 6px;
  padding-top: 8px;
  border-top: 1px dashed var(--es-line-strong);
}

.cq-quiz--exercice:not(.is-fait):not(.is-conseille) .cq-quiz__num {
  border-color: var(--es-navy-100);
  background: var(--es-navy-50);
  color: var(--es-navy);
}

/* ============ Questions ============ */
.cq-jeu__tete {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 12px;
}

.cq-jeu__quitter {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  width: 40px;
  height: 40px;
  border: 1px solid var(--es-line-strong);
  border-radius: 12px;
  background: #fff;
  color: var(--es-ink-soft);
  cursor: pointer;
  transition: border-color 0.15s ease, background-color 0.15s ease, color 0.15s ease;
}

.cq-jeu__quitter:hover {
  border-color: var(--es-navy);
  background: var(--es-navy-50);
  color: var(--es-navy);
}

.cq-jeu__quitter svg {
  width: 20px;
  height: 20px;
}

.cq-jeu__titres {
  flex: 1;
  min-width: 0;
}

.cq-jeu__kicker {
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  color: var(--es-green-700);
}

/* Titre du quiz : deux lignes au plus (les titres font jusqu'à ~50 caractères) */
.cq-jeu__nom {
  display: -webkit-box;
  overflow: hidden;
  -webkit-box-orient: vertical;
  -webkit-line-clamp: 2;
  line-clamp: 2;
  font-size: 15px;
  font-weight: 700;
  line-height: 1.3;
  color: var(--es-ink);
}

.cq-flamme {
  display: inline-flex;
  flex-shrink: 0;
  align-items: center;
  gap: 4px;
  height: 30px;
  padding: 0 10px;
  border-radius: 999px;
  background: var(--es-orange-50);
  font-size: 13px;
  font-weight: 700;
  color: var(--es-orange-700);
  animation: cq-pop 0.3s ease;
}

.cq-flamme svg {
  width: 16px;
  height: 16px;
}

@keyframes cq-pop {
  from {
    transform: scale(0.8);
    opacity: 0;
  }
}


.cq-barre {
  display: flex;
  gap: 5px;
  margin-bottom: 14px;
}

.cq-barre__seg {
  flex: 1;
  height: 8px;
  border-radius: 4px;
  background: var(--es-line);
  transition: background-color 0.25s ease;
}

.cq-barre__seg.is-now {
  background: var(--es-navy);
}

.cq-barre__seg.is-ok {
  background: var(--es-green);
}

.cq-barre__seg.is-ko {
  background: var(--es-orange);
}

.cq-confirme {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 10px 16px;
  margin-bottom: 14px;
  padding: 14px 16px;
  border: 1px solid rgba(232, 145, 45, 0.45);
  border-radius: 14px;
  background: var(--es-orange-50);
  font-size: 14px;
  color: var(--es-ink-soft);
}

.cq-confirme strong {
  margin-right: 6px;
  color: var(--es-ink);
}

.cq-confirme__btns {
  display: flex;
  gap: 8px;
}

/* Énoncé commun de l'épreuve de synthèse */
.cq-contexte {
  margin-bottom: 14px;
  overflow: hidden;
  border-left: 4px solid var(--es-navy);
}

.cq-contexte summary {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 14px 18px;
  font-size: 14px;
  font-weight: 700;
  color: var(--es-navy);
  list-style: none;
  cursor: pointer;
}

.cq-contexte summary::-webkit-details-marker {
  display: none;
}

.cq-contexte summary svg {
  width: 20px;
  height: 20px;
  flex-shrink: 0;
}

.cq-contexte summary span {
  flex: 1;
}

.cq-contexte__chevron {
  transition: transform 0.2s ease;
}

.cq-contexte[open] .cq-contexte__chevron {
  transform: rotate(180deg);
}

.cq-contexte__corps {
  padding: 0 18px 16px;
}

.cq-contexte__texte {
  font-size: 16px;
  line-height: 1.6;
}

/* Même réglage que QuizQuestion.vue : une fraction en ligne ne touche pas la ligne du dessus. */
.cq-contexte__texte :deep(mjx-container:not([display='true']) > svg) {
  margin-top: 5px;
}

.cq-contexte__fig {
  margin-top: 12px;
}

/* Passage d'une question à la suivante */
.cq-q-enter-active,
.cq-q-leave-active {
  transition: opacity 0.16s ease, transform 0.16s ease;
}

.cq-q-leave-active {
  pointer-events: none;
}

.cq-q-enter-from {
  opacity: 0;
  transform: translateY(8px);
}

.cq-q-leave-to {
  opacity: 0;
}

/* ============ Résultat ============ */
.cq-fin {
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
}

.cq-fin__quiz {
  max-width: 560px;
  margin: 4px 0 18px !important;
  font-size: 15px;
  font-weight: 600;
  color: var(--es-ink-soft);
}

.cq-note {
  display: flex;
  flex-direction: column;
  align-items: center;
  line-height: 1;
}

.cq-note strong {
  font-size: 36px;
  font-weight: 700;
  color: var(--ton, var(--es-ink));
}

.cq-note small {
  margin-top: 4px;
  font-size: 14px;
  font-weight: 600;
  color: var(--es-muted);
}

.cq-fin__titre {
  margin-top: 16px !important;
  font-size: 24px;
  font-weight: 700;
}

.cq-fin__score {
  margin-top: 4px !important;
  font-size: 14px;
  font-weight: 600;
  color: var(--es-muted);
}

.cq-fin__texte {
  max-width: 520px;
  margin-top: 8px !important;
  font-size: 15px;
  line-height: 1.55;
  color: var(--es-ink-soft);
}

.cq-fin__badges {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 8px;
  margin-top: 14px;
}

.cq-badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 6px 12px;
  border-radius: 999px;
  font-size: 14px;
  font-weight: 600;
}

.cq-badge svg {
  width: 18px;
  height: 18px;
}

.cq-badge--xp {
  background: var(--es-green-50);
  color: var(--es-green-700);
}

.cq-badge--xp strong {
  font-size: 15px;
}

.cq-badge--objectif {
  background: var(--es-orange-50);
  color: var(--es-orange-700);
}

.cq-badge--record {
  background: var(--es-orange-50);
  color: var(--es-orange-700);
}

/* Bilan par partie */
.cq-recap {
  width: 100%;
  margin-top: 24px;
  padding: 18px;
  border: 1px solid var(--es-line);
  border-radius: 14px;
  background: var(--es-bg);
  text-align: left;
}

.cq-recap__titre {
  margin-bottom: 12px !important;
  font-size: 15px;
  font-weight: 700;
}

.cq-recap__groupes {
  display: grid;
  gap: 10px;
  margin: 0;
  padding: 0;
  list-style: none;
}

.cq-groupe {
  padding: 12px 14px;
  border-radius: 12px;
  background: #fff;
}

.cq-groupe__tete {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  margin-bottom: 8px;
}

.cq-groupe__nom {
  min-width: 0;
  font-size: 14px;
  font-weight: 700;
  color: var(--es-ink);
}

.cq-groupe__questions {
  display: grid;
  gap: 4px;
  margin: 0;
  padding: 0;
  list-style: none;
}

.cq-rq {
  display: flex;
  align-items: center;
  gap: 8px;
  min-height: 32px;
  font-size: 14px;
}

.cq-rq svg {
  width: 19px;
  height: 19px;
  flex-shrink: 0;
}

.cq-rq.is-ok svg {
  color: var(--es-green-700);
}

.cq-rq.is-ko svg {
  color: var(--es-orange);
}

.cq-rq.is-passee svg {
  color: var(--es-navy);
}

.cq-rq__num {
  flex-shrink: 0;
  font-weight: 700;
  color: var(--es-ink-soft);
}

.cq-rq__theme {
  flex: 1;
  min-width: 0;
  color: var(--es-ink-soft);
}

.cq-rq__statut {
  flex-shrink: 0;
  font-size: 12px;
  font-weight: 700;
  color: var(--es-muted);
}

.cq-rq.is-ok .cq-rq__statut {
  color: var(--es-green-700);
}

.cq-rq.is-ko .cq-rq__statut {
  color: var(--es-orange-700);
}

.cq-recap__cours {
  margin-top: 12px;
  border: 0;
  background: none;
  font-family: var(--es-font);
  cursor: pointer;
}

/* Actions */
.cq-fin__actions {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 10px;
  width: 100%;
  margin-top: 24px;
}

.cq-fin__actions .es-btn {
  max-width: 100%;
  white-space: normal;
}

.cq-fin__actions .es-btn--green {
  min-width: 260px;
}

.cq-fin__saut {
  flex-basis: 100%;
  height: 0;
}

.cq-enreg {
  display: inline-flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: center;
  gap: 6px;
  min-height: 22px;
  margin-top: 16px !important;
  font-size: 13px;
  font-weight: 600;
  color: var(--es-muted);
}

.cq-enreg svg {
  width: 17px;
  height: 17px;
}

.cq-enreg.is-ok svg {
  color: var(--es-green-700);
}

.cq-enreg.is-erreur {
  color: var(--es-orange-700);
}

.cq-enreg .es-link {
  border: 0;
  background: none;
  font-family: var(--es-font);
  font-size: 13px;
  cursor: pointer;
}

.cq-fin__liens {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 8px 22px;
  width: 100%;
  margin-top: 16px;
  padding-top: 16px;
  border-top: 1px solid var(--es-line);
}

.cq-fin__liens .es-link {
  border: 0;
  background: none;
  font-family: var(--es-font);
  cursor: pointer;
}

/* ============ Téléphone ============ */
@media (max-width: 720px) {
  .cq-intro {
    flex-wrap: wrap;
    padding: 20px 18px;
  }

  .cq-intro__ico {
    display: none;
  }

  .cq-intro__texte {
    flex-basis: 100%;
  }

  .cq-intro__suivi {
    flex-direction: row;
    gap: 14px;
    width: 100%;
    padding: 14px 0 0;
    border-top: 1px solid var(--es-line);
    border-left: 0;
    text-align: left;
  }

  .cq-parcours {
    padding: 4px 16px;
  }

  .cq-quiz__ligne {
    grid-template-columns: 40px minmax(0, 1fr);
    align-items: start;
    gap: 6px 14px;
    padding: 16px 0;
  }

  .cq-quiz__num {
    width: 40px;
    height: 40px;
    font-size: 16px;
  }

  .cq-quiz.avec-trait .cq-quiz__ligne::after {
    left: 19px;
    top: 62px;
    bottom: -10px;
  }

  .cq-quiz__action {
    grid-column: 2;
    flex-direction: row;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    margin-top: 6px;
  }

  .cq-quiz__resultat {
    flex-direction: row;
    align-items: center;
    gap: 8px;
  }

  .cq-quiz__go {
    flex: 1;
    min-width: 130px;
  }

  .cq-card {
    padding: 22px 16px;
  }

  .cq-jeu__tete {
    gap: 10px;
  }

  .cq-contexte summary {
    padding: 12px 14px;
  }

  .cq-contexte__corps {
    padding: 0 14px 14px;
  }

  .cq-recap {
    padding: 14px 12px;
  }

  .cq-groupe {
    padding: 10px 12px;
  }

  .cq-fin__actions .es-btn {
    width: 100%;
  }

  .cq-fin__actions .es-btn--green {
    min-width: 0;
  }

  .cq-fin__saut {
    display: none;
  }

  .cq-flamme {
    padding: 0 8px;
  }
}

@media (prefers-reduced-motion: reduce) {
  .cq-q-enter-active,
  .cq-q-leave-active {
    transition: none;
  }

  .cq-flamme {
    animation: none;
  }
}
</style>
