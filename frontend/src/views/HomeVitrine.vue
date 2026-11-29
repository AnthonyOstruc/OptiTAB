<script setup>
import { onMounted, onBeforeUnmount } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import {
  ArrowRightIcon,
  CheckIcon,
  BookOpenIcon,
  DocumentTextIcon,
  PencilSquareIcon,
  ChartBarIcon,
  ChevronDownIcon,
  EnvelopeIcon,
  VariableIcon,
  BeakerIcon,
  CommandLineIcon
} from '@heroicons/vue/24/outline'
import VitrineLayout from '@/components/vitrine/VitrineLayout.vue'
import HeroMockup from '@/components/vitrine/HeroMockup.vue'
import DemoDevices from '@/components/vitrine/DemoDevices.vue'
import VitrinePricing from '@/components/vitrine/VitrinePricing.vue'
import { useModalManager, MODAL_IDS } from '@/composables/useModalManager'
import {
  vitrineHero,
  vitrineStats,
  vitrineMatieres,
  vitrineSectionMatieres,
  chiffresMatiere,
  vitrineMethode,
  vitrineFaq,
  vitrineContact,
  GOOGLE_REVIEWS_URL
} from '@/config/vitrineContent'

const { openModal } = useModalManager()

const methodeIcons = { cours: BookOpenIcon, fiche: DocumentTextIcon, exercices: PencilSquareIcon, progression: ChartBarIcon }
// Icône de chaque matière (champ `icone` de vitrineMatieres) ; « info » est prête pour l'informatique.
const matiereIcons = { maths: VariableIcon, physique: BeakerIcon, info: CommandLineIcon }

// Les matières viennent de config/vitrineContent.js : une entrée de plus = une carte de plus.
const matieres = vitrineMatieres.map((matiere) => ({
  ...matiere,
  chiffres: chiffresMatiere(matiere),
  icon: matiereIcons[matiere.icone] || BookOpenIcon
}))

const whatsappUrl = `https://wa.me/${vitrineContact.whatsapp}?text=${encodeURIComponent(vitrineContact.messageWhatsapp)}`

const openRegister = () => openModal(MODAL_IDS.REGISTER)
const openLogin = () => openModal(MODAL_IDS.LOGIN)

const scrollToId = (id) => {
  document.getElementById(id)?.scrollIntoView({ behavior: 'smooth', block: 'start' })
}

// Apparition douce des blocs au défilement. La classe n'est posée qu'une fois
// le JavaScript chargé : sans lui, tout reste visible.
let revealObserver = null
const vReveal = {
  mounted(el, binding) {
    if (typeof window === 'undefined' || !('IntersectionObserver' in window)) return
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return
    if (!revealObserver) {
      revealObserver = new IntersectionObserver(
        (entries) => {
          entries.forEach((entry) => {
            if (entry.isIntersecting) {
              entry.target.classList.add('is-visible')
              revealObserver.unobserve(entry.target)
            }
          })
        },
        { rootMargin: '0px 0px -8% 0px', threshold: 0.08 }
      )
    }
    el.classList.add('vt-reveal')
    if (binding.value) el.style.transitionDelay = `${binding.value}ms`
    revealObserver.observe(el)
  }
}

// Arrivée par un lien « /#tarifs » depuis une autre page : la page est chargée à la
// demande, donc on descend nous-mêmes à la section une fois l'affichage posé.
const route = useRoute()
const router = useRouter()
onMounted(() => {
  const id = route.hash ? route.hash.slice(1) : ''
  if (!id) return
  // Ancien lien « /#cours-particuliers » : la section est devenue une page à part.
  if (id === 'cours-particuliers') {
    router.replace('/cours-particuliers')
    return
  }
  setTimeout(() => scrollToId(id), 350)
})

onBeforeUnmount(() => {
  revealObserver?.disconnect()
  revealObserver = null
})
</script>

