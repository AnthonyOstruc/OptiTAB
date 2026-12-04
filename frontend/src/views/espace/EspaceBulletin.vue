<template>
  <EspaceLayout :title="titrePage" :parent="mode === 'parent' ? true : null" :prof="mode === 'prof' ? true : null" :back="retour">
    <router-link v-if="retour" :to="retour.to" class="es-link bu-back">
      <ChevronLeftIcon aria-hidden="true" />
      {{ retour.texte }}
    </router-link>

    <div v-if="loading" class="es-card bu-card">
      <div class="es-skeleton" style="height: 44px; width: 55%"></div>
      <div class="es-skeleton" style="height: 120px; margin-top: 18px"></div>
      <div class="es-skeleton" style="height: 220px; margin-top: 18px"></div>
    </div>

    <p v-else-if="!progression" class="es-empty">
      <strong>Bulletin indisponible</strong>
      {{ mode === 'eleve' ? 'Réessaie dans un instant.' : 'Cet élève n’est pas lié à votre compte, ou n’a pas encore accepté votre demande.' }}
    </p>

    <template v-else>
      <!-- En-tête du bulletin -->
      <header class="es-card bu-head">
        <div class="bu-head__id">
          <span class="bu-head__ico" aria-hidden="true"><DocumentChartBarIcon /></span>
          <div>
            <p class="es-kicker">Bulletin des quiz</p>
            <h1 class="es-h1 bu-head__nom">{{ nomEleve }}</h1>
            <p class="bu-head__meta">
              <span v-if="classe" class="es-pill es-pill--progress es-pill--plain">{{ classe }}</span>
              <span>Édité le {{ dateEdition }}</span>
            </p>
          </div>
        </div>
        <button type="button" class="es-btn es-btn--ghost es-btn--sm bu-imprimer" @click="imprimer">
          <PrinterIcon aria-hidden="true" />
          Imprimer
        </button>
      </header>

      <p v-if="!disponibles.length" class="es-empty bu-vide">
        <strong>Les quiz de cette classe arrivent bientôt</strong>
        Dès qu’un chapitre a son quiz, sa note sur 20 apparaît ici.
      </p>

      <template v-else>
        <!-- Une matière à la fois, comme sur la page Chapitres (toutes à l'impression) -->
        <OngletsMatieres v-model="matiereCourante" :matieres="matieres" class="bu-onglets" />

        <section
          v-for="m in blocs"
          v-show="m.id === matiereCourante"
          :key="m.id"
          :class="['bu-matiere', { 'bu-matiere--vide': !m.disponibles.length }]"
          :aria-labelledby="`bu-m-${m.id}`"
        >
          <!-- Titre lu par les lecteurs d'écran et imprimé ; à l'écran, l'onglet suffit -->
          <h2 :id="`bu-m-${m.id}`" class="bu-matiere__titre">{{ m.titre }}</h2>

          <p v-if="!m.disponibles.length" class="es-empty bu-vide">
            <strong>Les quiz de {{ m.nomMinuscule }} arrivent bientôt</strong>
            Dès qu’un chapitre a son quiz, sa note sur 20 apparaît ici.
          </p>

          <template v-else>
            <!-- Synthèse de la matière -->
            <div class="bu-kpis">
              <div class="es-card bu-kpi">
                <span class="bu-kpi__label">Moyenne</span>
                <span v-if="m.faits.length" :class="['bu-kpi__valeur', `bu-ton--${ton(m.moyenne)}`]">{{ virgule(m.moyenne) }}<small>/20</small></span>
                <span v-else class="bu-kpi__valeur bu-kpi__valeur--vide">—</span>
                <span class="bu-kpi__aide">moyenne des chapitres évalués</span>
              </div>
              <div class="es-card bu-kpi">
                <span class="bu-kpi__label">Chapitres évalués</span>
                <span class="bu-kpi__valeur">{{ m.faits.length }}<small>/{{ m.disponibles.length }}</small></span>
                <span class="bu-kpi__barre" aria-hidden="true"><span :style="{ width: `${(100 * m.faits.length) / m.disponibles.length}%` }"></span></span>
              </div>
              <div class="es-card bu-kpi">
                <span class="bu-kpi__label">Chapitres acquis</span>
                <span class="bu-kpi__valeur bu-ton--ok">{{ m.acquis.length }}</span>
                <span class="bu-kpi__aide">note de 14/20 ou plus</span>
              </div>
            </div>

            <div class="es-card bu-appreciation">
              <h3 class="bu-appreciation__titre">
                <ChatBubbleBottomCenterTextIcon aria-hidden="true" />
                Appréciation
              </h3>
              <p>{{ m.appreciation }}</p>
            </div>

            <!-- Notes par thème -->
            <article v-for="t in m.themes" :key="t.id" class="es-card bu-theme" :style="t.visuel.style">
              <header class="bu-theme__head">
                <span class="bu-theme__ico" aria-hidden="true"><component :is="t.visuel.icone" /></span>
                <h3 class="bu-theme__titre">{{ t.titre }}</h3>
                <span v-if="t.moyenne !== null" :class="['bu-moy', `bu-ton--${ton(t.moyenne)}`]">{{ virgule(t.moyenne) }}/20</span>
                <span v-else class="bu-moy bu-moy--vide">à commencer</span>
              </header>

              <div class="bu-lignes" role="table" :aria-label="`Notes du thème ${t.titre}`">
                <div class="bu-ligne bu-ligne--tete" role="row">
                  <span role="columnheader">Chapitre</span>
                  <span role="columnheader">Moyenne</span>
                  <span role="columnheader">{{ enteteQuiz(t.chapitres) }}</span>
                  <span role="columnheader">Bilan</span>
                </div>
                <div v-for="c in t.chapitres" :key="c.id" class="bu-ligne" role="row">
                  <span class="bu-ligne__chap" role="cell">
                    <router-link v-if="mode === 'eleve'" :to="chapitreLink(c.id, 'quiz')" class="bu-lien">{{ c.titre }}</router-link>
                    <strong v-else>{{ c.titre }}</strong>
                    <span v-if="c.quiz" class="bu-ligne__quand">{{ depuis(c.quiz.quand) }}</span>
                    <span v-if="c.quiz?.a_revoir?.length" class="bu-ligne__revoir" v-html="`À revoir : ${c.quiz.a_revoir.map(inline).join(' · ')}`"></span>
                  </span>
                  <template v-if="c.quiz">
                    <span role="cell" :class="['bu-note', `bu-ton--${ton(c.quiz.derniere)}`]">
                      <strong>{{ virgule(c.quiz.derniere) }}</strong><small>/20</small>
                    </span>
                    <span role="cell" class="bu-quizs">
                      <span v-for="num in numerosQuiz(c.id)" :key="num" :class="['bu-q', notesQuiz(c)[num] !== null ? `bu-q--${ton(notesQuiz(c)[num])}` : 'bu-q--vide']" :title="num === EPREUVE_NUMERO ? 'Épreuve de synthèse' : `Quiz ${num}`">
                        <small>{{ num === EPREUVE_NUMERO ? 'Ép.' : `Q${num}` }}</small>{{ notesQuiz(c)[num] !== null ? virgule(notesQuiz(c)[num]) : '—' }}
                      </span>
                    </span>
                    <span role="cell" class="bu-cell bu-cell--bilan">
                      <span :class="['es-pill', etat(c.quiz.derniere).pill]">{{ etat(c.quiz.derniere).label }}</span>
                    </span>
                  </template>
                  <template v-else>
                    <span role="cell" class="bu-note bu-note--vide">—</span>
                    <span role="cell" class="bu-quizs bu-quizs--vide">aucun quiz passé</span>
                    <span role="cell" class="bu-cell bu-cell--bilan">
                      <router-link v-if="mode === 'eleve'" :to="chapitreLink(c.id, 'quiz')" class="es-btn es-btn--sm es-btn--green bu-faire">
                        Faire le quiz
                      </router-link>
                      <span v-else class="es-pill bu-pill--attente">Pas encore passé</span>
                    </span>
                  </template>
                </div>
              </div>
            </article>
          </template>

          <p v-if="m.disponibles.length && m.aVenir" class="bu-note-bas">
            {{ pluriel(m.aVenir, 'autre chapitre') }} de {{ m.nomMinuscule }} {{ m.aVenir > 1 ? 'auront' : 'aura' }} bientôt {{ m.aVenir > 1 ? 'leur' : 'son' }} quiz.
            Chaque chapitre a {{ m.nbQuizCourts }} quiz de 5 questions{{ m.avecEpreuve ? ' et une épreuve de synthèse' : '' }} ; le premier passage de chacun rapporte des XP.
          </p>
        </section>
      </template>
    </template>
  </EspaceLayout>
</template>

<script setup>
import { computed, nextTick, onMounted, ref, watch } from 'vue'
import { useRoute } from 'vue-router'
import { ChatBubbleBottomCenterTextIcon, ChevronLeftIcon, DocumentChartBarIcon, PrinterIcon } from '@heroicons/vue/24/outline'
import EspaceLayout from '@/components/espace/EspaceLayout.vue'
import OngletsMatieres from '@/components/espace/OngletsMatieres.vue'
import { getChildOverview, getChildProgression } from '@/api/progression'
import { useMatiereActive } from '@/composables/useMatiereActive'
import { useProgression } from '@/composables/useProgression'
import { useUserStore } from '@/stores/user'
import { EPREUVE_NUMERO, aUnQuiz, aUneEpreuve, numerosQuiz } from '@/data/quiz'
import { chapitreLink, ESPACE_ROUTES } from '@/config/espace'
import { depuis, pluriel } from '@/utils/espaceFormat'
import { indexThemes, visuelTheme } from '@/utils/espaceTheme'
import { renderInline } from '@/utils/optitabDoc'

// Bulletin des quiz de chapitre : élève (/bulletin), parent (/child/:id/bulletin)
// et professeur (/professeur/eleve/:id/bulletin). Les notes viennent de la
// progression (dernière note, meilleure note, nombre de passages par chapitre).
// Une matière à la fois (onglets, même choix que sur la page Chapitres) ;
// l'impression reprend toutes les matières, une par page.
const props = defineProps({
  // Aperçu local (route /apercu/bulletin, en développement seulement) : notes d'exemple.
  exemple: { type: Boolean, default: false }
})
const route = useRoute()
const userStore = useUserStore()
const { charger: chargerProgression } = useProgression()

const mode = computed(() => {
  if (route.path.startsWith('/professeur/')) return 'prof'
  if (route.params.childId) return 'parent'
  return 'eleve'
})
const loading = ref(true)
const progression = ref(null)
const eleve = ref(null)

const retour = computed(() => {
  const id = route.params.childId
  if (mode.value === 'parent') return { to: `/child/${id}`, label: 'Retour au suivi', texte: 'Suivi de l’élève' }
  if (mode.value === 'prof') return { to: `/professeur/eleve/${id}`, label: 'Retour à l’élève', texte: 'Fiche de l’élève' }
  return { to: ESPACE_ROUTES.accueil, label: 'Retour à l’accueil', texte: 'Accueil' }
})

const prenom = computed(() => (mode.value === 'eleve' ? userStore.firstName : eleve.value?.first_name) || '')
const nomEleve = computed(() => {
  const p = mode.value === 'eleve'
    ? { first_name: userStore.firstName, last_name: userStore.lastName }
    : eleve.value || {}
  return [p.first_name, p.last_name].filter(Boolean).join(' ') || 'Élève'
})
const titrePage = computed(() => (mode.value === 'eleve' ? 'Mon bulletin' : `Bulletin${prenom.value ? ` de ${prenom.value}` : ''}`))
const classe = computed(() => progression.value?.niveau || eleve.value?.niveau || userStore.niveau_pays?.nom || '')
const dateEdition = new Date().toLocaleDateString('fr-FR', { day: 'numeric', month: 'long', year: 'numeric' })

const chapitres = computed(() => progression.value?.chapitres || [])
// Seuls les chapitres qui ont un quiz figurent au bulletin.
const avecQuiz = (c) => props.exemple || aUnQuiz(c.id)
const disponibles = computed(() => chapitres.value.filter(avecQuiz))
const moyenneDe = (liste) => {
  const notes = liste.filter((c) => c.quiz).map((c) => c.quiz.derniere)
  return notes.length ? notes.reduce((s, n) => s + n, 0) / notes.length : null
}

// Matières de la classe (onglets) et matière affichée
const { matieres, matiereCourante } = useMatiereActive(chapitres)

// Une matière : synthèse, appréciation et notes par thème
const blocs = computed(() => {
  const themes = indexThemes(chapitres.value)
  return matieres.value.map((m) => {
    const tous = chapitres.value.filter((c) => c.matiere_id === m.id)
    const dispo = tous.filter(avecQuiz)
    const faits = dispo.filter((c) => c.quiz)
    const parTheme = new Map()
    dispo.forEach((c) => {
      if (!parTheme.has(c.theme_id)) {
        parTheme.set(c.theme_id, { id: c.theme_id, titre: c.theme, visuel: visuelTheme(c.theme, themes.get(c.theme_id)), chapitres: [] })
      }
      parTheme.get(c.theme_id).chapitres.push(c)
    })
    const titre = m.nom || 'Matière'
    return {
      id: m.id,
      titre,
      nomMinuscule: titre.toLowerCase(),
      disponibles: dispo,
      faits,
      acquis: faits.filter((c) => c.quiz.derniere >= 14),
      moyenne: moyenneDe(faits) ?? 0,
      aVenir: tous.length - dispo.length,
      // quiz de cours par chapitre : 3, ou 2 de la 6e au CE1 (la classe n'a qu'un des deux formats) ;
      // épreuve de synthèse partout sauf du CM2 au CE1
      nbQuizCourts: numerosQuiz((dispo[0] || tous[0])?.id).filter((n) => n !== EPREUVE_NUMERO).length,
      avecEpreuve: aUneEpreuve((dispo[0] || tous[0])?.id),
      themes: [...parTheme.values()].map((t) => ({ ...t, moyenne: moyenneDe(t.chapitres) })),
      appreciation: appreciationDe(faits, dispo)
    }
  })
})

function appreciationDe(faits, dispo) {
  const n = faits.length
  const tu = mode.value === 'eleve'
  const qui = tu ? 'Tu' : prenom.value || 'L’élève'
  if (!n) {
    return tu
      ? 'Aucun quiz passé pour l’instant. Commence par le chapitre en cours : 15 minutes suffisent, et le premier passage rapporte des XP.'
      : `${qui} n’a pas encore passé de quiz. Un quiz par chapitre, corrigé tout de suite, permet de vérifier ce qui est acquis.`
  }
  const m = moyenneDe(faits)
  const revoir = faits.filter((c) => c.quiz.derniere < 10).map((c) => c.titre)
  const aRevoir = revoir.length ? ` À reprendre en priorité : ${revoir.slice(0, 3).join(', ')}${revoir.length > 3 ? '…' : ''}.` : ''
  const reste = dispo.length - n
  const avance = reste > 0 ? ` ${pluriel(reste, 'chapitre')} ${reste > 1 ? 'restent' : 'reste'} à évaluer.` : ''
  if (m >= 16) return `${tu ? 'Excellent travail : tu maîtrises' : `Excellent travail : ${qui} maîtrise`} très bien les chapitres évalués.${aRevoir}${avance}`
  if (m >= 14) return `${tu ? 'Très bon travail : l’essentiel est acquis.' : `Très bon travail : l’essentiel est acquis par ${qui}.`} Refaire les erreurs permet de viser le sans-faute.${aRevoir}${avance}`
  if (m >= 12) return `Bon travail. ${tu ? 'Relis la fiche des chapitres les plus fragiles, puis refais leur quiz.' : 'Relire la fiche des chapitres les plus fragiles, puis refaire leur quiz, fera progresser la moyenne.'}${aRevoir}${avance}`
  if (m >= 10) return `Ensemble correct, mais encore fragile. ${tu ? 'Reprends le cours des parties « à revoir » avant de refaire les quiz.' : 'Reprendre le cours des parties « à revoir » avant de refaire les quiz est conseillé.'}${aRevoir}${avance}`
  return `Des bases à consolider. ${tu ? 'Reprends chaque chapitre dans l’ordre : cours, fiche, exercices faciles, puis le quiz.' : 'Reprendre chaque chapitre dans l’ordre (cours, fiche, exercices faciles, puis quiz) est conseillé.'}${aRevoir}${avance}`
}

const virgule = (n) => (Math.round(n * 10) / 10).toLocaleString('fr-FR', { maximumFractionDigits: 1 })
const ton = (n) => (n >= 14 ? 'ok' : n >= 10 ? 'moyen' : 'faible')
// Dernière note de chaque quiz du chapitre (null si pas encore passé)
const notesQuiz = (c) => {
  const pq = c?.quiz?.par_quiz || {}
  return Object.fromEntries(numerosQuiz(c?.id).map((n) => [n, pq[String(n)]?.derniere ?? null]))
}
// En-tête de colonne : « Quiz 1, 2, 3 et épreuve », « Quiz 1, 2 et épreuve » (6e) ou « Quiz 1 et 2 » (CM2 → CE1)
const enteteQuiz = (liste) => {
  const id = liste?.[0]?.id
  const cours = numerosQuiz(id).filter((n) => n !== EPREUVE_NUMERO)
  return aUneEpreuve(id) ? `Quiz ${cours.join(', ')} et épreuve` : `Quiz ${cours.slice(0, -1).join(', ')} et ${cours[cours.length - 1]}`
}
const etat = (n) => (n >= 14
  ? { label: 'Acquis', pill: 'es-pill--done' }
  : n >= 10 ? { label: 'En cours', pill: 'es-pill--progress' } : { label: 'À revoir', pill: 'es-pill--review' })
const inline = (t) => renderInline(t || '')

function exempleProgression() {
  const ilYa = (jours) => new Date(Date.now() - jours * 86400000).toISOString()
  const ch = (id, titre, theme_id, theme, quiz = null, matiere_id = 1, matiere = 'Mathématiques') => ({ id, titre, theme_id, theme, matiere_id, matiere, quiz })
  const pc = (id, titre, theme_id, theme, quiz = null) => ch(id, titre, theme_id, theme, quiz, 2, 'Physique-Chimie')
  const q = (notes, jours, a_revoir = []) => {
    const par_quiz = {}
    notes.forEach((v, i) => { if (v !== null) par_quiz[String(i + 1)] = { derniere: v, meilleure: v, essais: 1, quand: ilYa(jours), a_revoir: [] } })
    const vals = Object.values(par_quiz).map((x) => x.derniere)
    const moy = Math.round((10 * vals.reduce((a, b) => a + b, 0)) / vals.length) / 10
    return { derniere: moy, meilleure: moy, essais: vals.length, quand: ilYa(jours), a_revoir, faits: Object.keys(par_quiz).map(Number), par_quiz }
  }
  return {
    niveau: 'Terminale',
    chapitres: [
      ch(81, 'Suites : récurrence, limites et convergence', 1, 'Analyse', q([16, 12, 20, 15], 1)),
      ch(84, 'Continuité', 1, 'Analyse', q([12, null, null], 3, ['Théorème des valeurs intermédiaires'])),
      ch(85, 'Fonction exponentielle : rappels et compléments', 1, 'Analyse', q([20, 16, 16], 0.2)),
      ch(86, 'Fonction logarithme népérien', 1, 'Analyse', q([8, 12, null], 6, ['Équations avec $\\ln$', 'Croissances comparées'])),
      ch(87, 'Primitives et équations différentielles', 1, 'Analyse'),
      ch(90, 'Vecteurs, droites et plans de l’espace', 2, 'Géométrie dans l’espace', q([16, 12, null], 9)),
      ch(91, 'Orthogonalité et distances', 2, 'Géométrie dans l’espace'),
      ch(179, 'Probabilités conditionnelles', 3, 'Probabilités', q([20, 20, 20], 12)),
      pc(432, 'Transformations acide-base', 10, 'Constitution et transformations de la matière', q([12, 8, null], 2, ['Couples acide-base'])),
      pc(433, 'Méthodes physiques d’analyse', 10, 'Constitution et transformations de la matière', q([16, null, null], 4)),
      pc(434, 'Titrages pH-métriques et conductimétriques', 10, 'Constitution et transformations de la matière')
    ]
  }
}

function imprimer() {
  window.print()
}

async function charger() {
  loading.value = true
  try {
    if (props.exemple) {
      progression.value = exempleProgression()
    } else if (mode.value === 'eleve') {
      progression.value = await chargerProgression({ force: true })
    } else {
      const id = route.params.childId
      const [ov, prog] = await Promise.allSettled([getChildOverview(id), getChildProgression(id)])
      eleve.value = ov.status === 'fulfilled' ? ov.value?.data?.data?.child || null : null
      progression.value = prog.status === 'fulfilled' ? prog.value?.data?.data || null : null
    }
  } catch {
    progression.value = null
  } finally {
    loading.value = false
  }
  // Les parties « à revoir » peuvent contenir une formule ($e^{u}$) ; toutes les
  // matières sont dans la page (onglets masqués), une seule mise en forme suffit.
  await nextTick()
  try {
    const mj = window.MathJax
    if (mj?.startup?.promise) await mj.startup.promise
    if (mj?.typesetPromise) await mj.typesetPromise(Array.from(document.querySelectorAll('.bu-ligne__revoir')))
  } catch {
    /* texte laissé tel quel */
  }
}

onMounted(charger)
watch(() => route.fullPath, charger)
</script>

<style scoped>
.bu-back {
  margin-bottom: 14px;
}

.bu-card,
.bu-head {
  padding: 22px 24px;
}

.bu-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  flex-wrap: wrap;
}

