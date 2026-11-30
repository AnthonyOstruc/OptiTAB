<template>
  <!-- Visiteur : gabarit vitrine. Élève connecté : la page s'affiche dans son espace. -->
  <component :is="isAuthenticated ? DashboardLayout : VitrineLayout">
    <div class="vt-scope cp">
      <!-- 1. La promesse, le prix de départ et les deux façons de nous joindre -->
      <section class="vt-page-hero cp-hero">
        <div class="vt-container cp-hero__inner">
          <div class="cp-hero__copy">
            <h1 class="cp-hero__h1">
              <span class="vt-kicker cp-hero__kicker">Cours particuliers en ligne · {{ coursMatieresEnTexte }}</span>
              <span class="vt-sr-only"> – </span>
              <span class="vt-page-hero__title cp-hero__title">Un professeur qui explique, <em>jusqu’à ce que ce soit clair.</em></span>
            </h1>
            <p class="vt-page-hero__lead">
              Des cours en visio avec un professeur expérimenté, {{ coursPortee }}. Appelez-nous ou laissez votre
              numéro&nbsp;: nous vous rappelons sous 24&nbsp;h.
            </p>
            <div class="vt-page-hero__actions">
              <a href="#reserver" class="vt-btn vt-btn--primary" data-cta-name="tutoring_contact" data-cta-location="hero" @click.prevent="scrollTo('reserver')">
                Être rappelé gratuitement
                <ArrowRightIcon aria-hidden="true" />
              </a>
              <a :href="telUrl" class="vt-btn vt-btn--ghost" data-cta-name="tutoring_call" data-cta-location="hero">
                <PhoneIcon aria-hidden="true" />
                {{ vitrineContact.whatsappAffiche }}
              </a>
            </div>
            <ul class="vt-page-hero__reassure">
              <li>Premier échange gratuit</li>
              <li>Sans engagement</li>
              <li>Réponse sous 24&nbsp;h</li>
            </ul>
          </div>

          <aside class="vt-card cp-price" aria-label="Tarif">
            <p class="cp-price__label">Tarif</p>
            <p class="cp-price__amount">
              <span>à partir de</span>
              <strong>{{ coursPrixDepart }}&nbsp;€</strong>
              <span>de l’heure</span>
            </p>
            <p class="cp-price__text">Le tarif est fixé selon l’élève (classe, besoins, rythme)&nbsp;: il vous est donné lors du premier échange.</p>
            <ul class="vt-checks cp-price__list">
              <li>Packs d’heures plus avantageux</li>
              <li>Facture fournie, paiement sécurisé</li>
              <li>Remise pour les frères et sœurs</li>
            </ul>
            <a :href="GOOGLE_REVIEWS_URL" target="_blank" rel="noopener noreferrer" class="cp-price__rating">
              <span class="cp-stars" aria-hidden="true">★★★★★</span>
              <span><strong>5/5</strong> sur Google</span>
            </a>
          </aside>
        </div>
      </section>

      <!-- 2. Les matières : une carte par matière (config/vitrineCoursParticuliers.js) -->
      <section class="vt-section" aria-labelledby="cp-matieres-titre">
        <div class="vt-container">
          <header v-reveal class="vt-heading">
            <p class="vt-kicker">Les matières</p>
            <h2 id="cp-matieres-titre" class="vt-title">Un accompagnement sur mesure, {{ coursPortee }}</h2>
          </header>
          <!-- 4 matières : 2 × 2 plutôt que 3 + 1 ; 5 et plus : 3 par ligne. -->
          <div :class="['cp-subjects', `cp-subjects--${Math.min(coursMatieres.length, 5)}`]">
            <article
              v-for="(matiere, i) in coursMatieres"
              :key="matiere.cle"
              v-reveal="i * 80"
              :class="['vt-card', 'cp-subject', `cp-subject--${matiere.ton}`]"
            >
              <span class="cp-subject__icon"><component :is="ICONES_MATIERES[matiere.icone] || BookOpenIcon" aria-hidden="true" /></span>
              <h3 class="cp-subject__title">{{ matiere.titre }}</h3>
              <p class="cp-subject__text">{{ matiere.texte }}</p>
              <ul class="cp-subject__tags">
                <li v-for="exemple in matiere.exemples" :key="exemple">{{ exemple }}</li>
              </ul>
            </article>
          </div>
        </div>
      </section>

      <!-- 3. Comment ça se passe -->
      <section class="vt-section vt-section--soft" aria-labelledby="cp-etapes-titre">
        <div class="vt-container">
          <header v-reveal class="vt-heading">
            <p class="vt-kicker">Comment ça se passe</p>
            <h2 id="cp-etapes-titre" class="vt-title">Trois étapes, et l’élève progresse</h2>
          </header>
          <ol class="cp-steps">
            <li v-for="(etape, i) in coursEtapes" :key="etape.titre" v-reveal="i * 90" class="cp-step">
              <span class="cp-step__num" aria-hidden="true">{{ i + 1 }}</span>
              <h3 class="cp-step__title">{{ etape.titre }}</h3>
              <p class="cp-step__text">{{ etape.texte }}</p>
            </li>
          </ol>
        </div>
      </section>

      <!-- 4. Les professeurs : une carte par professeur -->
      <section id="professeurs" class="vt-section" aria-labelledby="cp-profs-titre">
        <div class="vt-container">
          <header v-reveal class="vt-heading">
            <p class="vt-kicker">{{ coursProfesseurs.length > 1 ? 'Nos professeurs' : 'Votre professeur' }}</p>
            <h2 id="cp-profs-titre" class="vt-title">
              {{ coursProfesseurs.length > 1 ? 'Des professeurs exigeants et bienveillants' : 'Un professeur exigeant et bienveillant' }}
            </h2>
          </header>
          <div :class="['cp-teachers', { 'cp-teachers--solo': coursProfesseurs.length === 1 }]">
            <article v-for="prof in coursProfesseurs" :key="prof.id" v-reveal class="vt-card cp-teacher">
              <div class="cp-teacher__photo">
                <img :src="prof.photo" :alt="`${prof.nom}, professeur chez OptiTAB`" width="479" height="521" loading="lazy" decoding="async" />
              </div>
              <div class="cp-teacher__body">
                <h3 class="cp-teacher__name">{{ prof.nom }}</h3>
                <p class="cp-teacher__role">{{ prof.role }}</p>
                <ul class="cp-teacher__tags">
                  <li v-for="m in prof.matieres" :key="m">{{ m }}</li>
                  <li class="cp-teacher__tag--level">{{ prof.niveaux }}</li>
                </ul>
                <p class="cp-teacher__bio">{{ prof.bio }}</p>
                <ul class="cp-teacher__proofs">
                  <li v-for="repere in prof.reperes" :key="repere"><CheckIcon aria-hidden="true" />{{ repere }}</li>
                </ul>
                <p v-if="prof.liens?.length" class="cp-teacher__links">
                  Vérifier son parcours&nbsp;:
                  <template v-for="(lien, i) in prof.liens" :key="lien.url">
                    <span v-if="i" aria-hidden="true">·</span>
                    <a :href="lien.url" target="_blank" rel="noopener noreferrer">{{ lien.texte }}</a>
                  </template>
                </p>
              </div>
            </article>
          </div>
        </div>
      </section>

      <!-- 5. Questions -->
      <section class="vt-section vt-section--soft">
        <div class="vt-container cp-faq">
          <header v-reveal class="cp-faq__intro">
            <p class="vt-kicker">Questions fréquentes</p>
            <h2 class="vt-title">Avant de commencer</h2>
          </header>
          <VitrineFaqList v-reveal="100" :items="coursFaq" />
        </div>
      </section>

      <!-- 6. Être rappelé -->
      <section id="reserver" class="vt-section cp-book">
        <div class="vt-container cp-book__inner">
          <div v-reveal class="cp-book__copy">
            <p class="vt-kicker cp-book__kicker">Premier échange gratuit</p>
            <h2 class="vt-title cp-book__title">Parlons de la situation de l’élève</h2>
            <p class="cp-book__text">Laissez vos coordonnées&nbsp;: nous vous rappelons sous 24&nbsp;h, sans engagement.</p>
            <div class="cp-book__alt">
              <p>Vous préférez nous joindre directement&nbsp;?</p>
              <a :href="telUrl" data-cta-name="tutoring_call" data-cta-location="tutoring_book">
                <PhoneIcon aria-hidden="true" />
                {{ vitrineContact.whatsappAffiche }}
              </a>
              <a :href="whatsappUrl" target="_blank" rel="noopener noreferrer" data-cta-name="whatsapp" data-cta-location="tutoring_book">
                <img src="/icons/whatsapp.svg" alt="" width="18" height="18" />
                WhatsApp
              </a>
              <a :href="`mailto:${vitrineContact.email}`">
                <EnvelopeIcon aria-hidden="true" />
                {{ vitrineContact.email }}
              </a>
            </div>
          </div>
          <div v-reveal="100" class="vt-card cp-book__form">
            <VitrineContactForm mode="cours" />
          </div>
        </div>
      </section>
    </div>
  </component>
