<template>
  <VitrineLayout>
    <!-- 1. Titre, formules et pass : tous les prix visibles dès l'arrivée, sans onglet. -->
    <section class="vt-page-hero tf-top">
      <div class="vt-container">
        <header class="tf-top__head">
          <h1 class="tf-top__h1">
            <span class="vt-kicker tf-top__kicker">Tarifs</span>
            <span class="vt-sr-only"> – </span>
            <span class="vt-page-hero__title">Un seul abonnement, <em>toutes les matières.</em></span>
          </h1>
          <!-- Chaque « en <matière> » reste sur une ligne (pas de « physique- / chimie »). -->
          <p class="vt-page-hero__lead tf-top__lead">
            Ton abonnement ouvre toute ta classe, <template v-for="(matiere, i) in vitrineMatieres" :key="matiere.cle">{{ separateur(i) }}<span class="vt-nowrap">en {{ matiere.nomCourt }}</span></template>&nbsp;: cours, fiches et exercices corrigés pas à pas. Sans engagement, tu arrêtes quand tu veux.
          </p>
        </header>

        <div id="formules" class="tf-plans">
          <h2 class="vt-sr-only">Les formules et leurs prix</h2>
          <VitrinePricing :etapes="false" cta-location="tarifs" @loaded="ajouterOffresJsonLd" />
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

    <!-- 2. Ce que chaque formule ouvre -->
    <section class="vt-section">
      <div class="vt-container">
        <header v-reveal class="vt-heading">
          <p class="vt-kicker">Inclus dans chaque formule</p>
          <h2 class="vt-title">Tout pour progresser, <span class="vt-nowrap">dès le premier jour</span></h2>
          <p class="vt-lead">Quelle que soit la formule, tu as tout le contenu de ta classe. Seules la durée et l’aide d’un professeur changent.</p>
        </header>
        <ul class="tf-inclus">
          <li v-for="(item, index) in vitrineInclus" :key="item.titre" v-reveal="(index % 3) * 80" class="tf-inclus__item">
            <span class="tf-inclus__icone" aria-hidden="true">
              <component :is="ICONES[item.icone] || CheckBadgeIcon" />
            </span>
            <h3 class="tf-inclus__titre">{{ item.titre }}</h3>
            <p class="tf-inclus__texte">{{ item.texte }}</p>
          </li>
        </ul>
      </div>
    </section>

    <!-- 3. Gratuit ou abonné : ce que chacun reçoit vraiment -->
    <section class="vt-section vt-section--soft">
      <div class="vt-container">
        <header v-reveal class="vt-heading">
          <p class="vt-kicker">Comparer</p>
          <h2 class="vt-title">Gratuit ou abonné&nbsp;: ce qui change</h2>
          <p class="vt-lead">Un abonnement ou un pass ouvre toute une classe, choisie au moment du paiement.</p>
        </header>
        <div v-reveal class="vt-card tf-compare">
          <table class="tf-table">
            <caption class="vt-sr-only">Ce que donnent l’accès sans inscription, le compte gratuit et l’abonnement</caption>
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
                  <template v-if="valeur === true">
                    <CheckCircleIcon class="tf-yes" aria-hidden="true" />
                    <span class="vt-sr-only">Inclus</span>
                  </template>
                  <template v-else-if="valeur === false">
                    <MinusIcon class="tf-no" aria-hidden="true" />
                    <span class="vt-sr-only">Non inclus</span>
                  </template>
                  <span v-else class="tf-table__partiel">{{ valeur }}</span>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- 4. Questions -->
    <section class="vt-section">
      <div class="vt-container tf-faq">
        <header v-reveal class="tf-faq__intro">
          <p class="vt-kicker">Questions fréquentes</p>
          <h2 class="vt-title">Paiement, résiliation, accès</h2>
          <p class="tf-faq__more">
            Une autre question&nbsp;? <router-link to="/contact">Écris-nous</router-link>, on répond sous 24&nbsp;h.
          </p>
        </header>
        <VitrineFaqList v-reveal="100" :items="vitrineFaqTarifs" />
      </div>
    </section>

    <!-- 5. Pour ceux qui hésitent : un seul choix, et la connexion sur place. -->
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
import {
  AcademicCapIcon,
  ArrowRightIcon,
  BookOpenIcon,
  ChartBarIcon,
  CheckBadgeIcon,
  DevicePhoneMobileIcon,
  DocumentTextIcon,
  MinusIcon
} from '@heroicons/vue/24/outline'
import { CheckCircleIcon } from '@heroicons/vue/24/solid'
import VitrineLayout from '@/components/vitrine/VitrineLayout.vue'
import VitrinePricing from '@/components/vitrine/VitrinePricing.vue'
import VitrineFaqList from '@/components/vitrine/VitrineFaqList.vue'
import VitrineFinalCta from '@/components/vitrine/VitrineFinalCta.vue'
import { vReveal } from '@/components/vitrine/reveal'
import { useModalManager, MODAL_IDS } from '@/composables/useModalManager'
import { ajouterOffresJsonLd } from '@/services/seo'
import { chiffresSite, vitrineFaqTarifs, vitrineInclus, vitrineMatieres } from '@/config/vitrineContent'

