<template>
  <VitrineLayout>
    <!-- 1. Qui nous sommes, en une phrase et quatre chiffres -->
    <section class="vt-page-hero">
      <div class="vt-container ab-hero">
        <div>
          <h1 class="ab-hero__h1">
            <span class="vt-kicker ab-hero__kicker">À propos d’<span class="marque">OptiTAB</span></span>
            <span class="vt-sr-only"> – </span>
            <span class="vt-page-hero__title">Des cours clairs, <em>pour que chaque élève progresse.</em></span>
          </h1>
          <p class="vt-page-hero__lead">{{ presentation }}</p>
        </div>

        <ul class="vt-card ab-figures" aria-label="OptiTAB aujourd’hui">
          <li v-for="stat in vitrineStats" :key="stat.libelle">
            <span class="ab-figures__value">{{ stat.valeur }}</span>
            <span class="ab-figures__label">{{ stat.libelle }}</span>
            <span class="ab-figures__detail">{{ stat.detail }}</span>
          </li>
        </ul>
      </div>
    </section>

    <!-- 2. Comment nous travaillons -->
    <section class="vt-section">
      <div class="vt-container">
        <header v-reveal class="vt-heading">
          <p class="vt-kicker">Notre méthode</p>
          <h2 class="vt-title">Quatre engagements, pour chaque chapitre</h2>
        </header>
        <div class="ab-values">
          <article v-for="(valeur, i) in ENGAGEMENTS" :key="valeur.titre" v-reveal="i * 80" class="vt-card ab-values__card">
            <span class="ab-values__num" aria-hidden="true">{{ String(i + 1).padStart(2, '0') }}</span>
            <span class="ab-values__icon"><component :is="valeur.icone" aria-hidden="true" /></span>
            <h3 class="ab-values__title">{{ valeur.titre }}</h3>
            <p class="ab-values__text">{{ valeur.texte }}</p>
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
          <h2 class="vt-title ab-story__title">Né en classe, pensé pour chaque élève</h2>

          <blockquote class="ab-quote">
            <p>
              Quand un élève bloque, c’est rarement par manque de travail. Il lui manque une explication claire, une méthode,
              et des exercices bien corrigés pour s’entraîner.
            </p>
          </blockquote>

          <p class="ab-story__para">
            OptiTAB a été fondé par Anthony Tabet, ingénieur diplômé de l’<span class="vt-nowrap">ISAE-SUPAERO</span>, qui enseigne
            les maths et la physique-chimie du collège à la prépa.
          </p>
          <p class="ab-story__para">{{ aujourdhui }}</p>

          <ul class="ab-proofs" aria-label="Le fondateur en quelques repères">
            <li><strong>15&nbsp;ans</strong><span>d’enseignement</span></li>
            <li><strong>300+</strong><span>élèves accompagnés</span></li>
            <li><strong><span class="vt-nowrap">ISAE-SUPAERO</span></strong><span>diplôme d’ingénieur</span></li>
          </ul>
        </div>
      </div>
    </section>

    <!-- 4. Pour les parents, et comment nous joindre -->
    <section class="vt-section">
      <div class="vt-container ab-parents">
        <div v-reveal class="ab-parents__copy">
          <p class="vt-kicker">Pour les parents</p>
          <h2 class="vt-title">Un accompagnement sérieux, sans engagement</h2>
          <ul class="vt-checks ab-parents__list">
            <li>Des contenus conformes au programme officiel, classe par classe</li>
            <li>Un tableau de bord pour voir où en est votre enfant</li>
            <li>Un seul abonnement pour toutes les matières de sa classe</li>
            <li>Sans engagement&nbsp;: vous arrêtez quand vous voulez</li>
          </ul>
        </div>

        <aside v-reveal="100" class="vt-card ab-contact" aria-labelledby="ab-contact-titre">
          <p id="ab-contact-titre" class="ab-contact__title">Nous joindre</p>
          <p class="ab-contact__text">Une question&nbsp;? Réponse sous 24&nbsp;h, 7&nbsp;jours sur&nbsp;7.</p>
          <a :href="whatsappUrl" target="_blank" rel="noopener noreferrer" class="ab-contact__line" data-cta-name="whatsapp" data-cta-location="about">
            <img src="/icons/whatsapp.svg" alt="" width="20" height="20" />
            WhatsApp · {{ vitrineContact.whatsappAffiche }}
          </a>
          <a :href="`mailto:${vitrineContact.email}`" class="ab-contact__line">
            <EnvelopeIcon aria-hidden="true" />
            {{ vitrineContact.email }}
          </a>
          <div class="ab-contact__social">
            <a href="https://instagram.com/opti.tab" target="_blank" rel="noopener noreferrer" aria-label="OptiTAB sur Instagram">
              <img src="/icons/instagram.svg" alt="" width="18" height="18" />
            </a>
            <a href="https://tiktok.com/@optitab" target="_blank" rel="noopener noreferrer" aria-label="OptiTAB sur TikTok">
              <img src="/icons/tiktok.svg" alt="" width="18" height="18" />
            </a>
            <a href="https://facebook.com/optitab" target="_blank" rel="noopener noreferrer" aria-label="OptiTAB sur Facebook">
              <img src="/icons/facebook.svg" alt="" width="18" height="18" />
            </a>
            <span>@opti.tab</span>
          </div>
        </aside>
      </div>
    </section>

    <!-- 5. Un seul choix, et la connexion sur place -->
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
  EnvelopeIcon
} from '@heroicons/vue/24/outline'
import VitrineLayout from '@/components/vitrine/VitrineLayout.vue'
import VitrineFinalCta from '@/components/vitrine/VitrineFinalCta.vue'
import { vReveal } from '@/components/vitrine/reveal'
import { useModalManager, MODAL_IDS } from '@/composables/useModalManager'
import { vitrineStats, vitrineMatieres, vitrineContact, enListe } from '@/config/vitrineContent'