<template>
  <VitrineLayout>
    <!-- 1. Accroche -->
    <section class="hero">
      <div class="hero__grid-bg" aria-hidden="true"></div>
      <div class="vt-container hero__inner">
        <div class="hero__copy">
          <!-- Le H1 porte la recherche visée (« cours de maths en ligne ») puis l'accroche. -->
          <h1 class="hero__title">
            <span class="hero__eyebrow">
              <span class="hero__eyebrow-dot" aria-hidden="true"></span>
              {{ vitrineHero.eyebrow }}
            </span>
            <span class="vt-sr-only"> – </span>
            <span class="hero__headline">
              {{ vitrineHero.titre }}
              <span class="hero__accent">
                {{ vitrineHero.titreAccent }}
                <svg class="hero__swoosh" viewBox="0 0 220 18" preserveAspectRatio="none" aria-hidden="true">
                  <path d="M3 13 C 60 4, 150 2, 217 9" />
                </svg>
              </span>
            </span>
          </h1>
          <p class="hero__lead">{{ vitrineHero.sousTitre }}</p>

          <!-- Les matières en un coup d'œil ; chaque pastille descend à sa carte. -->
          <ul class="hero__subjects" aria-label="Matières proposées">
            <li v-for="matiere in matieres" :key="matiere.cle">
              <a
                :href="`#${matiere.cle}`"
                :class="['hero__subject', `hero__subject--${matiere.ton}`]"
                data-cta-name="subject"
                :data-cta-location="`hero_${matiere.cle}`"
                @click.prevent="scrollToId(matiere.cle)"
              >
                <span class="hero__subject-icon"><component :is="matiere.icon" aria-hidden="true" /></span>
                <span class="hero__subject-text">
                  <strong>{{ matiere.nom }}</strong>
                  <span>{{ matiere.etendue }}</span>
                </span>
              </a>
            </li>
          </ul>

          <div class="hero__ctas">
            <button
              type="button"
              class="vt-btn vt-btn--primary"
              data-cta-name="signup"
              data-cta-location="hero"
              @click="openRegister"
            >
              {{ vitrineHero.ctaPrincipal }}
              <ArrowRightIcon aria-hidden="true" />
            </button>
            <a
              href="#tarifs"
              class="vt-btn vt-btn--ghost"
              data-cta-name="pricing"
              data-cta-location="hero"
              @click.prevent="scrollToId('tarifs')"
            >
              {{ vitrineHero.ctaSecondaire }}
            </a>
          </div>

          <ul class="hero__reassure">
            <li v-for="item in vitrineHero.rassurance" :key="item">
              <CheckIcon class="hero__check" aria-hidden="true" />
              {{ item }}
            </li>
          </ul>

          <a :href="GOOGLE_REVIEWS_URL" target="_blank" rel="noopener noreferrer" class="hero__rating">
            <svg class="hero__google" viewBox="0 0 256 262" aria-hidden="true">
              <path fill="#4285F4" d="M255.9 133.5c0-10.7-.9-18.5-2.9-26.6H130.6v48.2h71.9c-1.5 12-9.8 30-28.2 42.1l-.3 2.2 41 31.7 2.8.3c25.9-23.9 38.1-59.1 38.1-97.9z" />
              <path fill="#34A853" d="M130.6 261.1c34.5 0 63.4-11.3 84.5-30.8l-40.2-31.1c-10.7 7.2-25.1 12.3-44.3 12.3-33.9 0-62.7-22.9-72.9-54.5l-2.1.2-41.7 32.2-.5 2c20.9 41.6 64 69.7 117.2 69.7z" />
              <path fill="#FBBC05" d="M57.7 156.9c-2.7-8.1-4.3-16.8-4.3-25.9s1.6-17.8 4.2-25.9l-.1-2.3L15.2 70.1l-1.4.7C5.1 88.1 0 108.1 0 130.9c0 22.8 5.1 42.8 13.8 60.2l43.9-34.2z" />
              <path fill="#EA4335" d="M130.6 50.4c24 0 40.1 10.4 49.3 19.2l36-35.1C193.8 12.6 165 0 130.6 0 77.4 0 34.3 28.1 13.4 69.7l43.9 34.2c10.3-31.6 39-53.5 73.3-53.5z" />
            </svg>
            <span class="hero__stars" aria-hidden="true">★★★★★</span>
            <span><strong>5/5</strong> sur Google</span>
          </a>
        </div>

        <div class="hero__visual">
          <HeroMockup />
        </div>
      </div>
    </section>

    <!-- 2. Chiffres clés -->
    <section class="stats" aria-label="OptiTAB en chiffres">
      <div class="vt-container">
        <ul class="stats__list">
          <li v-for="stat in vitrineStats" :key="stat.libelle" class="stats__item">
            <span class="stats__value">{{ stat.valeur }}</span>
            <span class="stats__label">{{ stat.libelle }}</span>
            <span class="stats__detail">{{ stat.detail }}</span>
          </li>
        </ul>
      </div>
    </section>

    <!-- 3. Les matières : un seul abonnement pour toutes, un seul appel à créer son compte -->
    <section class="vt-section vt-section--soft" id="matieres">
      <div class="vt-container">
        <header v-reveal class="vt-heading">
          <p class="vt-kicker">{{ vitrineSectionMatieres.kicker }}</p>
          <h2 class="vt-title">{{ vitrineSectionMatieres.titre }}</h2>
          <p class="vt-lead">{{ vitrineSectionMatieres.texte }}</p>
        </header>

        <div class="subjects">
          <article
            v-for="(matiere, index) in matieres"
            :id="matiere.cle"
            :key="matiere.cle"
            v-reveal="index * 90"
            :class="['subject', `subject--${matiere.ton}`]"
          >
            <div class="subject__head">
              <span class="subject__icon"><component :is="matiere.icon" aria-hidden="true" /></span>
              <div>
                <h3 class="subject__title">{{ matiere.nom }}</h3>
                <p class="subject__range">{{ matiere.chiffres.niveaux }}</p>
              </div>
            </div>

            <p class="subject__figures">
              <span><strong>{{ matiere.chiffres.chapitres }}</strong> chapitres</span>
              <span><strong>{{ matiere.chiffres.exercices }}</strong> exercices corrigés</span>
            </p>

            <p class="subject__program"><strong>Au programme&nbsp;:</strong> {{ matiere.programme }}</p>

            <dl class="subject__cycles">
              <div v-for="cycle in matiere.cycles" :key="cycle.cycle" class="subject__cycle">
                <dt>{{ cycle.cycle }}</dt>
                <dd>
                  <ul class="subject__classes">
                    <li v-for="classe in cycle.classes" :key="classe.libelle" class="subject__class">
                      {{ classe.libelle }}
                      <small v-if="classe.note">{{ classe.note }}</small>
                    </li>
                  </ul>
                </dd>
              </div>
            </dl>
          </article>
        </div>

        <div v-reveal class="subjects__cta">
          <div class="subjects__buttons">
            <button
              type="button"
              class="vt-btn vt-btn--primary"
              data-cta-name="signup"
              data-cta-location="subjects"
              @click="openRegister"
            >
              {{ vitrineSectionMatieres.cta }}
              <ArrowRightIcon aria-hidden="true" />
            </button>
            <a
              href="#tarifs"
              class="vt-btn vt-btn--ghost"
              data-cta-name="pricing"
              data-cta-location="subjects"
              @click.prevent="scrollToId('tarifs')"
            >
              {{ vitrineSectionMatieres.ctaSecondaire }}
            </a>
          </div>
          <p class="subjects__reassure">
            <CheckIcon aria-hidden="true" />
            {{ vitrineSectionMatieres.rassurance }}
          </p>
        </div>
      </div>
    </section>

    <!-- 4. La méthode -->
    <section class="vt-section" id="methode">
      <div class="vt-container">
        <header v-reveal class="vt-heading">
          <p class="vt-kicker">La méthode <span class="marque">OptiTAB</span></p>
          <h2 class="vt-title">Chaque chapitre suit le même chemin</h2>
          <p class="vt-lead">Plus besoin de te demander quoi réviser&nbsp;: on te guide du cours jusqu’aux exercices type contrôle.</p>
        </header>

        <ol class="steps">
          <li v-for="(etape, index) in vitrineMethode" :key="etape.numero" v-reveal="index * 90" class="step">
            <span class="step__icon"><component :is="methodeIcons[etape.icone]" aria-hidden="true" /></span>
            <div class="step__body">
              <span class="step__num">Étape {{ etape.numero }}</span>
              <h3 class="step__title">{{ etape.titre }}</h3>
              <p class="step__text">{{ etape.texte }}</p>
            </div>
          </li>
        </ol>

        <div class="devices">
          <div v-reveal class="devices__copy">
            <div>
              <h3 class="devices__title">Sur ordinateur comme sur téléphone</h3>
              <p class="devices__text">
                OptiTAB s’ouvre directement dans le navigateur, sans application à installer. Tu retrouves ta progression partout, à la maison comme dans le bus.
              </p>
            </div>
            <div>
              <ul class="devices__list">
                <li><CheckIcon aria-hidden="true" />Formules, figures et schémas nets, même sur petit écran</li>
                <li><CheckIcon aria-hidden="true" />Tableau de bord, XP et classement pour rester motivé</li>
                <li><CheckIcon aria-hidden="true" />Outils de calcul et grapheur intégrés</li>
              </ul>
              <button
                type="button"
                class="vt-btn vt-btn--primary"
                data-cta-name="signup"
                data-cta-location="devices"
                @click="openRegister"
              >
                Essayer gratuitement
                <ArrowRightIcon aria-hidden="true" />
              </button>
            </div>
          </div>
          <div v-reveal="120" class="devices__visual">
            <DemoDevices />
            <p class="devices__caption">Images réelles de la plateforme, filmées sur des chapitres de Terminale</p>
          </div>
        </div>
      </div>
    </section>

    <!-- 5. Formules -->
    <section class="vt-section vt-section--soft" id="tarifs">
      <div class="vt-container">
        <header v-reveal class="vt-heading">
          <p class="vt-kicker">Formules</p>
          <h2 class="vt-title">Commence gratuitement, <span class="vt-nowrap">abonne-toi</span> quand tu es prêt</h2>
          <p class="vt-lead">Un abonnement ouvre toute ta classe, dans toutes les matières. Aucun engagement&nbsp;: tu choisis la durée et tu arrêtes quand tu veux.</p>
        </header>

        <VitrinePricing v-reveal />

        <!-- Les cours particuliers ont leur propre page : un simple lien, sans concurrencer l'inscription. -->
        <p class="tutoring-hint">
          Besoin d’un prof en direct&nbsp;?
          <router-link to="/cours-particuliers" data-cta-name="tutoring" data-cta-location="pricing_hint">
            Découvre nos cours particuliers
            <ArrowRightIcon aria-hidden="true" />
          </router-link>
        </p>
      </div>
    </section>

    <!-- 6. Questions fréquentes -->
    <section class="vt-section" id="faq">
      <div class="vt-container faq">
        <header v-reveal class="faq__intro">
          <p class="vt-kicker">Questions fréquentes</p>
          <h2 class="vt-title">Tout ce qu’il faut savoir avant de commencer</h2>
          <div class="faq__contact">
            <p class="faq__contact-title">Une autre question&nbsp;?</p>
            <p class="faq__contact-text">On répond sous 24&nbsp;h, 7&nbsp;jours sur&nbsp;7.</p>
            <a :href="whatsappUrl" target="_blank" rel="noopener noreferrer" class="faq__contact-link" data-cta-name="whatsapp" data-cta-location="faq">
              <img src="/icons/whatsapp.svg" alt="" width="18" height="18" />
              WhatsApp · {{ vitrineContact.whatsappAffiche }}
            </a>
            <a :href="`mailto:${vitrineContact.email}`" class="faq__contact-link">
              <EnvelopeIcon aria-hidden="true" />
              {{ vitrineContact.email }}
            </a>
          </div>
        </header>

        <div class="faq__list">
          <details v-for="(item, index) in vitrineFaq" :key="item.question" class="faq__item" :open="index === 0">
            <summary class="faq__question">
              {{ item.question }}
              <ChevronDownIcon class="faq__chevron" aria-hidden="true" />
            </summary>
            <p class="faq__answer">
              {{ item.answer }}
              <router-link
                v-if="item.lien"
                :to="item.lien.href"
                class="faq__link"
                data-cta-name="tutoring"
                data-cta-location="faq"
              >
                {{ item.lien.texte }}
              </router-link>
            </p>
          </details>
        </div>
      </div>
    </section>

    <!-- 7. Dernier appel -->
    <section class="final">
      <div class="vt-container">
        <div v-reveal class="final__card">
          <div class="final__grid-bg" aria-hidden="true"></div>
          <h2 class="final__title">Prêt à t’y mettre&nbsp;?</h2>
          <p class="final__text">Crée ton compte gratuit et ouvre un aperçu de chaque chapitre, dans toutes les matières. Sans carte bancaire.</p>
          <div class="final__ctas">
            <button
              type="button"
              class="vt-btn vt-btn--green"
              data-cta-name="signup"
              data-cta-location="final"
              @click="openRegister"
            >
              Créer mon compte gratuit
              <ArrowRightIcon aria-hidden="true" />
            </button>
          </div>
          <!-- Fin de page : pas de retour en arrière. Un seul choix, et la connexion
               pour ceux qui ont déjà un compte (fenêtre ouverte sur place). -->
          <p class="final__login">
            Déjà un compte&nbsp;?
            <button type="button" data-cta-name="login" data-cta-location="final" @click="openLogin">Se connecter</button>
          </p>
        </div>
      </div>
    </section>
  </VitrineLayout>