.bu-head__id {
  display: flex;
  align-items: center;
  gap: 16px;
  min-width: 0;
}

.bu-head__ico {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  width: 52px;
  height: 52px;
  border-radius: 14px;
  background: var(--es-navy-50);
  color: var(--es-navy);
}

.bu-head__ico svg {
  width: 28px;
  height: 28px;
}

.bu-head__nom {
  margin: 2px 0 6px;
}

.bu-head__meta {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px 12px;
  margin: 0;
  font-size: 13px;
  color: var(--es-muted);
}

.bu-imprimer svg {
  width: 18px;
  height: 18px;
}

.bu-vide {
  margin-top: 18px;
}

.bu-onglets {
  margin-top: 18px;
}

/* À l'écran, l'onglet nomme la matière ; le titre reste pour les lecteurs d'écran et l'impression */
.bu-matiere__titre {
  position: absolute;
  width: 1px;
  height: 1px;
  overflow: hidden;
  clip: rect(0 0 0 0);
  white-space: nowrap;
}

.bu-kpis {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 14px;
  margin-top: 16px;
}

.bu-kpi {
  display: flex;
  flex-direction: column;
  gap: 4px;
  padding: 16px 18px;
}

.bu-kpi__label {
  font-size: 13px;
  font-weight: 600;
  color: var(--es-muted);
}

