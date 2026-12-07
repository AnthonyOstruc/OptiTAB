<template>
  <VitrineLayout>
    <!-- 1. Qui nous sommes : une phrase, une mission, quatre chiffres -->
    <section class="vt-page-hero ab-hero">
      <div class="vt-container">
        <h1 class="ab-hero__h1">
          <span class="vt-kicker ab-hero__kicker">À propos d’<span class="marque">OptiTAB</span></span>
          <span class="vt-sr-only"> – </span>
          <span class="vt-page-hero__title">Des cours clairs, <em>pour que chaque élève progresse.</em></span>
        </h1>
        <p class="vt-page-hero__lead ab-hero__lead">{{ presentation }}</p>

        <ul class="ab-stats" aria-label="OptiTAB en chiffres">
          <li v-for="stat in vitrineStats" :key="stat.libelle">
            <span class="ab-stats__value">{{ stat.valeur }}</span>
            <span class="ab-stats__label">{{ stat.libelle }}</span>
          </li>
        </ul>
      </div>
    </section>

    <!-- 2. Nos engagements -->
    <section class="vt-section">
      <div class="vt-container">
        <header v-reveal class="vt-heading">
          <p class="vt-kicker">Notre méthode</p>
          <h2 class="vt-title">Quatre engagements, pour chaque chapitre</h2>
        </header>
        <div class="ab-values">
          <article v-for="(valeur, i) in ENGAGEMENTS" :key="valeur.titre" v-reveal="i * 70" class="ab-value">
            <span class="ab-value__icon"><component :is="valeur.icone" aria-hidden="true" /></span>
            <div>
              <h3 class="ab-value__title">{{ valeur.titre }}</h3>
              <p class="ab-value__text">{{ valeur.texte }}</p>
            </div>
          </article>
        </div>
      </div>
    </section>

    <!-- 3. Notre histoire : le fondateur, son constat, ses repères -->
    <section class="vt-section ab-story-band">
      <div class="vt-container ab-story">
        <figure v-reveal class="ab-founder">
          <div class="ab-founder__frame">
            <img src="/images/professeurs/anthony.jpg" alt="Anthony Tabet, fondateur d’OptiTAB" width="479" height="521" loading="lazy" decoding="async" />
          </div>
          <figcaption>
            <strong>Anthony Tabet</strong>
            <span>Fondateur d’OptiTAB</span>
          </figcaption>
        </figure>

        <div v-reveal="100" class="ab-story__text">
          <p class="vt-kicker ab-story__kicker">Notre histoire</p>
          <h2 class="vt-title ab-story__title">Tout est parti d’une salle de classe</h2>

          <figure class="ab-quote">
            <svg class="ab-quote__mark" viewBox="0 0 32 24" aria-hidden="true" focusable="false">
              <path
                d="M0 24V14.4C0 6.4 4.3 1.6 12.2 0l1.3 3.4C9 4.8 6.9 7.5 6.6 11.2H12.8V24H0Zm19.2 0V14.4c0-8 4.3-12.8 12.2-14.4l1.3 3.4c-4.5 1.4-6.6 4.1-6.9 7.8H32V24H19.2Z"
              />
            </svg>
            <blockquote>
              <p>
                Un élève qui bloque n’a pas besoin de travailler plus.
                <strong>Il a besoin qu’on lui explique mieux.</strong>
              </p>
            </blockquote>
            <figcaption>Anthony Tabet, fondateur</figcaption>
          </figure>

          <p class="ab-story__para">
            OptiTAB a été fondé par Anthony Tabet, titulaire d’un double diplôme d’ingénieur
            (<span class="vt-nowrap">ISAE-SUPAERO</span> et ESIB) et ingénieur calcul de structures. Il enseigne les maths, la
            physique-chimie et l’ingénierie, du collège aux études supérieures.
          </p>
          <p class="ab-story__para">{{ aujourdhui }}</p>

          <ul class="ab-proofs" aria-label="Le fondateur en quelques repères">
            <li><strong>15&nbsp;ans</strong><span>d’enseignement</span></li>
            <li><strong>300+</strong><span>élèves accompagnés</span></li>
            <li><strong>2&nbsp;diplômes</strong><span>d’ingénieur, <span class="vt-nowrap">ISAE-SUPAERO</span> et ESIB</span></li>
          </ul>
        </div>
      </div>
    </section>

    <!-- 4. Ce que nous proposons : la plateforme et les cours particuliers -->
    <section class="vt-section vt-section--soft" aria-labelledby="ab-offres-titre">
      <div class="vt-container">
        <header v-reveal class="vt-heading">
          <p class="vt-kicker">Ce que nous proposons</p>
          <h2 id="ab-offres-titre" class="vt-title">Deux façons d’avancer avec <span class="marque">OptiTAB</span></h2>
        </header>
        <div class="ab-offers">
          <article v-for="(offre, i) in OFFRES" :key="offre.titre" v-reveal="i * 90" class="vt-card ab-offer">
            <span class="ab-offer__icon"><component :is="offre.icone" aria-hidden="true" /></span>
            <h3 class="ab-offer__title">{{ offre.titre }}</h3>
            <p class="ab-offer__text">{{ offre.texte }}</p>
            <ul class="vt-checks ab-offer__list">
              <li v-for="point in offre.points" :key="point">{{ point }}</li>
            </ul>
            <router-link :to="offre.lien" class="vt-btn vt-btn--ghost ab-offer__btn" :data-cta-name="offre.cta" data-cta-location="about_offres">
              {{ offre.bouton }}
              <ArrowRightIcon aria-hidden="true" />
            </router-link>
          </article>
        </div>
      </div>
    </section>

    <!-- 5. Nous joindre : un bandeau, sans détour -->
    <section class="ab-contact" aria-label="Nous joindre">
      <div class="vt-container">
        <div v-reveal class="ab-contact__inner">
          <p class="ab-contact__text"><strong>Une question&nbsp;?</strong> Nous répondons sous 24&nbsp;h, 7&nbsp;jours sur&nbsp;7.</p>
          <div class="ab-contact__links">
            <a :href="whatsappUrl" target="_blank" rel="noopener noreferrer" data-cta-name="whatsapp" data-cta-location="about">
              <img src="/icons/whatsapp.svg" alt="" width="18" height="18" />
              {{ vitrineContact.whatsappAffiche }}
            </a>
            <a :href="`mailto:${vitrineContact.email}`">
              <EnvelopeIcon aria-hidden="true" />
              {{ vitrineContact.email }}
            </a>
            <span class="ab-contact__social">
              <a href="https://instagram.com/opti.tab" target="_blank" rel="noopener noreferrer" aria-label="OptiTAB sur Instagram">
                <img src="/icons/instagram.svg" alt="" width="18" height="18" />
              </a>
              <a href="https://tiktok.com/@optitab" target="_blank" rel="noopener noreferrer" aria-label="OptiTAB sur TikTok">
                <img src="/icons/tiktok.svg" alt="" width="18" height="18" />
              </a>
              <a href="https://facebook.com/optitab" target="_blank" rel="noopener noreferrer" aria-label="OptiTAB sur Facebook">
                <img src="/icons/facebook.svg" alt="" width="18" height="18" />
              </a>
            </span>
          </div>
        </div>
      </div>
    </section>

    <!-- 6. Un seul choix, et la connexion sur place -->
    <VitrineFinalCta
      titre="Envie d’essayer&nbsp;?"
      texte="Crée ton compte gratuit et ouvre un aperçu de chaque chapitre, dans toutes les matières. Sans carte bancaire."
    >
      <button type="button" class="vt-btn vt-btn--green" data-cta-name="signup" data-cta-location="about_final" @click="openRegister">
        Créer mon compte gratuit
        <ArrowRightIcon aria-hidden="true" />
      </button>
      <template #apres>
        Déjà un compte&nbsp;?
        <button type="button" data-cta-name="login" data-cta-location="about_final" @click="openLogin">Se connecter</button>
      </template>
    </VitrineFinalCta>
  </VitrineLayout>