</template>

<style scoped>
/* ---------- 1. Accroche ---------- */

.hero {
  position: relative;
  overflow: hidden;
  padding: 40px 0 80px;
  background:
    radial-gradient(900px 480px at 85% 10%, rgba(95, 172, 96, 0.1), transparent 60%),
    radial-gradient(800px 520px at 0% 100%, rgba(27, 60, 142, 0.08), transparent 60%),
    linear-gradient(180deg, #fbfcfe 0%, #f3f6fc 100%);
}

/* Petits carreaux, comme sur un cahier de maths. */
.hero__grid-bg {
  position: absolute;
  inset: 0;
  background-image:
    linear-gradient(rgba(27, 60, 142, 0.06) 1px, transparent 1px),
    linear-gradient(90deg, rgba(27, 60, 142, 0.06) 1px, transparent 1px);
  background-size: 28px 28px;
  -webkit-mask-image: radial-gradient(ellipse 70% 80% at 70% 40%, #000 20%, transparent 75%);
  mask-image: radial-gradient(ellipse 70% 80% at 70% 40%, #000 20%, transparent 75%);
  pointer-events: none;
}

.hero__inner {
  position: relative;
  display: grid;
  grid-template-columns: minmax(0, 1.12fr) minmax(0, 1fr);
  align-items: center;
  gap: 48px;
}

/* Première ligne du H1, présentée en étiquette. */
.hero__eyebrow {
  display: flex;
  align-items: center;
  gap: 10px;
  width: fit-content;
  max-width: 100%;
  margin: 0 0 22px;
  padding: 7px 14px;
  border: 1px solid var(--vt-navy-100);
  border-radius: 999px;
  background: #fff;
  font-size: 13px;
  font-weight: 700;
  line-height: 1.4;
  letter-spacing: 0;
  color: var(--vt-navy);
}

.hero__headline {
  display: block;
}

.hero__eyebrow-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--vt-green);
  box-shadow: 0 0 0 4px rgba(95, 172, 96, 0.18);
}

.hero__title {
  font-size: clamp(42px, 5.6vw, 68px);
  line-height: 1.04;
  letter-spacing: -0.035em;
}

.hero__accent {
  position: relative;
  display: inline-block;
  color: var(--vt-navy);
  white-space: nowrap;
}

.hero__swoosh {
  position: absolute;
  left: 0;
  right: 0;
  bottom: -0.12em;
  width: 100%;
  height: 0.28em;
  overflow: visible;
}

.hero__swoosh path {
  fill: none;
  stroke: var(--vt-green);
  stroke-width: 6;
  stroke-linecap: round;
}

.hero__lead {
  max-width: 540px;
  margin: 28px 0 0;
  font-size: 19px;
  line-height: 1.65;
  color: var(--vt-muted);
}

/* Pastilles des matières sous l'accroche. */
.hero__subjects {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin: 26px 0 0;
  padding: 0;
  list-style: none;
}

.hero__subject {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  padding: 8px 16px 8px 8px;
  border: 1px solid var(--vt-line);
  border-radius: 14px;
  background: #fff;
  color: var(--vt-ink);
  text-decoration: none;
  box-shadow: 0 1px 2px rgba(16, 32, 79, 0.04);
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

.hero__subject:hover {
  border-color: var(--vt-line-strong);
  box-shadow: var(--vt-shadow);
}

.hero__subject-icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 36px;
  height: 36px;
  flex-shrink: 0;
  border-radius: 10px;
}

.hero__subject-icon svg {
  width: 20px;
  height: 20px;
}

.hero__subject--navy .hero__subject-icon {
  background: var(--vt-navy-50);
  color: var(--vt-navy);
}

.hero__subject--green .hero__subject-icon {
  background: var(--vt-green-50);
  color: var(--vt-green-700);
}

.hero__subject--orange .hero__subject-icon {
  background: var(--vt-orange-50);
  color: var(--vt-orange-700);
}

.hero__subject-text {
  display: flex;
  flex-direction: column;
  line-height: 1.3;
}

.hero__subject-text strong {
  font-size: 15px;
  font-weight: 700;
}

.hero__subject-text span {
  font-size: 13px;
  font-weight: 500;
  color: var(--vt-muted);
}

.hero__ctas {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-top: 36px;
}

.hero__ctas .vt-btn {
  padding: 0 22px;
}

.hero__reassure {
  display: flex;
  flex-wrap: wrap;
  gap: 8px 20px;
  margin: 24px 0 0;
  padding: 0;
  list-style: none;
  font-size: 14px;
  font-weight: 600;
  color: var(--vt-ink-soft);
}

.hero__reassure li {
  display: inline-flex;
  align-items: center;
  gap: 6px;
}

.hero__check {
  width: 16px;
  height: 16px;
  stroke-width: 3;
  color: var(--vt-green-700);
}

.hero__rating {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  margin-top: 28px;
  padding-top: 24px;
  border-top: 1px solid var(--vt-line);
  font-size: 14px;
  color: var(--vt-ink-soft);
  text-decoration: none;
}

.hero__rating:hover strong {
  text-decoration: underline;
}

.hero__google {
  width: 18px;
  height: 18px;
}

.hero__stars {
  color: #f5b400;
  letter-spacing: 1px;
}

/* ---------- 2. Chiffres ---------- */

.stats {
  border-bottom: 1px solid var(--vt-line);
  background: #fff;
}

.stats__list {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  margin: 0;
  padding: 0;
  list-style: none;
}

.stats__item {
  display: flex;
  flex-direction: column;
  gap: 2px;
  padding: 36px 28px;
}

.stats__item + .stats__item {
  border-left: 1px solid var(--vt-line);
}

.stats__value {
  font-size: 36px;
  font-weight: 700;
  line-height: 1.1;
  letter-spacing: -0.02em;
  color: var(--vt-navy);
}

.stats__label {
  margin-top: 6px;
  font-size: 15px;
  font-weight: 700;
  color: var(--vt-ink);
}

.stats__detail {
  font-size: 14px;
  color: var(--vt-muted);
}

/* ---------- 3. Matières ---------- */

/* Une carte par matière : 2 côte à côte aujourd'hui, 3 par ligne si une matière s'ajoute. */
.subjects {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 340px), 1fr));
  gap: 24px;
  align-items: stretch;
}