</template>

<script setup>
import { computed } from 'vue'
import {
  ArrowRightIcon,
  BookOpenIcon,
  CheckIcon,
  CommandLineIcon,
  EnvelopeIcon,
  PhoneIcon,
  BeakerIcon,
  VariableIcon,
  WrenchScrewdriverIcon
} from '@heroicons/vue/24/outline'
import VitrineLayout from '@/components/vitrine/VitrineLayout.vue'
import DashboardLayout from '@/components/dashboard/DashboardLayout.vue'
import VitrineFaqList from '@/components/vitrine/VitrineFaqList.vue'
import VitrineContactForm from '@/components/vitrine/VitrineContactForm.vue'
import { vReveal } from '@/components/vitrine/reveal'
import { useUserStore } from '@/stores/user'
import { vitrineContact, GOOGLE_REVIEWS_URL } from '@/config/vitrineContent'
import {
  coursPrixDepart,
  coursMatieres,
  coursMatieresEnTexte,
  coursPortee,
  coursEtapes,
  coursProfesseurs,
  coursFaq
} from '@/config/vitrineCoursParticuliers'
import '@/styles/vitrine.css'

const userStore = useUserStore()
const isAuthenticated = computed(() => userStore.isAuthenticated)

const ICONES_MATIERES = { maths: VariableIcon, physique: BeakerIcon, info: CommandLineIcon, ingenierie: WrenchScrewdriverIcon }