</template>

<script setup>
import {
  ArrowRightIcon,
  BookOpenIcon,
  CheckBadgeIcon,
  PencilSquareIcon,
  ChatBubbleLeftRightIcon,
  EnvelopeIcon,
  ComputerDesktopIcon,
  UserGroupIcon
} from '@heroicons/vue/24/outline'
import VitrineLayout from '@/components/vitrine/VitrineLayout.vue'
import VitrineFinalCta from '@/components/vitrine/VitrineFinalCta.vue'
import { vReveal } from '@/components/vitrine/reveal'
import { useModalManager, MODAL_IDS } from '@/composables/useModalManager'
import { vitrineStats, vitrineMatieres, vitrineContact, vitrinePrix, enListe } from '@/config/vitrineContent'
import { coursMatieresEnTexte, coursPortee, coursPrixDepart } from '@/config/vitrineCoursParticuliers'

const { openModal } = useModalManager()
const openRegister = () => openModal(MODAL_IDS.REGISTER)
const openLogin = () => openModal(MODAL_IDS.LOGIN)

const whatsappUrl = `https://wa.me/${vitrineContact.whatsapp}?text=${encodeURIComponent(vitrineContact.messageWhatsapp)}`

// Les phrases qui citent les matières suivent config/vitrineContent.js
// (plateforme) et config/vitrineCoursParticuliers.js (cours particuliers).
const matieresAvecArticle = enListe(vitrineMatieres.map((m) => `${m.nomAvecArticle || m.nomCourt} ${m.portee}`))
const matieresPlateforme = enListe(vitrineMatieres.map((m) => `en ${m.nomCourt}`))
const presentation = `OptiTAB est une plateforme française de cours en ligne, ${matieresPlateforme}, ${vitrineMatieres[0].etendue}. Pour chaque chapitre du programme\u00a0: un cours clair, une fiche de synthèse et des exercices corrigés pas à pas.`
const aujourdhui = `De ce constat est née la plateforme\u00a0: à chaque chapitre, un cours clair, une fiche de synthèse et des exercices corrigés pas à pas. Aujourd’hui, l’équipe pédagogique couvre ${matieresAvecArticle}.`

