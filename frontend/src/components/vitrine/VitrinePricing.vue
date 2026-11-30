<template>
  <div class="vp">
    <!-- Du gratuit à l'abonnement, dans l'ordre où l'élève les découvre (accueil). -->
    <ol v-if="etapes" class="vp-ladder">
      <li
        v-for="(formule, index) in vitrineFormules"
        :key="formule.titre"
        :class="['vp-ladder__step', { 'vp-ladder__step--featured': formule.miseEnAvant }]"
      >
        <span class="vp-ladder__index">{{ index + 1 }}</span>
        <span class="vp-ladder__body">
          <span class="vp-ladder__head">
            <strong>{{ formule.titre }}</strong>
            <span class="vp-ladder__price">{{ formule.prix }}</span>
          </span>
          <span class="vp-ladder__text">{{ formule.texte }}</span>
        </span>
      </li>
    </ol>

    <!-- Paiement existant (choix de la classe puis Stripe), avec les cartes de la vitrine. -->
    <div class="vp-plans">
      <PricingPlans :show-header="false" section-id="">
        <template #cartes="{ submitting, choisir }">
          <VitrineOffres
            :submitting="submitting"
            :cta-location="ctaLocation"
            :passes="passes"
            @choisir="choisir"
            @loaded="(offres) => emit('loaded', offres)"
          />
        </template>
      </PricingPlans>
    </div>

    <ul class="vp-trust">
      <li><LockClosedIcon aria-hidden="true" />Paiement sécurisé par Stripe</li>
      <li><ArrowPathIcon aria-hidden="true" />Sans engagement, résiliable en ligne</li>
      <li><EnvelopeIcon aria-hidden="true" />Facture envoyée par e‑mail</li>
      <li v-if="noteGoogle"><StarIcon aria-hidden="true" class="vp-trust__star" />Noté {{ noteGoogle.valeur }} sur Google</li>
    </ul>
  </div>
</template>

<script setup>
import { ArrowPathIcon, EnvelopeIcon, LockClosedIcon } from '@heroicons/vue/24/outline'
import { StarIcon } from '@heroicons/vue/24/solid'
import PricingPlans from '@/components/home/PricingPlans.vue'
import VitrineOffres from '@/components/vitrine/VitrineOffres.vue'
import { vitrineFormules, vitrineStats } from '@/config/vitrineContent'

defineProps({
  // Les trois étapes (gratuit → compte → abonnement) au-dessus des formules (accueil).
  // La page Tarifs les remplace par son tableau comparatif.
  etapes: { type: Boolean, default: true },
  // Rangée des pass (paiement unique) sous les abonnements.
  passes: { type: Boolean, default: true },
  // Emplacement transmis au suivi des clics (data-cta-location).
  ctaLocation: { type: String, default: 'pricing' }
})

const emit = defineEmits(['loaded'])

// « 5/5 sur Google » : le même chiffre que l'accueil.
const noteGoogle = vitrineStats.find((stat) => /google/i.test(stat.libelle))
</script>

<style scoped>
/* ---------- Étapes : gratuit → compte → abonnement ---------- */

.vp-ladder {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 14px;
  max-width: 960px;
  margin: 0 auto 48px;
  padding: 0;
  list-style: none;
}

.vp-ladder__step {
  position: relative;
  display: flex;
  gap: 14px;
  padding: 18px 20px;
  border: 1px solid var(--vt-line);
  border-radius: 14px;
  background: #fff;
}

.vp-ladder__step + .vp-ladder__step::before {
  content: '';
  position: absolute;
  top: 50%;
  left: -12px;
  width: 10px;
  height: 10px;
  border-top: 2px solid var(--vt-line-strong);
  border-right: 2px solid var(--vt-line-strong);
  transform: translate(-25%, -50%) rotate(45deg);
}

.vp-ladder__step--featured {
  border-color: var(--vt-navy);
  background: var(--vt-navy-50);
}

.vp-ladder__index {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 28px;
  height: 28px;
  flex-shrink: 0;
  border-radius: 50%;
  background: var(--vt-navy-50);
  font-size: 13px;
  font-weight: 700;
  color: var(--vt-navy);
}

