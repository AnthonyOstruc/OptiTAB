<template>
  <VitrineLayout>
    <!-- 1. Titre et formules : les prix sont visibles dès l'arrivée, sans bouton à chercher. -->
    <section class="vt-page-hero tf-top">
      <div class="vt-container">
        <header class="tf-top__head">
          <h1 class="tf-top__h1">
            <span class="vt-kicker tf-top__kicker">Tarifs</span>
            <span class="vt-sr-only"> – </span>
            <span class="vt-page-hero__title">Un seul abonnement, <em>toutes les matières.</em></span>
          </h1>
          <p class="vt-page-hero__lead tf-top__lead">{{ accroche }}</p>
          <ul class="vt-page-hero__reassure tf-top__reassure">
            <li>Dès 3,99&nbsp;€</li>
            <li>Sans engagement</li>
            <li>Paiement sécurisé</li>
          </ul>
        </header>

        <div id="formules" class="tf-plans">
          <h2 class="vt-sr-only">Les formules</h2>
          <VitrinePricing :etapes="false" />
        </div>

        <!-- Les cours particuliers ont leur propre page : un simple lien. -->
        <p class="tf-hint">
          Besoin d’un prof en direct&nbsp;?
          <router-link to="/cours-particuliers" data-cta-name="tutoring" data-cta-location="tarifs_hint">
            Découvre nos cours particuliers
            <ArrowRightIcon aria-hidden="true" />
          </router-link>
        </p>
      </div>
    </section>

    <!-- 2. Gratuit ou abonné : ce que chacun reçoit vraiment -->
    <section class="vt-section vt-section--soft">
      <div class="vt-container">
        <header v-reveal class="vt-heading">
          <p class="vt-kicker">Comparer</p>
          <h2 class="vt-title">Gratuit ou abonné&nbsp;: ce qui change</h2>
          <p class="vt-lead">Un abonnement ou un pass ouvre toute une classe, choisie au moment du paiement.</p>
        </header>
        <div v-reveal class="vt-card tf-compare">
          <table class="tf-table">
            <thead>
              <tr>
                <th scope="col"><span class="vt-sr-only">Contenu</span></th>
                <th scope="col">Sans inscription</th>
                <th scope="col">Compte gratuit</th>
                <th scope="col" class="tf-table__featured">Abonnement</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="ligne in COMPARATIF" :key="ligne.label">
                <th scope="row">{{ ligne.label }}</th>
                <td v-for="(valeur, i) in ligne.valeurs" :key="i" :class="{ 'tf-table__featured': i === 2 }">
                  <CheckCircleIcon v-if="valeur === true" class="tf-yes" aria-label="Inclus" />
                  <MinusIcon v-else-if="valeur === false" class="tf-no" aria-label="Non inclus" />
                  <span v-else>{{ valeur }}</span>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- 3. Questions -->
    <section class="vt-section">
      <div class="vt-container tf-faq">
        <header v-reveal class="tf-faq__intro">
          <p class="vt-kicker">Questions fréquentes</p>
          <h2 class="vt-title">Paiement, résiliation, accès</h2>
          <p class="tf-faq__more">
            Une autre question&nbsp;? <router-link to="/contact">Écris-nous</router-link>, on répond sous 24&nbsp;h.
          </p>
        </header>
        <VitrineFaqList v-reveal="100" :items="FAQ" />
      </div>
    </section>

    <!-- 4. Pour ceux qui hésitent : un seul choix, et la connexion sur place. -->
    <VitrineFinalCta
      titre="Pas encore décidé&nbsp;?"
      texte="Crée ton compte gratuit&nbsp;: tu ouvres un aperçu de chaque chapitre, dans toutes les matières. Sans carte bancaire."
    >
      <button type="button" class="vt-btn vt-btn--green" data-cta-name="signup" data-cta-location="tarifs_final" @click="openRegister">
        Créer mon compte gratuit
        <ArrowRightIcon aria-hidden="true" />
      </button>
      <template #apres>
        Déjà un compte&nbsp;?
        <button type="button" data-cta-name="login" data-cta-location="tarifs_final" @click="openLogin">Se connecter</button>
      </template>
    </VitrineFinalCta>
  </VitrineLayout>