.subject {
  position: relative;
  display: flex;
  flex-direction: column;
  padding: 30px 28px 28px;
  border: 1px solid var(--vt-line);
  border-top: 4px solid var(--subject-accent);
  border-radius: var(--vt-radius);
  background: #fff;
  box-shadow: var(--vt-shadow);
  scroll-margin-top: 96px;
}

.subject--navy {
  --subject-accent: var(--vt-navy);
  --subject-soft: var(--vt-navy-50);
  --subject-ink: var(--vt-navy);
}

.subject--green {
  --subject-accent: var(--vt-green);
  --subject-soft: var(--vt-green-50);
  --subject-ink: var(--vt-green-700);
}

.subject--orange {
  --subject-accent: var(--vt-orange);
  --subject-soft: var(--vt-orange-50);
  --subject-ink: var(--vt-orange-700);
}

.subject__head {
  display: flex;
  align-items: center;
  gap: 16px;
}

.subject__icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 52px;
  height: 52px;
  flex-shrink: 0;
  border-radius: 14px;
  background: var(--subject-soft);
  color: var(--subject-ink);
}

.subject__icon svg {
  width: 26px;
  height: 26px;
}

.subject__title {
  font-size: 25px;
}

.subject__range {
  margin: 4px 0 0;
  font-size: 15px;
  font-weight: 600;
  color: var(--vt-muted);
}