const ENGAGEMENTS = [
  {
    icone: BookOpenIcon,
    titre: 'Le programme officiel',
    texte: 'Chaque chapitre suit le programme de l’Éducation nationale, classe par classe, et il est mis à jour à chaque réforme.'
  },
  {
    icone: CheckBadgeIcon,
    titre: 'Écrit par des enseignants',
    texte: 'Des enseignants expérimentés rédigent et relisent chaque cours, chaque fiche et chaque corrigé.'
  },
  {
    icone: PencilSquareIcon,
    titre: 'Corrigé pas à pas',
    texte: 'Chaque exercice donne la méthode, les étapes, le résultat et l’erreur fréquente à éviter.'
  },
  {
    icone: ChatBubbleLeftRightIcon,
    titre: 'Un humain joignable',
    texte: 'Une question sur un exercice ou sur ton compte : on répond sous 24 h, 7 jours sur 7.'
  }
]

const OFFRES = [
  {
    icone: ComputerDesktopIcon,
    titre: 'La plateforme en ligne',
    texte: `Cours, fiches de synthèse et exercices corrigés pas à pas, ${matieresPlateforme}, avec un tableau de bord pour suivre les progrès.`,
    points: ['Un seul abonnement pour toutes les matières de la classe', 'Un suivi pour l’élève et pour ses parents', `Abonnement dès ${vitrinePrix.abonnement.prix} par ${vitrinePrix.abonnement.periode}, sans engagement`],
    bouton: 'Voir les tarifs',
    lien: '/tarifs',
    cta: 'pricing'
  },
  {
    icone: UserGroupIcon,
    titre: 'Les cours particuliers',
    texte: `Des cours en visio avec un professeur expérimenté, en ${coursMatieresEnTexte}.`,
    points: [`${coursPortee.charAt(0).toUpperCase()}${coursPortee.slice(1)}`, `À partir de ${coursPrixDepart}\u00a0€ de l’heure, tarif fixé selon l’élève`, 'Premier échange gratuit, sans engagement'],
    bouton: 'Découvrir les cours particuliers',
    lien: '/cours-particuliers',
    cta: 'tutoring'
  }
]
</script>