const { openModal } = useModalManager()
const openRegister = () => openModal(MODAL_IDS.REGISTER)
const openLogin = () => openModal(MODAL_IDS.LOGIN)

const whatsappUrl = `https://wa.me/${vitrineContact.whatsapp}?text=${encodeURIComponent(vitrineContact.messageWhatsapp)}`

// Les phrases qui citent les matières suivent config/vitrineContent.js.
const matieresAvecArticle = enListe(vitrineMatieres.map((m) => `${m.nomAvecArticle || m.nomCourt} ${m.portee}`))
const presentation = `OptiTAB est une plateforme française de cours en ligne, ${enListe(vitrineMatieres.map((m) => `en ${m.nomCourt}`))}, du CP à la prépa. Pour chaque chapitre du programme : un cours clair, une fiche de synthèse et des exercices corrigés pas à pas.`
const aujourdhui = `De ce constat est née la plateforme : à chaque chapitre, un cours clair, une fiche de synthèse et des exercices corrigés pas à pas. Aujourd’hui, l’équipe pédagogique couvre ${matieresAvecArticle}.`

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
</script>

<style scoped>
/* ---------- Accroche ---------- */

.ab-hero {
  display: grid;
  grid-template-columns: minmax(0, 1.25fr) minmax(0, 0.75fr);
  gap: 56px;
  align-items: center;
}

.ab-hero__h1 {
  margin: 0;
}

.ab-hero__kicker {
  display: block;
  margin-bottom: 14px;
}

.ab-figures {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  margin: 0;
  padding: 0;
  list-style: none;
  box-shadow: var(--vt-shadow-lg);
}

.ab-figures li {
  display: flex;
  flex-direction: column;
  gap: 2px;
  padding: 24px 22px;
}

.ab-figures li:nth-child(even) {
  border-left: 1px solid var(--vt-line);
}

.ab-figures li:nth-child(n + 3) {
  border-top: 1px solid var(--vt-line);
}

.ab-figures__value {
  font-size: 32px;
  font-weight: 700;
  line-height: 1.1;
  letter-spacing: -0.02em;
  color: var(--vt-navy);
}

.ab-figures__label {
  margin-top: 4px;
  font-size: 14px;
  font-weight: 700;
  color: var(--vt-ink);
}

.ab-figures__detail {
  font-size: 13px;
  color: var(--vt-muted);
}

/* ---------- Engagements ---------- */

.ab-values {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 18px;
}