.subject__figures {
  display: flex;
  flex-wrap: wrap;
  gap: 6px 22px;
  margin: 20px 0 0;
  padding: 14px 0;
  border-top: 1px solid var(--vt-line);
  border-bottom: 1px solid var(--vt-line);
  font-size: 15px;
  color: var(--vt-muted);
}

.subject__figures strong {
  font-size: 19px;
  font-weight: 700;
  color: var(--subject-ink);
}

.subject__program {
  margin: 16px 0 0;
  font-size: 15px;
  line-height: 1.6;
  color: var(--vt-muted);
}

.subject__program strong {
  color: var(--vt-ink-soft);
}

.subject__cycles {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin: 20px 0 0;
}

.subject__cycle {
  display: grid;
  grid-template-columns: 76px minmax(0, 1fr);
  align-items: start;
  gap: 12px;
}

.subject__cycle dt {
  padding-top: 7px;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--vt-muted);
}

.subject__cycle dd {
  margin: 0;
}

.subject__classes {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin: 0;
  padding: 0;
  list-style: none;
}

/* Classes : simples étiquettes aux couleurs de la matière (rien à cliquer). */
.subject__class {
  display: inline-flex;
  align-items: baseline;
  gap: 6px;
  padding: 5px 11px;
  border-radius: 8px;
  background: var(--subject-soft);
  font-size: 15px;
  font-weight: 700;
  line-height: 1.4;
  color: var(--subject-ink);
}