<style scoped>
/* ---------- 1. Accroche : centrée, chiffres en bandeau ---------- */

.ab-hero {
  text-align: center;
}

.ab-hero__h1 {
  max-width: 1100px;
  margin: 0 auto;
}

.ab-hero__kicker {
  display: block;
  margin-bottom: 16px;
}

/* Deuxième ligne du titre toujours après la virgule. */
.ab-hero .vt-page-hero__title {
  font-size: clamp(32px, 4.1vw, 54px);
}

.ab-hero .vt-page-hero__title em {
  display: block;
}

.ab-hero__lead {
  max-width: 720px;
  margin-left: auto;
  margin-right: auto;
}

.ab-stats {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  max-width: 960px;
  margin: 48px auto 0;
  padding: 0;
  overflow: hidden;
  border: 1px solid var(--vt-line);
  border-radius: var(--vt-radius);
  background: #fff;
  box-shadow: var(--vt-shadow);
  list-style: none;
}

.ab-stats li {
  display: flex;
  flex-direction: column;
  gap: 4px;
  padding: 24px 16px;
}

.ab-stats li + li {
  border-left: 1px solid var(--vt-line);
}

.ab-stats__value {
  font-size: 34px;
  font-weight: 700;
  line-height: 1.1;
  letter-spacing: -0.02em;
  color: var(--vt-navy);
}

.ab-stats__label {
  font-size: 14px;
  font-weight: 600;
  color: var(--vt-muted);
}

/* ---------- 2. Engagements : 2 × 2, aérés ---------- */

.ab-values {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 20px;
  max-width: 1000px;
  margin: 0 auto;
}

.ab-value {
  display: grid;
  grid-template-columns: 52px minmax(0, 1fr);
  gap: 18px;
  align-items: start;
  padding: 26px 28px;
  border: 1px solid var(--vt-line);
  border-radius: var(--vt-radius);
  background: #fff;
  transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

.ab-value:hover {
  border-color: var(--vt-navy-100);
  box-shadow: var(--vt-shadow);
}

.ab-value__icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 52px;
  height: 52px;
  border-radius: 14px;
  background: var(--vt-navy-50);
  color: var(--vt-navy);
}

.ab-value__icon svg {
  width: 26px;
  height: 26px;
}

.ab-value__title {
  margin-top: 4px;
  font-size: 19px;
}

.ab-value__text {
  margin: 8px 0 0;
  font-size: 15.5px;
  line-height: 1.65;
  color: var(--vt-muted);
}

/* ---------- Histoire ---------- */

/* Bandeau bleu marine : la présentation du fondateur se détache du reste. */
.ab-story-band {
  position: relative;
  overflow: hidden;
  background:
    radial-gradient(720px 420px at 100% 0%, rgba(95, 172, 96, 0.2), transparent 60%),
    radial-gradient(600px 400px at 0% 100%, rgba(255, 255, 255, 0.06), transparent 60%),
    var(--vt-navy);
  color: rgba(255, 255, 255, 0.82);
}

.ab-story {
  display: grid;
  grid-template-columns: minmax(0, 0.8fr) minmax(0, 1.2fr);
  gap: 72px;
  align-items: center;
}

.ab-founder {
  position: relative;
  width: 100%;
  max-width: 400px;
  margin: 0 auto;
}

.ab-founder__frame {
  overflow: hidden;
  padding: 24px 24px 0;
  border-radius: 28px;
  /* Blanc pur, comme le fond de la photo : aucun raccord visible. */
  background: #fff;
  box-shadow: 0 30px 60px rgba(5, 14, 40, 0.35);
}

.ab-founder img {
  display: block;
  width: 100%;
  height: auto;
}