.bu-kpi__valeur {
  font-size: 30px;
  font-weight: 700;
  line-height: 1.1;
  color: var(--es-ink);
}

.bu-kpi__valeur small {
  margin-left: 2px;
  font-size: 15px;
  font-weight: 600;
  color: var(--es-muted);
}

.bu-kpi__valeur--vide {
  color: var(--es-muted);
}

.bu-kpi__aide {
  font-size: 12px;
  color: var(--es-muted);
}

.bu-kpi__barre {
  height: 8px;
  margin-top: 6px;
  overflow: hidden;
  border-radius: 999px;
  background: var(--es-navy-50);
}

.bu-kpi__barre span {
  display: block;
  height: 100%;
  border-radius: inherit;
  background: var(--es-green);
}

.bu-ton--ok {
  color: var(--es-green-700);
}

.bu-ton--moyen {
  color: var(--es-navy);
}

.bu-ton--faible {
  color: var(--es-orange-700);
}

.bu-appreciation {
  margin: 14px 0 22px;
  padding: 16px 20px;
}

.bu-appreciation__titre {
  display: flex;
  align-items: center;
  gap: 8px;
  margin: 0 0 6px;
  font-size: 15px;
  font-weight: 700;
}

.bu-appreciation__titre svg {
  width: 20px;
  height: 20px;
  color: var(--es-navy);
}