</template>

<script setup>
import { ArrowRightIcon, MinusIcon } from '@heroicons/vue/24/outline'
import { CheckCircleIcon } from '@heroicons/vue/24/solid'
import VitrineLayout from '@/components/vitrine/VitrineLayout.vue'
import VitrinePricing from '@/components/vitrine/VitrinePricing.vue'
import VitrineFaqList from '@/components/vitrine/VitrineFaqList.vue'
import VitrineFinalCta from '@/components/vitrine/VitrineFinalCta.vue'
import { vReveal } from '@/components/vitrine/reveal'
import { useModalManager, MODAL_IDS } from '@/composables/useModalManager'
import { vitrineFaq, vitrineMatieres, enListe } from '@/config/vitrineContent'

const { openModal } = useModalManager()
const openRegister = () => openModal(MODAL_IDS.REGISTER)
const openLogin = () => openModal(MODAL_IDS.LOGIN)

// Suit la liste des matières (config/vitrineContent.js).
const accroche = `Ton abonnement ouvre toute ta classe, ${enListe(vitrineMatieres.map((m) => `en ${m.nomCourt}`))} : cours, fiches et exercices corrigés pas à pas. Sans engagement, tu arrêtes quand tu veux.`

// Valeurs : true = inclus, false = non inclus, texte = accès partiel.
// Vérifié le 2026-11-27 sur le serveur (subscriptions/acces_contenu.py) et la base :
// - sans compte : pages /ressources-gratuites/ = cours et fiches de maths du CP à la
//   Terminale, 2 à 3 exercices corrigés par chapitre de maths, rien en physique-chimie ;
// - compte gratuit : en plus, l'aperçu de chaque chapitre de toutes les matières
//   (début du cours, 1 exercice corrigé ; fiches verrouillées) et le suivi (XP) ;
// - abonnement : toute la classe, dans toutes les matières.
const COMPARATIF = [
  { label: 'Cours et fiches de maths (CP à Terminale)', valeurs: [true, true, true] },
  { label: 'Cours de physique-chimie', valeurs: [false, 'Le début de chaque cours', true] },
  { label: 'Fiches de physique-chimie', valeurs: [false, false, true] },
  { label: 'Exercices corrigés pas à pas', valeurs: ['2 à 3 par chapitre de maths', '+ 1 par chapitre, toutes matières', true] },
  { label: 'Suivi de progression et XP', valeurs: [false, true, true] },
  { label: 'Ordinateur, tablette et téléphone', valeurs: [true, true, true] }
]

// Questions de l'accueil liées au paiement, complétées par deux questions propres aux tarifs.
const QUESTIONS_ACCUEIL = [
  'Quelle formule choisir ?',
  'Est-ce que je peux essayer gratuitement ?',
  'Puis-je annuler à tout moment ?',
  'Le paiement est-il sécurisé ?'
]
const normalize = (s) => s.replace(/\s/g, ' ').replace(/ ([?:!;])/g, '$1')
const FAQ = [
  ...QUESTIONS_ACCUEIL.map((q) => vitrineFaq.find((item) => normalize(item.question) === normalize(q))).filter(Boolean),
  {
    question: 'Un abonnement donne accès à quelle classe ?',
    answer: 'À une classe, que tu choisis au moment du paiement : tous ses chapitres sont débloqués, dans toutes les matières (maths et physique-chimie), avec leurs cours, fiches et exercices corrigés. Pour une autre classe, il faut une autre souscription.'
  },
  {
    question: 'Faut-il créer un compte avant de payer ?',
    answer: 'Non. Si tu n’as pas encore de compte, il est créé automatiquement avec l’adresse e-mail utilisée lors du paiement.'
  }
]
</script>
<style scoped>
/* ---------- Titre et formules ---------- */

.tf-top__head {
  max-width: 780px;
  margin: 0 auto 44px;
  text-align: center;
}

.tf-top__h1 {
  margin: 0;
}

.tf-top__kicker {
  display: block;
  margin-bottom: 14px;
}

.tf-top__lead {
  margin-left: auto;
  margin-right: auto;
}

.tf-top__reassure {
  justify-content: center;
}

.tf-plans {
  scroll-margin-top: 96px;
}

