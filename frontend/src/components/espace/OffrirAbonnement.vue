<template>
  <div class="oa">
    <LockClosedIcon class="oa__icon" aria-hidden="true" />
    <p class="oa__text">
      <strong>{{ enfant.first_name }} n’a pas encore d’abonnement</strong>
      <span>Seuls les contenus gratuits lui sont ouverts. Offrez-lui tous les cours, fiches et exercices corrigés de sa classe. Vous payez, la facture est à votre nom.</span>
    </p>
    <router-link :to="{ path: '/billing', query: { pour: String(enfant.id) }, hash: '#plans' }" class="es-btn es-btn--green oa__btn" data-cta-name="offrir-abonnement" data-cta-location="espace_parent">
      <GiftIcon aria-hidden="true" />
      Offrir l’abonnement
    </router-link>
  </div>
</template>

<script setup>
import { GiftIcon, LockClosedIcon } from '@heroicons/vue/24/outline'

// Bandeau de l'espace parent : l'élève suivi n'a pas d'accès payant.
// Le bouton mène aux formules, avec l'élève et sa classe déjà choisis.
defineProps({
  enfant: { type: Object, required: true }
})
</script>

<style scoped>
.oa {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 14px 16px;
  border: 1px solid #f3d9b1;
  border-radius: 14px;
  background: var(--es-orange-50);
}

.oa__icon {
  width: 24px;
  height: 24px;
  flex-shrink: 0;
  color: var(--es-orange-700);
}

.oa__text {
  display: flex;
  flex: 1;
  flex-direction: column;
  gap: 2px;
  min-width: 0;
  margin: 0 !important;
}

.oa__text strong {
  font-size: 15px;
  color: var(--es-ink);
}

.oa__text span {
  font-size: 14px;
  line-height: 1.45;
  color: var(--es-ink-soft);
}

.oa__btn {
  flex-shrink: 0;
}

@media (max-width: 760px) {
  .oa {
    flex-wrap: wrap;
  }

  .oa__btn {
    flex-basis: 100%;
    justify-content: center;
  }
}
</style>