const { openModal } = useModalManager()
const openRegister = () => openModal(MODAL_IDS.REGISTER)
const openLogin = () => openModal(MODAL_IDS.LOGIN)

// Accroche : suit la liste des matières (config/vitrineContent.js),
// « en maths et en physique-chimie », « en maths, en physique-chimie et en informatique ».
const separateur = (i) => (i === 0 ? '' : i === vitrineMatieres.length - 1 ? ' et ' : ', ')

const ICONES = {
  classe: AcademicCapIcon,
  cours: BookOpenIcon,
  fiche: DocumentTextIcon,
  exercices: CheckBadgeIcon,
  progression: ChartBarIcon,
  ecrans: DevicePhoneMobileIcon
}

// Valeurs : true = inclus, false = non inclus, texte = accès partiel.
// Vérifié le 2026-11-30 sur le serveur (subscriptions/acces_contenu.py) et la base :
// - sans compte : pages /ressources-gratuites/ = exercices de maths corrigés par thème,
//   formulaires de maths et de physique-chimie, tables et méthodes ; plus aucun cours en
//   libre accès depuis le 07/12/2026 (maths puis physique-chimie) ;
// - compte gratuit : en plus, l'aperçu de chaque chapitre de toutes les matières, prépa
//   comprise (début du cours, 1 exercice corrigé ; fiches verrouillées) et le suivi (XP) ;
// - abonnement : toute la classe, dans toutes les matières.
const COMPARATIF = [
  { label: `Cours et fiches de maths (${vitrineMatieres[0].premiereClasse} à la prépa MPSI)`, valeurs: [false, 'Aperçu de chaque chapitre', true] },
  { label: `Cours et fiches de physique-chimie (${vitrineMatieres[1].premiereClasse} à Terminale)`, valeurs: [false, 'Aperçu de chaque chapitre', true] },
  { label: 'Exercices corrigés pas à pas', valeurs: ['Une sélection gratuite', 'Une sélection + 1 par chapitre', `Tous (${chiffresSite.exercices})`] },
  { label: 'Formulaires, tables et méthodes', valeurs: [true, true, true] },
  { label: 'Suivi de progression et XP', valeurs: [false, true, true] },
  { label: 'Ordinateur, tablette et téléphone', valeurs: [true, true, true] }
]
</script>

<style scoped>
/* ---------- Titre et formules ---------- */

.tf-top {
  padding-bottom: 64px;
}

.tf-top__head {
  max-width: 780px;
  margin: 0 auto 40px;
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

.tf-plans {
  scroll-margin-top: 96px;
}

/* Lien discret vers les cours particuliers, sous les formules. */
.tf-hint {
  margin: 28px 0 0;
  text-align: center;
  font-size: 15px;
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

/* ---------- Inclus dans chaque formule ---------- */

.tf-inclus {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 18px;
  margin: 0;
  padding: 0;
  list-style: none;
}

.tf-inclus__item {
  padding: 26px 26px 24px;
  border: 1px solid var(--vt-line);
  border-radius: var(--vt-radius);
  background: #fff;
}

.tf-inclus__icone {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 44px;
  height: 44px;
  border-radius: 12px;
  background: var(--vt-navy-50);
  color: var(--vt-navy);
}

.tf-inclus__icone svg {
  width: 22px;
  height: 22px;
  stroke-width: 1.8;
}

.tf-inclus__titre {
  margin: 18px 0 0;
  font-size: 17px;
  font-weight: 700;
  line-height: 1.35;
  color: var(--vt-ink);
}

.tf-inclus__texte {
  margin: 8px 0 0;
  font-size: 15px;
  line-height: 1.6;
  color: var(--vt-muted);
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

.tf-table__partiel {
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
  .tf-inclus {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .tf-faq {
    grid-template-columns: minmax(0, 1fr);
    gap: 32px;
  }
}

@media (max-width: 640px) {
  .tf-top {
    padding-bottom: 48px;
  }

  .tf-top__head {
    margin-bottom: 28px;
  }

  .tf-hint {
    margin-top: 24px;
    padding: 0 8px;
  }

  .tf-hint a {
    display: inline;
  }

  .tf-hint svg {
    display: inline;
    vertical-align: -3px;
  }

  .tf-inclus {
    grid-template-columns: minmax(0, 1fr);
    gap: 12px;
  }

  .tf-inclus__item {
    display: grid;
    grid-template-columns: 40px minmax(0, 1fr);
    column-gap: 14px;
    padding: 18px;
  }

  .tf-inclus__icone {
    grid-row: span 2;
    width: 40px;
    height: 40px;
    border-radius: 10px;
  }

  .tf-inclus__titre {
    margin: 0;
    font-size: 16px;
  }

  .tf-inclus__texte {
    margin-top: 4px;
    font-size: 14px;
    line-height: 1.55;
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

  .tf-table__partiel {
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

  .tf-table__partiel {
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