/* Lien discret vers les cours particuliers, sous les formules. */
.tf-hint {
  margin: 36px 0 0;
  text-align: center;
  font-size: 16px;
  color: var(--vt-muted);
}

.tf-hint a {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  margin-left: 4px;
  font-weight: 700;
  color: var(--vt-navy);
  text-decoration: underline;
  text-underline-offset: 3px;
}

.tf-hint a:hover {
  text-decoration-thickness: 2px;
}

.tf-hint svg {
  width: 16px;
  height: 16px;
}

/* ---------- Comparatif ---------- */

.tf-compare {
  max-width: 920px;
  margin: 0 auto;
  overflow: hidden;
}

.tf-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 15px;
}

.tf-table th,
.tf-table td {
  padding: 16px 18px;
  border-top: 1px solid var(--vt-line);
  text-align: center;
  vertical-align: middle;
  color: var(--vt-ink-soft);
}

.tf-table thead th {
  border-top: 0;
  font-size: 14px;
  font-weight: 700;
  color: var(--vt-ink);
}

.tf-table tbody th {
  text-align: left;
  font-weight: 700;
  color: var(--vt-ink);
}

.tf-table td span {
  font-size: 14px;
  font-weight: 600;
  color: var(--vt-muted);
}

.tf-table__featured {
  background: var(--vt-navy-50);
}

.tf-table thead .tf-table__featured {
  color: var(--vt-navy);
}

.tf-yes {
  width: 24px;
  height: 24px;
  color: var(--vt-green-700);
  vertical-align: middle;
}

.tf-no {
  width: 20px;
  height: 20px;
  color: #b6bdcc;
  vertical-align: middle;
}

/* ---------- Questions ---------- */

.tf-faq {
  display: grid;
  grid-template-columns: minmax(0, 0.75fr) minmax(0, 1.25fr);
  gap: 56px;
  align-items: start;
}

.tf-faq__more {
  margin: 20px 0 0;
  font-size: 15px;
  color: var(--vt-muted);
}

.tf-faq__more a {
  color: var(--vt-navy);
  font-weight: 700;
}

@media (max-width: 1080px) {
  .tf-faq {
    grid-template-columns: minmax(0, 1fr);
    gap: 32px;
  }
}

@media (max-width: 640px) {
  .tf-top__head {
    margin-bottom: 32px;
  }

  .tf-hint {
    margin-top: 28px;
    padding: 0 8px;
  }

  .tf-hint a {
    display: inline;
  }

  .tf-hint svg {
    display: inline;
    vertical-align: -3px;
  }

  .tf-table th,
  .tf-table td {
    padding: 12px 6px;
  }

  .tf-table thead th {
    font-size: 12px;
    line-height: 1.3;
  }

  .tf-table tbody th {
    padding-left: 12px;
    font-size: 13px;
    line-height: 1.35;
  }

  .tf-table td span {
    display: block;
    font-size: 12px;
    line-height: 1.3;
  }

}

/* Petits écrans : colonnes fixes calées sur le mot le plus long de chacune
   (« progression », « inscription », « chapitre », « Abonnement ») */
@media (max-width: 400px) {
  .tf-table {
    table-layout: fixed;
  }

  .tf-table thead th:nth-child(1) {
    width: 30%;
  }

  .tf-table thead th:nth-child(2) {
    width: 24%;
  }

  .tf-table thead th:nth-child(3) {
    width: 20%;
  }

  .tf-table th,
  .tf-table td {
    padding: 10px 3px;
  }

  .tf-table thead th {
    font-size: 11px;
  }

  .tf-table tbody th {
    padding-left: 10px;
    font-size: 12px;
  }

  .tf-table td span {
    font-size: 11px;
  }

  .tf-yes {
    width: 20px;
    height: 20px;
  }

  .tf-no {
    width: 16px;
    height: 16px;
  }
}

@media (max-width: 350px) {
  .tf-table thead th {
    font-size: 10px;
  }

  .tf-table thead th:nth-child(1) {
    width: 31%;
  }

  .tf-table thead th:nth-child(2) {
    width: 22%;
  }

  .tf-table thead th:nth-child(3) {
    width: 19%;
  }
}
</style>