.bu-appreciation p {
  margin: 0;
  font-size: 14px;
  line-height: 1.55;
  color: var(--es-ink-soft);
}

.bu-moy {
  font-size: 14px;
  font-weight: 700;
  white-space: nowrap;
}

.bu-moy--vide {
  font-weight: 600;
  color: var(--es-muted);
}

.bu-theme {
  margin-bottom: 14px;
  padding: 0;
  overflow: hidden;
}

.bu-theme__head {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 14px 18px;
  border-bottom: 1px solid var(--es-line);
  background: var(--t-bg, var(--es-navy-50));
}

.bu-theme__ico {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  width: 34px;
  height: 34px;
  border-radius: 10px;
  background: #fff;
  color: var(--t, var(--es-navy));
}

.bu-theme__ico svg {
  width: 20px;
  height: 20px;
}

.bu-theme__titre {
  flex: 1;
  min-width: 0;
  margin: 0;
  font-size: 15px;
  font-weight: 700;
}

.bu-ligne {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 86px 230px 128px;
  align-items: center;
  gap: 12px;
  padding: 12px 18px;
  border-top: 1px solid var(--es-line);
  font-size: 14px;
}

.bu-ligne:first-child {
  border-top: none;
}

.bu-ligne--tete {
  padding-top: 10px;
  padding-bottom: 10px;
  font-size: 12px;
  font-weight: 600;
  color: var(--es-muted);
  text-transform: uppercase;
  letter-spacing: 0.03em;
}