const telUrl = `tel:+${vitrineContact.whatsapp}`
const whatsappUrl = `https://wa.me/${vitrineContact.whatsapp}?text=${encodeURIComponent('Bonjour, j’aimerais des informations sur les cours particuliers.')}`

const scrollTo = (id) => {
  document.getElementById(id)?.scrollIntoView({ behavior: 'smooth', block: 'start' })
}
</script>

<style scoped>
/* ---------- 1. Accroche ---------- */

.cp-hero__inner {
  display: grid;
  grid-template-columns: minmax(0, 1.25fr) minmax(0, 0.75fr);
  gap: 56px;
  align-items: center;
}

.cp-hero__h1 {
  margin: 0;
}

.cp-hero__kicker {
  display: block;
  margin-bottom: 14px;
}

.cp-hero .vt-page-hero__actions .vt-btn svg {
  width: 18px;
  height: 18px;
}

/* Carte du tarif : la première question des parents, sans avoir à chercher. */
.cp-price {
  padding: 30px 28px 26px;
  box-shadow: var(--vt-shadow-lg);
}

.cp-price__label {
  margin: 0;
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--vt-green-700);
}

.cp-price__amount {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  gap: 4px 8px;
  margin: 12px 0 0;
  color: var(--vt-muted);
  font-size: 15px;
  font-weight: 600;
}

.cp-price__amount strong {
  font-size: 52px;
  font-weight: 700;
  line-height: 1;
  letter-spacing: -0.03em;
  color: var(--vt-navy);
}

.cp-price__text {
  margin: 14px 0 0;
  font-size: 15px;
  line-height: 1.6;
  color: var(--vt-muted);
}

.cp-price__list {
  margin: 18px 0 0;
  padding-top: 18px;
  border-top: 1px solid var(--vt-line);
  font-size: 15px;
  font-weight: 600;
  color: var(--vt-ink-soft);
}

.cp-price__rating {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  margin-top: 20px;
  font-size: 14px;
  color: var(--vt-ink-soft);
  text-decoration: none;
}

.cp-price__rating:hover strong {
  text-decoration: underline;
}

.cp-stars {
  color: #f5b400;
  letter-spacing: 1px;
}

/* ---------- 2. Matières ---------- */

.cp-subjects {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 300px), 1fr));
  gap: 20px;
}