.ab-founder figcaption {
  position: absolute;
  left: 50%;
  bottom: 20px;
  display: flex;
  flex-direction: column;
  align-items: center;
  width: max-content;
  max-width: calc(100% - 32px);
  padding: 10px 20px;
  border-radius: 14px;
  background: rgba(255, 255, 255, 0.97);
  box-shadow: var(--vt-shadow);
  transform: translateX(-50%);
  text-align: center;
  line-height: 1.35;
}

.ab-founder strong {
  font-size: 16px;
  color: var(--vt-ink);
}

.ab-founder figcaption > span {
  font-size: 12px;
  font-weight: 600;
  color: var(--vt-muted);
}

.ab-story__kicker {
  color: var(--vt-green-300);
}

.ab-story-band .ab-story__title {
  color: #fff;
}

/* Citation : le constat à l'origine d'OptiTAB, dans une carte translucide. */
.ab-quote {
  position: relative;
  margin: 32px 0 0;
  padding: 30px 32px 26px;
  border: 1px solid rgba(255, 255, 255, 0.12);
  border-radius: 20px;
  background: linear-gradient(135deg, rgba(255, 255, 255, 0.09), rgba(255, 255, 255, 0.03));
  box-shadow: 0 20px 40px rgba(5, 14, 40, 0.18);
}

.ab-quote__mark {
  display: block;
  width: 30px;
  height: 22px;
  margin-bottom: 18px;
  fill: var(--vt-green-300);
}

.ab-quote blockquote {
  margin: 0;
}

.ab-quote p {
  margin: 0;
  font-size: clamp(19px, 1.75vw, 23px);
  font-weight: 500;
  line-height: 1.5;
  letter-spacing: -0.005em;
  color: rgba(255, 255, 255, 0.86);
  text-wrap: pretty;
}

/* La seconde phrase porte le message : elle passe en vert, à la ligne. */
.ab-quote strong {
  display: block;
  margin-top: 4px;
  font-weight: 700;
  color: var(--vt-green-300);
}

.ab-quote figcaption {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-top: 22px;
  font-size: 14px;
  font-weight: 600;
  letter-spacing: 0.01em;
  color: rgba(255, 255, 255, 0.66);
}

.ab-quote figcaption::before {
  content: '';
  width: 28px;
  height: 2px;
  border-radius: 2px;
  background: var(--vt-green);
}

.ab-story__para {
  margin: 22px 0 0;
  font-size: 16px;
  line-height: 1.75;
}

.ab-story__para + .ab-story__para {
  margin-top: 12px;
}

/* Trois repères, séparés par de fines lignes. */
.ab-proofs {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  margin: 32px 0 0;
  padding: 24px 0 0;
  border-top: 1px solid rgba(255, 255, 255, 0.16);
  list-style: none;
}

.ab-proofs li {
  display: flex;
  flex-direction: column;
  gap: 4px;
  padding: 0 20px;
}

.ab-proofs li:first-child {
  padding-left: 0;
}

.ab-proofs li + li {
  border-left: 1px solid rgba(255, 255, 255, 0.16);
}

.ab-proofs strong {
  font-size: clamp(19px, 1.7vw, 24px);
  font-weight: 700;
  line-height: 1.2;
  letter-spacing: -0.01em;
  color: #fff;
}

.ab-proofs li > span {
  font-size: 14px;
  color: rgba(255, 255, 255, 0.72);
}

/* ---------- 4. Ce que nous proposons ---------- */

.ab-offers {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 24px;
  max-width: 1000px;
  margin: 0 auto;
}

.ab-offer {
  display: flex;
  flex-direction: column;
  padding: 32px 32px 30px;
}

.ab-offer__icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 52px;
  height: 52px;
  border-radius: 14px;
  background: var(--vt-green-50);
  color: var(--vt-green-700);
}

.ab-offer__icon svg {
  width: 26px;
  height: 26px;
}

.ab-offer__title {
  margin-top: 20px;
  font-size: 22px;
}

.ab-offer__text {
  margin: 10px 0 0;
  font-size: 16px;
  line-height: 1.65;
  color: var(--vt-muted);
}

.ab-offer__list {
  margin: 20px 0 28px;
  padding-top: 20px;
  border-top: 1px solid var(--vt-line);
  font-size: 15px;
  font-weight: 600;
  color: var(--vt-ink-soft);
}