.subject__class small {
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  opacity: 0.75;
}

/* Un seul appel sous les cartes : créer son compte. */
.subjects__cta {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 16px;
  margin-top: 48px;
  text-align: center;
}

.subjects__buttons {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 12px;
}

.subjects__buttons .vt-btn {
  padding: 0 26px;
}

.subjects__reassure {
  display: inline-flex;
  align-items: flex-start;
  gap: 8px;
  margin: 0;
  font-size: 15px;
  font-weight: 600;
  color: var(--vt-ink-soft);
}

.subjects__reassure svg {
  width: 18px;
  height: 18px;
  margin-top: 2px;
  flex-shrink: 0;
  stroke-width: 2.6;
  color: var(--vt-green-700);
}

/* ---------- 4. Méthode ---------- */

.steps {
  position: relative;
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 20px;
  margin: 0;
  padding: 0;
  list-style: none;
}

.step {
  display: flex;
  flex-direction: column;
  gap: 18px;
  padding: 26px 24px;
  border: 1px solid var(--vt-line);
  border-radius: var(--vt-radius);
  background: #fff;
}

.step__icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 48px;
  height: 48px;
  flex-shrink: 0;
  border-radius: 14px;
  background: var(--vt-navy);
  color: #fff;
}

.step__icon svg {
  width: 24px;
  height: 24px;
}

.step__num {
  display: block;
  margin-bottom: 6px;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--vt-green-700);
}

.step__title {
  font-size: 19px;
}

.step__text {
  margin: 10px 0 0;
  font-size: 15px;
  color: var(--vt-muted);
}

/* Texte au-dessus, appareils sur toute la largeur : les vidéos restent lisibles. */
.devices {
  margin-top: 96px;
}