.cp-subjects--4 {
  grid-template-columns: repeat(2, minmax(0, 1fr));
}

.cp-subject {
  display: flex;
  flex-direction: column;
  padding: 28px 26px 26px;
  border-top: 4px solid var(--cp-accent);
}

.cp-subject--navy {
  --cp-accent: var(--vt-navy);
  --cp-soft: var(--vt-navy-50);
  --cp-ink: var(--vt-navy);
}

.cp-subject--green {
  --cp-accent: var(--vt-green);
  --cp-soft: var(--vt-green-50);
  --cp-ink: var(--vt-green-700);
}

.cp-subject--slate {
  --cp-accent: #475569;
  --cp-soft: #eef2f6;
  --cp-ink: #334155;
}

.cp-subject--orange {
  --cp-accent: var(--vt-orange);
  --cp-soft: var(--vt-orange-50);
  --cp-ink: var(--vt-orange-700);
}

.cp-subject__icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 50px;
  height: 50px;
  border-radius: 14px;
  background: var(--cp-soft);
  color: var(--cp-ink);
}

.cp-subject__icon svg {
  width: 26px;
  height: 26px;
}

.cp-subject__title {
  margin-top: 18px;
  font-size: 20px;
}

.cp-subject__text {
  margin: 10px 0 0;
  font-size: 15px;
  line-height: 1.6;
  color: var(--vt-muted);
}

.cp-subject__tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin: auto 0 0;
  padding: 20px 0 0;
  list-style: none;
}

.cp-subject__tags li {
  padding: 5px 11px;
  border-radius: 8px;
  background: var(--cp-soft);
  font-size: 13px;
  font-weight: 700;
  color: var(--cp-ink);
}

/* ---------- 3. Étapes ---------- */

.cp-steps {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 20px;
  margin: 0;
  padding: 0;
  list-style: none;
}

.cp-step {
  position: relative;
  padding: 28px 26px;
  border: 1px solid var(--vt-line);
  border-radius: var(--vt-radius);
  background: #fff;
}

.cp-step__num {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background: var(--vt-navy);
  font-size: 16px;
  font-weight: 700;
  color: #fff;
}

.cp-step__title {
  margin-top: 18px;
  font-size: 19px;
}

.cp-step__text {
  margin: 10px 0 0;
  font-size: 15px;
  line-height: 1.6;
  color: var(--vt-muted);
}

/* ---------- 4. Professeurs ---------- */

.cp-teachers {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 340px), 1fr));
  gap: 24px;
}

.cp-teacher {
  display: flex;
  flex-direction: column;
  overflow: hidden;
  padding: 0;
}

/* Un seul professeur : carte horizontale, photo à gauche. */
.cp-teachers--solo {
  grid-template-columns: minmax(0, 1fr);
  max-width: 980px;
  margin: 0 auto;
}

.cp-teachers--solo .cp-teacher {
  display: grid;
  grid-template-columns: minmax(0, 0.42fr) minmax(0, 0.58fr);
}

.cp-teacher__photo {
  display: flex;
  align-items: flex-end;
  justify-content: center;
  padding: 24px 24px 0;
  background: #fff;
  border-bottom: 1px solid var(--vt-line);
}

.cp-teachers--solo .cp-teacher__photo {
  border-right: 1px solid var(--vt-line);
  border-bottom: 0;
}

.cp-teacher__photo img {
  display: block;
  width: 100%;
  max-width: 320px;
  height: auto;
}

.cp-teacher__body {
  padding: 30px 32px 30px;
}

.cp-teacher__name {
  font-size: 24px;
}

.cp-teacher__role {
  margin: 4px 0 0;
  font-size: 15px;
  font-weight: 600;
  color: var(--vt-muted);
}

.cp-teacher__tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin: 16px 0 0;
  padding: 0;
  list-style: none;
}

.cp-teacher__tags li {
  padding: 4px 10px;
  border-radius: 8px;
  background: var(--vt-navy-50);
  font-size: 13px;
  font-weight: 700;
  color: var(--vt-navy);
}

.cp-teacher__tags .cp-teacher__tag--level {
  background: var(--vt-bg-soft);
  color: var(--vt-ink-soft);
}

.cp-teacher__bio {
  margin: 18px 0 0;
  font-size: 16px;
  line-height: 1.7;
  color: var(--vt-ink-soft);
}