.ab-values__card {
  position: relative;
  padding: 28px 24px 26px;
  transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

.ab-values__card:hover {
  border-color: var(--vt-navy-100);
  box-shadow: var(--vt-shadow);
}

/* Numéro discret en haut à droite de chaque engagement. */
.ab-values__num {
  position: absolute;
  top: 22px;
  right: 22px;
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.06em;
  color: var(--vt-line-strong);
}

.ab-values__icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 52px;
  height: 52px;
  border-radius: 14px;
  background: var(--vt-navy-50);
  color: var(--vt-navy);
}

.ab-values__icon svg {
  width: 26px;
  height: 26px;
}

.ab-values__title {
  margin-top: 18px;
  font-size: 18px;
}

.ab-values__text {
  margin: 10px 0 0;
  font-size: 15px;
  line-height: 1.6;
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

/* Citation : le constat à l'origine d'OptiTAB. */
.ab-quote {
  position: relative;
  margin: 28px 0 0;
  padding: 0 0 0 24px;
  border-left: 3px solid var(--vt-green);
}

.ab-quote p {
  margin: 0;
  font-size: 21px;
  font-weight: 600;
  line-height: 1.55;
  color: #fff;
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

/* ---------- Parents et contact ---------- */

.ab-parents {
  display: grid;
  grid-template-columns: minmax(0, 1.2fr) minmax(0, 0.8fr);
  gap: 56px;
  align-items: center;
}

.ab-parents__list {
  margin-top: 26px;
  font-size: 16px;
  font-weight: 600;
  color: var(--vt-ink-soft);
}

.ab-contact {
  display: flex;
  flex-direction: column;
  gap: 12px;
  padding: 28px 28px 24px;
  box-shadow: var(--vt-shadow);
}

.ab-contact__title {
  margin: 0;
  font-size: 20px;
  font-weight: 700;
  color: var(--vt-ink);
}

.ab-contact__text {
  margin: 0 0 6px;
  font-size: 15px;
  color: var(--vt-muted);
}

.ab-contact__line {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  width: fit-content;
  font-size: 16px;
  font-weight: 700;
  color: var(--vt-navy);
  text-decoration: none;
}

.ab-contact__line:hover {
  text-decoration: underline;
}

.ab-contact__line svg {
  width: 20px;
  height: 20px;
}

.ab-contact__social {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-top: 10px;
  padding-top: 18px;
  border-top: 1px solid var(--vt-line);
}

.ab-contact__social a {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 38px;
  height: 38px;
  border: 1px solid var(--vt-line);
  border-radius: 10px;
  transition: border-color 0.15s ease;
}

.ab-contact__social a:hover {
  border-color: var(--vt-navy);
}

.ab-contact__social span {
  margin-left: 6px;
  font-size: 14px;
  font-weight: 600;
  color: var(--vt-muted);
}

/* ---------- Tablette et téléphone ---------- */

@media (max-width: 1080px) {
  .ab-hero,
  .ab-story,
  .ab-parents {
    grid-template-columns: minmax(0, 1fr);
    gap: 40px;
  }

  .ab-figures {
    max-width: 560px;
  }

  .ab-values {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .ab-story {
    gap: 48px;
  }

  .ab-founder {
    max-width: 320px;
  }
}

@media (max-width: 640px) {
  .ab-figures li {
    padding: 18px 14px;
  }

  .ab-figures__value {
    font-size: 26px;
  }

  .ab-values {
    grid-template-columns: minmax(0, 1fr);
  }

  .ab-values__card {
    display: grid;
    grid-template-columns: 44px minmax(0, 1fr);
    column-gap: 14px;
    align-items: center;
    padding: 18px 16px;
  }

  .ab-values__icon {
    width: 44px;
    height: 44px;
  }

  .ab-values__num {
    top: 18px;
    right: 16px;
  }

  .ab-values__title {
    margin-top: 0;
  }

  .ab-values__text {
    grid-column: 1 / -1;
  }

  .ab-founder {
    max-width: 260px;
  }

  .ab-founder__frame {
    padding: 18px 18px 0;
    border-radius: 22px;
  }

  .ab-quote {
    padding-left: 18px;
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

  .ab-contact {
    padding: 22px 20px 20px;
  }
}
</style>