.ab-offer__btn {
  align-self: flex-start;
  margin-top: auto;
}

/* ---------- 5. Nous joindre ---------- */

.ab-contact {
  padding: 56px 0;
}

.ab-contact__inner {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 16px 32px;
  padding: 22px 28px;
  border: 1px solid var(--vt-line);
  border-radius: var(--vt-radius);
  background: #fff;
}

.ab-contact__text {
  margin: 0;
  font-size: 16px;
  color: var(--vt-muted);
}

.ab-contact__text strong {
  color: var(--vt-ink);
}

.ab-contact__links {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 12px 24px;
}

.ab-contact__links > a {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  font-size: 15px;
  font-weight: 700;
  color: var(--vt-navy);
  text-decoration: none;
}

.ab-contact__links > a:hover {
  text-decoration: underline;
}

.ab-contact__links svg {
  width: 18px;
  height: 18px;
}

.ab-contact__social {
  display: inline-flex;
  gap: 8px;
}

.ab-contact__social a {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 36px;
  height: 36px;
  border: 1px solid var(--vt-line);
  border-radius: 10px;
  transition: border-color 0.15s ease;
}

.ab-contact__social a:hover {
  border-color: var(--vt-navy);
}

/* ---------- Tablette et téléphone ---------- */

@media (max-width: 1080px) {
  .ab-story {
    grid-template-columns: minmax(0, 1fr);
    gap: 48px;
  }

  .ab-founder {
    max-width: 320px;
  }
}

@media (max-width: 860px) {
  .ab-stats {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .ab-stats li:nth-child(3) {
    border-left: 0;
  }

  .ab-stats li:nth-child(n + 3) {
    border-top: 1px solid var(--vt-line);
  }

  .ab-values,
  .ab-offers {
    grid-template-columns: minmax(0, 1fr);
    max-width: 640px;
  }
}

@media (max-width: 640px) {
  .ab-stats {
    margin-top: 32px;
  }

  .ab-stats li {
    padding: 18px 12px;
  }

  .ab-stats__value {
    font-size: 26px;
  }

  .ab-stats__label {
    font-size: 13px;
  }

  .ab-value {
    grid-template-columns: 44px minmax(0, 1fr);
    gap: 14px;
    padding: 20px 18px;
  }

  .ab-value__icon {
    width: 44px;
    height: 44px;
  }

  .ab-value__title {
    margin-top: 2px;
    font-size: 17px;
  }

  .ab-value__text {
    font-size: 15px;
  }

  .ab-founder {
    max-width: 260px;
  }

  .ab-founder__frame {
    padding: 18px 18px 0;
    border-radius: 22px;
  }

  .ab-quote {
    padding: 22px 20px 20px;
    border-radius: 16px;
  }

  .ab-quote__mark {
    width: 24px;
    height: 18px;
    margin-bottom: 14px;
  }

  .ab-quote p {
    font-size: 18px;
  }

  .ab-story__para {
    font-size: 15px;
  }

  /* Repères empilés : « ISAE-SUPAERO » ne tient pas sur un tiers d'écran. */
  .ab-proofs {
    grid-template-columns: minmax(0, 1fr);
    gap: 14px;
  }

  .ab-proofs li,
  .ab-proofs li:first-child {
    flex-direction: row;
    align-items: baseline;
    gap: 10px;
    padding: 0;
  }

  .ab-proofs li + li {
    padding-top: 14px;
    border-left: 0;
    border-top: 1px solid rgba(255, 255, 255, 0.16);
  }

  .ab-proofs strong {
    font-size: 20px;
  }

  .ab-offer {
    padding: 24px 20px 22px;
  }

  .ab-offer__btn {
    align-self: stretch;
  }

  .ab-contact {
    padding: 40px 0;
  }

  .ab-contact__inner {
    flex-direction: column;
    align-items: flex-start;
    padding: 20px;
  }

  .ab-contact__links {
    flex-direction: column;
    align-items: flex-start;
    gap: 14px;
  }
}
</style>