.devices__copy {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);
  align-items: end;
  gap: 24px 64px;
}

.devices__visual {
  max-width: 1080px;
  margin: 56px auto 0;
}

.devices__title {
  font-size: clamp(26px, 2.6vw, 34px);
}

.devices__text {
  margin: 16px 0 0;
  font-size: 17px;
  color: var(--vt-muted);
}

.devices__list {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin: 0 0 28px;
  padding: 0;
  list-style: none;
  font-size: 15px;
  font-weight: 600;
  color: var(--vt-ink-soft);
}

.devices__list li {
  display: flex;
  align-items: flex-start;
  gap: 10px;
}

.devices__list svg {
  width: 18px;
  height: 18px;
  margin-top: 3px;
  flex-shrink: 0;
  stroke-width: 2.6;
  color: var(--vt-green-700);
}

.devices__caption {
  margin: 22px 0 0;
  text-align: center;
  font-size: 13px;
  font-weight: 500;
  color: var(--vt-muted);
}

/* Lien discret vers les cours particuliers, sous les formules. */
.tutoring-hint {
  margin: 40px 0 0;
  text-align: center;
  font-size: 16px;
  color: var(--vt-muted);
}

.tutoring-hint a {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  margin-left: 4px;
  font-weight: 700;
  color: var(--vt-navy);
  text-decoration: underline;
  text-underline-offset: 3px;
}

.tutoring-hint a:hover {
  text-decoration-thickness: 2px;
}

.tutoring-hint svg {
  width: 16px;
  height: 16px;
}

/* ---------- 6. FAQ ---------- */

.faq {
  display: grid;
  grid-template-columns: minmax(0, 0.8fr) minmax(0, 1.2fr);
  gap: 64px;
  align-items: start;
}

.faq__contact {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-top: 32px;
  padding: 22px;
  border: 1px solid var(--vt-line);
  border-radius: var(--vt-radius);
  background: var(--vt-bg-soft);
}

.faq__contact-title {
  margin: 0;
  font-size: 17px;
  font-weight: 700;
  color: var(--vt-ink);
}

.faq__contact-text {
  margin: 0 0 6px;
  font-size: 15px;
  color: var(--vt-muted);
}

.faq__contact-link {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  width: fit-content;
  font-size: 15px;
  font-weight: 700;
  color: var(--vt-navy);
  text-decoration: none;
}

.faq__contact-link:hover {
  text-decoration: underline;
}

.faq__contact-link svg {
  width: 18px;
  height: 18px;
}

.faq__list {
  border-top: 1px solid var(--vt-line);
}

.faq__item {
  border-bottom: 1px solid var(--vt-line);
}

.faq__question {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
  padding: 22px 4px;
  font-size: 17px;
  font-weight: 700;
  color: var(--vt-ink);
  cursor: pointer;
  list-style: none;
}

.faq__question::-webkit-details-marker {
  display: none;
}

.faq__question:hover {
  color: var(--vt-navy);
}

.faq__chevron {
  width: 20px;
  height: 20px;
  flex-shrink: 0;
  color: var(--vt-muted);
  transition: transform 0.2s ease;
}

.faq__item[open] .faq__chevron {
  transform: rotate(180deg);
  color: var(--vt-navy);
}

.faq__link {
  font-weight: 700;
  color: var(--vt-navy);
  text-decoration: underline;
  text-underline-offset: 3px;
}

.faq__answer {
  margin: -6px 0 0;
  padding: 0 40px 24px 4px;
  font-size: 16px;
  line-height: 1.7;
  color: var(--vt-muted);
}

/* ---------- 7. Dernier appel ---------- */

.final {
  padding: 0 0 104px;
}

.final__card {
  position: relative;
  overflow: hidden;
  padding: 72px 40px;
  border-radius: 28px;
  background:
    radial-gradient(600px 300px at 15% 0%, rgba(95, 172, 96, 0.25), transparent 60%),
    linear-gradient(135deg, var(--vt-navy) 0%, var(--vt-navy-900) 100%);
  text-align: center;
}