.cp-teacher__proofs {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin: 18px 0 0;
  padding: 18px 0 0;
  border-top: 1px solid var(--vt-line);
  list-style: none;
  font-size: 15px;
  font-weight: 600;
  color: var(--vt-ink-soft);
}

.cp-teacher__proofs li {
  display: flex;
  align-items: center;
  gap: 10px;
}

.cp-teacher__proofs svg {
  width: 18px;
  height: 18px;
  flex-shrink: 0;
  stroke-width: 2.6;
  color: var(--vt-green-700);
}

.cp-teacher__links {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 4px 8px;
  margin: 18px 0 0;
  font-size: 14px;
  color: var(--vt-muted);
}

.cp-teacher__links a {
  font-weight: 700;
  color: var(--vt-navy);
  text-decoration: underline;
  text-underline-offset: 3px;
}

/* ---------- 5. Questions ---------- */

.cp-faq {
  display: grid;
  grid-template-columns: minmax(0, 0.75fr) minmax(0, 1.25fr);
  gap: 56px;
  align-items: start;
}

/* ---------- 6. Être rappelé ---------- */

.cp-book {
  background:
    radial-gradient(700px 400px at 100% 0%, rgba(95, 172, 96, 0.18), transparent 60%),
    var(--vt-navy);
  color: rgba(255, 255, 255, 0.82);
}

.cp-book__inner {
  display: grid;
  grid-template-columns: minmax(0, 0.85fr) minmax(0, 1.15fr);
  gap: 56px;
  align-items: start;
}

.cp-book__kicker {
  color: var(--vt-green-300);
}

.cp-book .cp-book__title {
  color: #fff;
}

.cp-book__text {
  margin: 16px 0 0;
  font-size: 17px;
  line-height: 1.7;
}

.cp-book__alt {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin-top: 32px;
  padding-top: 26px;
  border-top: 1px solid rgba(255, 255, 255, 0.16);
}

.cp-book__alt p {
  margin: 0 0 4px;
  font-size: 15px;
  font-weight: 600;
  color: rgba(255, 255, 255, 0.7);
}

.cp-book__alt a {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  width: fit-content;
  font-size: 16px;
  font-weight: 700;
  color: #fff;
  text-decoration: none;
}

.cp-book__alt a:hover {
  text-decoration: underline;
}

.cp-book__alt svg {
  width: 18px;
  height: 18px;
}

.cp-book__alt img {
  filter: brightness(0) invert(1);
}

.cp-book__form {
  padding: 30px 30px 26px;
  box-shadow: 0 30px 60px rgba(5, 14, 40, 0.3);
  color: var(--vt-ink);
}

/* ---------- Tablette et téléphone ---------- */

@media (max-width: 1080px) {
  .cp-hero__inner,
  .cp-faq,
  .cp-book__inner {
    grid-template-columns: minmax(0, 1fr);
    gap: 40px;
  }

  .cp-price {
    max-width: 520px;
  }

  .cp-steps {
    grid-template-columns: minmax(0, 1fr);
    max-width: 640px;
    margin: 0 auto;
    gap: 14px;
  }

  .cp-step {
    display: grid;
    grid-template-columns: 40px minmax(0, 1fr);
    column-gap: 16px;
    align-items: start;
  }

  .cp-step__title {
    margin-top: 8px;
  }

  .cp-step__text {
    grid-column: 2;
  }
}

@media (max-width: 760px) {
  .cp-subjects--4 {
    grid-template-columns: minmax(0, 1fr);
  }

  .cp-teachers--solo .cp-teacher {
    grid-template-columns: minmax(0, 1fr);
  }

  .cp-teachers--solo .cp-teacher__photo {
    border-right: 0;
    border-bottom: 1px solid var(--vt-line);
  }

  .cp-teacher__photo img {
    max-width: 240px;
  }
}

@media (max-width: 640px) {
  .cp-hero .vt-page-hero__actions .vt-btn {
    width: 100%;
  }

  .cp-price {
    padding: 24px 20px 22px;
  }

  .cp-price__amount strong {
    font-size: 44px;
  }

  .cp-subject {
    padding: 24px 20px 22px;
  }

  .cp-step {
    padding: 20px 18px;
  }

  .cp-teacher__body {
    padding: 24px 20px;
  }

  .cp-book__form {
    padding: 22px 18px 20px;
  }
}
</style>