.bu-ligne__chap {
  display: flex;
  flex-direction: column;
  gap: 2px;
  min-width: 0;
}

.bu-ligne__chap strong,
.bu-lien {
  font-weight: 600;
  color: var(--es-ink);
}

.bu-lien {
  text-decoration: none;
}

.bu-lien:hover {
  color: var(--es-navy);
  text-decoration: underline;
}

.bu-ligne__quand {
  font-size: 12px;
  color: var(--es-muted);
}

.bu-ligne__revoir {
  font-size: 12px;
  color: var(--es-orange-700);
}

.bu-note {
  display: inline-flex;
  align-items: baseline;
  font-weight: 700;
}

.bu-note strong {
  font-size: 18px;
}

.bu-note small {
  font-size: 12px;
  opacity: 0.8;
}

.bu-note--vide,
.bu-cell--masque {
  color: var(--es-muted);
}

.bu-cell {
  color: var(--es-ink-soft);
}

.bu-faire {
  white-space: nowrap;
}

.bu-quizs {
  display: flex;
  gap: 6px;
}

.bu-quizs--vide {
  font-size: 13px;
  color: var(--es-muted);
}

.bu-q {
  display: inline-flex;
  flex-direction: column;
  align-items: center;
  min-width: 48px;
  padding: 3px 6px;
  border-radius: 8px;
  background: var(--es-bg);
  font-size: 14px;
  font-weight: 700;
  line-height: 1.15;
}