.final__grid-bg {
  position: absolute;
  inset: 0;
  background-image:
    linear-gradient(rgba(255, 255, 255, 0.06) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255, 255, 255, 0.06) 1px, transparent 1px);
  background-size: 28px 28px;
  -webkit-mask-image: radial-gradient(ellipse 60% 90% at 50% 50%, #000 10%, transparent 75%);
  mask-image: radial-gradient(ellipse 60% 90% at 50% 50%, #000 10%, transparent 75%);
  pointer-events: none;
}

.final .final__title {
  position: relative;
  max-width: 720px;
  margin: 0 auto;
  font-size: clamp(30px, 3.8vw, 46px);
  color: #fff;
}

.final__text {
  position: relative;
  max-width: 560px;
  margin: 18px auto 0;
  font-size: 18px;
  color: rgba(255, 255, 255, 0.8);
}

.final__login {
  position: relative;
  margin: 22px 0 0;
  font-size: 15px;
  color: rgba(255, 255, 255, 0.75);
}

.final__login button {
  margin-left: 4px;
  padding: 0;
  border: 0;
  background: none;
  font: inherit;
  font-weight: 700;
  color: #fff;
  text-decoration: underline;
  text-underline-offset: 3px;
  cursor: pointer;
}

.final__login button:hover {
  text-decoration-thickness: 2px;
}

.final__login button:focus-visible {
  outline: 2px solid #fff;
  outline-offset: 3px;
  border-radius: 2px;
}

.final__ctas {
  position: relative;
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 12px;
  margin-top: 36px;
}

/* ---------- Tablette ---------- */

@media (max-width: 1080px) {
  /* minmax(0, …) : la largeur des formules ne doit jamais élargir la colonne. */
  .hero__inner {
    grid-template-columns: minmax(0, 1fr);
    gap: 40px;
  }

  .hero__copy {
    max-width: 680px;
  }

  .hero__visual {
    max-width: 620px;
    width: 100%;
    margin: 0 auto;
  }

  .stats__list {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .stats__item:nth-child(3) {
    border-left: 0;
  }

  .stats__item:nth-child(n + 3) {
    border-top: 1px solid var(--vt-line);
  }

  .steps {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .devices {
    margin-top: 72px;
  }

  .devices__copy {
    grid-template-columns: 1fr;
    max-width: 640px;
  }

  .devices__list {
    margin-top: 4px;
  }

  .devices__visual {
    margin-top: 40px;
  }

  .faq {
    grid-template-columns: 1fr;
    gap: 36px;
  }
}

/* ---------- Mobile ---------- */

@media (max-width: 640px) {
  .hero__subjects {
    margin-top: 22px;
  }

  .hero__subjects li {
    flex: 1 1 100%;
  }

  .hero__subject {
    width: 100%;
  }

  .subject {
    padding: 24px 18px 20px;
  }

  .subject__title {
    font-size: 22px;
  }

  .subject__icon {
    width: 46px;
    height: 46px;
    border-radius: 12px;
  }

  .subject__cycle {
    grid-template-columns: minmax(0, 1fr);
    gap: 8px;
  }

  .subject__cycle dt {
    padding-top: 0;
  }

  .subjects__cta {
    margin-top: 36px;
  }

  .subjects__buttons {
    flex-direction: column;
    align-self: stretch;
  }

  .subjects__buttons .vt-btn {
    width: 100%;
  }

  .subjects__reassure {
    font-size: 14px;
    text-align: left;
  }

  .hero {
    padding: 36px 0 56px;
  }

  .hero__eyebrow {
    margin-bottom: 18px;
    padding: 6px 12px;
    font-size: 12px;
    line-height: 1.4;
  }

  .hero__title {
    font-size: clamp(38px, 11vw, 46px);
  }

  .hero__lead {
    margin-top: 20px;
    font-size: 17px;
  }

  .hero__ctas {
    flex-direction: column;
    margin-top: 28px;
  }

  .hero__ctas .vt-btn {
    width: 100%;
  }

  .hero__reassure {
    gap: 8px 16px;
    font-size: 13px;
  }

  .hero__rating {
    margin-top: 22px;
    padding-top: 18px;
  }

  .stats__item {
    padding: 22px 14px 22px 0;
  }

  .stats__item:nth-child(even) {
    padding-left: 16px;
  }

  .stats__value {
    font-size: 28px;
  }

  .stats__label {
    font-size: 14px;
  }

  .stats__detail {
    font-size: 13px;
  }

  .steps {
    grid-template-columns: 1fr;
    gap: 14px;
  }

  .step {
    flex-direction: row;
    align-items: flex-start;
    gap: 16px;
    padding: 20px 18px;
  }

  .step__icon {
    width: 44px;
    height: 44px;
    border-radius: 12px;
  }

  .step__num {
    margin-bottom: 2px;
  }

  .step__title {
    font-size: 18px;
  }

  .step__text {
    margin-top: 6px;
  }

  .devices__copy .vt-btn {
    width: 100%;
  }

  .devices__caption {
    margin-top: 16px;
    padding: 0 12px;
  }

  .faq__question {
    padding: 18px 2px;
    font-size: 16px;
  }

  .faq__answer {
    padding: 0 8px 20px 2px;
    font-size: 15px;
  }

  .final {
    padding-bottom: 72px;
  }

  .final__card {
    padding: 48px 20px;
    border-radius: 22px;
  }

  .final__text {
    font-size: 16px;
  }

  .final__ctas {
    flex-direction: column;
  }

  .final__ctas .vt-btn {
    width: 100%;
  }
}
</style>