.vp-ladder__step--featured .vp-ladder__index {
  background: var(--vt-navy);
  color: #fff;
}

.vp-ladder__body {
  display: flex;
  flex-direction: column;
  gap: 4px;
  min-width: 0;
}

.vp-ladder__head {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  gap: 4px 10px;
  font-size: 15px;
  color: var(--vt-ink);
}

.vp-ladder__price {
  font-size: 13px;
  font-weight: 700;
  color: var(--vt-green-700);
}

.vp-ladder__text {
  font-size: 14px;
  line-height: 1.5;
  color: var(--vt-muted);
}

/* ---------- Bloc de paiement : sans fond ni marges propres ---------- */

.vp-plans :deep(.pricing-plans-section) {
  padding: 0;
  background: transparent;
}

.vp-plans :deep(.level-modal-overlay) {
  z-index: 12600;
}

/* Choix de la classe avant le paiement : aux couleurs de la vitrine. */
.vp-plans :deep(.level-modal) {
  border-radius: var(--vt-radius);
  font-family: var(--vt-font);
  color: var(--vt-ink);
}

.vp-plans :deep(.modal-eyebrow) {
  font-weight: 700;
  letter-spacing: 0.1em;
  color: var(--vt-green-700);
}

.vp-plans :deep(.modal-header h3) {
  font-family: var(--vt-font);
  letter-spacing: -0.02em;
  color: var(--vt-ink);
}

.vp-plans :deep(.modal-subtitle),
.vp-plans :deep(.modal-hint) {
  color: var(--vt-muted);
}

.vp-plans :deep(.modal-select-wrapper select) {
  border-color: var(--vt-line-strong);
  background: #fff;
  font-family: var(--vt-font);
  font-weight: 600;
  color: var(--vt-ink);
}

.vp-plans :deep(.modal-select-wrapper select:focus) {
  border-color: var(--vt-navy);
  box-shadow: 0 0 0 3px var(--vt-navy-100);
}

.vp-plans :deep(.modal-selection) {
  background: var(--vt-green-50);
  color: var(--vt-green-700);
}

.vp-plans :deep(.modal-signup-hint) {
  border: 0;
  background: var(--vt-bg-soft);
  font-size: 14px;
  color: var(--vt-ink-soft);
}

.vp-plans :deep(.modal-btn) {
  font-family: var(--vt-font);
}

.vp-plans :deep(.modal-btn.primary) {
  background: var(--vt-navy);
}

.vp-plans :deep(.modal-btn.primary:disabled) {
  opacity: 0.45;
  cursor: not-allowed;
}

.vp-plans :deep(.modal-btn.secondary) {
  border: 1px solid var(--vt-line-strong);
  background: #fff;
  color: var(--vt-ink-soft);
}

.vp-plans :deep(.spinner) {
  border-top-color: var(--vt-navy);
}

/* ---------- Confiance ---------- */

.vp-trust {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 10px 30px;
  margin: 32px 0 0;
  padding: 0;
  list-style: none;
  font-size: 14px;
  font-weight: 600;
  color: var(--vt-ink-soft);
}

.vp-trust li {
  display: inline-flex;
  align-items: center;
  gap: 8px;
}

.vp-trust svg {
  width: 18px;
  height: 18px;
  flex-shrink: 0;
  stroke-width: 2;
  color: var(--vt-green-700);
}

.vp-trust .vp-trust__star {
  color: #f5b301;
}

@media (max-width: 640px) {
  .vp-ladder {
    grid-template-columns: 1fr;
    gap: 22px;
    margin-bottom: 36px;
  }

  .vp-ladder__step + .vp-ladder__step::before {
    top: -14px;
    left: 50%;
    transform: translate(-50%, -25%) rotate(135deg);
  }

  .vp-trust {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 14px 16px;
    margin-top: 26px;
    font-size: 13px;
    line-height: 1.35;
  }

  .vp-trust li {
    align-items: flex-start;
  }
}
</style>