.bu-q small {
  font-size: 10px;
  font-weight: 600;
  color: var(--es-muted);
}

.bu-q--ok {
  background: var(--es-green-50);
  color: var(--es-green-700);
}

.bu-q--moyen {
  background: var(--es-navy-50);
  color: var(--es-navy);
}

.bu-q--faible {
  background: var(--es-orange-50);
  color: var(--es-orange-700);
}

.bu-q--vide {
  color: var(--es-muted);
}

.bu-pill--attente {
  background: var(--es-bg);
  color: var(--es-muted);
}

.bu-note-bas {
  margin: 8px 2px 0;
  font-size: 13px;
  line-height: 1.5;
  color: var(--es-muted);
}

/* Téléphone : chaque chapitre devient une petite carte */
@media (max-width: 720px) {
  .bu-kpis {
    grid-template-columns: 1fr 1fr;
  }

  .bu-kpis .bu-kpi:first-child {
    grid-column: 1 / -1;
  }

  .bu-ligne--tete {
    display: none;
  }

  .bu-ligne {
    grid-template-columns: minmax(0, 1fr) auto;
    grid-template-areas:
      'chap note'
      'quizs quizs'
      'bilan bilan';
    gap: 8px 12px;
  }

  .bu-ligne__chap {
    grid-area: chap;
  }

  .bu-note {
    grid-area: note;
    justify-self: end;
  }

  .bu-cell {
    display: none;
  }

  .bu-cell--bilan {
    display: block;
    grid-area: bilan;
  }

  .bu-quizs {
    grid-area: quizs;
  }
}

/* Impression : seulement le bulletin, toutes les matières (une par page) */
@media print {
  :global(.es-side),
  :global(.es-top),
  :global(.es-tabbar),
  :global(.cookie-consent-root),
  .bu-back,
  .bu-imprimer,
  .bu-faire {
    display: none !important;
  }

  :global(.es-main) {
    margin: 0 !important;
    padding: 0 !important;
  }

  .bu-matiere {
    display: block !important;
  }

  .bu-matiere--vide {
    display: none !important;
  }

  /* Nouvelle page pour chaque matière imprimée, sauf la première */
  .bu-matiere:not(.bu-matiere--vide) ~ .bu-matiere:not(.bu-matiere--vide) {
    break-before: page;
  }

  .bu-matiere__titre {
    position: static;
    width: auto;
    height: auto;
    overflow: visible;
    clip: auto;
    margin: 22px 0 0;
    font-size: 20px;
    font-weight: 700;
  }

  .bu-theme,
  .bu-kpi,
  .bu-head,
  .bu-appreciation {
    box-shadow: none;
    break-inside: avoid;
  }
}
</style>
