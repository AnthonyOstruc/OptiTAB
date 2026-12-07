<template>
  <div class="vo">
    <!-- Chargement : des cartes vides de la même taille, pour que la page ne saute pas. -->
    <div v-if="chargement" class="vo-grille vo-grille--4" aria-busy="true">
      <p class="vt-sr-only">Chargement des formules…</p>
      <div v-for="n in 4" :key="n" class="vo-carte vo-carte--attente" aria-hidden="true">
        <span class="vo-attente vo-attente--titre"></span>
        <span class="vo-attente vo-attente--texte"></span>
        <span class="vo-attente vo-attente--prix"></span>
        <span class="vo-attente vo-attente--bouton"></span>
      </div>
    </div>

    <div v-else-if="erreur" class="vo-erreur" role="alert">
      <p>Les tarifs sont momentanément indisponibles.</p>
      <button type="button" class="vt-btn vt-btn--ghost vt-btn--sm" @click="charger">Réessayer</button>
    </div>

    <template v-else>
      <!-- Abonnements : du moins cher au plus complet, la formule recommandée en évidence. -->
      <!-- Sur téléphone : carrousel à glisser (la carte voisine dépasse au bord). -->
      <ul
        ref="liste"
        :class="['vo-grille', `vo-grille--${Math.min(Math.max(abonnements.length, 1), 4)}`]"
        @scroll.passive="suivreDefilement"
      >
        <li
          v-for="carte in abonnements"
          :key="carte.cle + carte.priceId"
          :class="['vo-carte', { 'vo-carte--reco': carte.recommandee }]"
        >
          <p v-if="carte.recommandee" class="vo-badge">Recommandé</p>
          <h3 class="vo-carte__titre">{{ carte.titre }}</h3>
          <p class="vo-carte__pour">{{ carte.pourQui }}</p>

          <p class="vo-prix">
            <span class="vo-prix__montant">{{ prixFr(carte.prix) }}</span>
            <span v-if="carte.suffixe" class="vo-prix__periode">{{ carte.suffixe }}</span>
          </p>
          <p class="vo-complement">{{ carte.complement }}</p>

          <button
            type="button"
            :class="['vt-btn', 'vt-btn--block', 'vo-bouton', carte.recommandee ? 'vt-btn--primary' : 'vt-btn--ghost']"
            data-cta-name="subscribe"
            :data-cta-location="ctaLocation"
            :aria-label="`S’abonner : formule ${carte.titre}, ${prixFr(carte.prix)} ${carte.suffixe}`"
            :disabled="submitting || !carte.priceId"
            @click="choisir(carte)"
          >
            {{ submitting ? 'Redirection…' : 'S’abonner' }}
          </button>

          <div class="vo-contenu">
            <p v-if="carte.inclut" class="vo-contenu__inclut">{{ carte.inclut }}</p>
            <ul class="vo-points">
              <li v-for="point in carte.points" :key="point">
                <CheckIcon aria-hidden="true" />
                {{ point }}
              </li>
            </ul>
          </div>
        </li>
      </ul>

      <!-- Points de position du carrousel (téléphone seulement). -->
      <div v-if="abonnements.length > 1" class="vo-points-nav" role="group" aria-label="Choisir une formule">
        <button
          v-for="(carte, index) in abonnements"
          :key="'point-' + carte.cle + carte.priceId"
          type="button"
          :class="['vo-point', { 'vo-point--actif': index === carteVisible }]"
          :aria-label="`Voir la formule ${carte.titre}`"
          :aria-current="index === carteVisible ? 'true' : undefined"
          @click="allerA(index)"
        ></button>
      </div>

      <!-- Pass : paiement unique, même accès, sans renouvellement. -->
      <div v-if="passes && lesPass.length" class="vo-pass">
        <div class="vo-pass__intro">
          <h3 class="vo-pass__titre">Tu préfères payer une seule fois&nbsp;?</h3>
          <p class="vo-pass__texte">Un pass ouvre le même accès, sans abonnement ni renouvellement.</p>
        </div>
        <ul class="vo-pass__liste">
          <li v-for="carte in lesPass" :key="carte.cle + carte.priceId" class="vo-pass__item">
            <div class="vo-pass__nom">
              <h4>{{ carte.titre }}</h4>
              <p>{{ carte.pourQui }}</p>
            </div>
            <p class="vo-pass__prix">
              <strong>{{ prixFr(carte.prix) }}</strong>
              <span v-if="carte.complement">{{ carte.complement }}</span>
            </p>
            <button
              type="button"
              class="vt-btn vt-btn--ghost vt-btn--sm vo-pass__bouton"
              data-cta-name="subscribe"
              :data-cta-location="ctaLocation"
              :aria-label="`Acheter le ${carte.titre}, ${prixFr(carte.prix)}`"
              :disabled="submitting || !carte.priceId"
              @click="choisir(carte)"
            >
              Acheter le pass
            </button>
          </li>
        </ul>
      </div>
    </template>
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { CheckIcon } from '@heroicons/vue/24/outline'
import { useCarrousel } from '@/composables/useCarrousel'
import { getPlans } from '@/api/subscriptions'
import { vitrineOffres } from '@/config/vitrineContent'

defineProps({
  submitting: { type: Boolean, default: false },
  ctaLocation: { type: String, default: 'pricing' },
  // Rangée « Tu préfères payer une seule fois ? » sous les abonnements.
  passes: { type: Boolean, default: true }
})

const emit = defineEmits(['choisir', 'loaded'])

const formules = ref([])
const chargement = ref(true)
const erreur = ref(false)

// « 7,99 € », « 39 € », « 0,26 € » (espace insécable avant l'euro).
const prixFr = (valeur) => {
  const n = Number(valeur || 0)
  const entier = Math.abs(n - Math.round(n)) < 0.005
  return `${n.toLocaleString('fr-FR', { minimumFractionDigits: entier ? 0 : 2, maximumFractionDigits: entier ? 0 : 2 })} €`
}

const PERIODES = { mensuel: 'monthly', monthly: 'monthly', hebdomadaire: 'weekly', weekly: 'weekly', annuel: 'yearly', yearly: 'yearly', daily: 'daily', journalier: 'daily' }
const SUFFIXES = { daily: '/ jour', weekly: '/ semaine', monthly: '/ mois', yearly: '/ an' }

const periodeDe = (plan) => PERIODES[String(plan?.billing_period || '').toLowerCase()] || String(plan?.billing_period || '').toLowerCase()
const estPass = (plan) => String(plan?.mode || plan?.plan_mode || '').toLowerCase() === 'one_time' || Number(plan?.access_days) > 0

// Avantages saisis dans l'administration (formule absente de la configuration).
const avantagesDe = (plan) => (Array.isArray(plan?.features) ? plan.features : [])
  .map((texte) => String(texte || '').trim())
  .filter(Boolean)
  .map((texte) => texte.charAt(0).toUpperCase() + texte.slice(1))

const vers = (plan) => {
  const pass = estPass(plan)
  const periode = periodeDe(plan)
  const cle = `${pass ? 'one_time' : 'subscription'}:${periode}:${plan.plan_type || ''}`
  const texte = vitrineOffres.textes[cle] || {}
  const prix = Number(plan.price || 0)
  // Pass : rien à ajouter sous le prix (« sans renouvellement » est dit une fois, en tête des pass).
  let complement = pass ? '' : 'Sans engagement'
  if (texte.parJour) complement = `Soit environ ${prixFr((prix * 12) / 365)} par jour`
  if (texte.parMois) complement = `Soit ${prixFr(prix / 12)} par mois`
  return {
    cle,
    type: pass ? 'pass' : 'abonnement',
    periode,
    titre: plan.name,
    prix,
    suffixe: pass ? '' : SUFFIXES[periode] || '',
    pourQui: texte.pourQui || '',
    inclut: texte.inclut || '',
    points: texte.points || avantagesDe(plan),
    complement,
    priceId: plan.stripe_price_id,
    recommandee: !pass && cle === vitrineOffres.recommandee
  }
}

const parPrix = (a, b) => a.prix - b.prix
const cartes = computed(() => formules.value.map(vers))
const abonnements = computed(() => cartes.value.filter((c) => c.type === 'abonnement').sort(parPrix))
const lesPass = computed(() => cartes.value.filter((c) => c.type === 'pass').sort(parPrix))

const choisir = (carte) => emit('choisir', { priceId: carte.priceId, title: carte.titre })

// Carrousel du téléphone, ouvert sur la formule recommandée.
const { liste, carteVisible, suivreDefilement, allerA, ouvrirSur } = useCarrousel()
const ouvrirSurRecommandee = () => ouvrirSur(abonnements.value.findIndex((c) => c.recommandee))

const charger = async () => {
  chargement.value = true
  erreur.value = false
  try {
    const { data } = await getPlans()
    const liste = Array.isArray(data?.plans) ? data.plans : Array.isArray(data) ? data : null
    if (!liste) throw new Error('Catalogue des offres invalide')
    formules.value = liste
    emit('loaded', [...abonnements.value, ...lesPass.value])
  } catch (e) {
    erreur.value = true
    console.error('Erreur chargement des formules :', e)
  } finally {
    chargement.value = false
  }
  if (!erreur.value) ouvrirSurRecommandee()
}

onMounted(charger)
</script>

<style scoped>
/* ---------- Grille des abonnements ---------- */

.vo-grille {
  display: grid;
  gap: 18px;
  margin: 0;
  padding: 14px 0 0; /* place pour le badge « Recommandé » */
  list-style: none;
}

.vo-grille--1 {
  grid-template-columns: minmax(0, 380px);
  justify-content: center;
}

.vo-grille--2 {
  grid-template-columns: repeat(2, minmax(0, 1fr));
  max-width: 780px;
  margin: 0 auto;
}

.vo-grille--3 {
  grid-template-columns: repeat(3, minmax(0, 1fr));
  max-width: 1040px;
  margin: 0 auto;
}

.vo-grille--4 {
  grid-template-columns: repeat(4, minmax(0, 1fr));
}

.vo-carte {
  position: relative;
  display: flex;
  flex-direction: column;
  min-width: 0;
  padding: 30px 24px 26px;
  border: 1px solid var(--vt-line);
  border-radius: var(--vt-radius);
  background: #fff;
  box-shadow: var(--vt-shadow);
}

.vo-carte--reco {
  border: 2px solid var(--vt-navy);
  padding: 29px 23px 25px;
  box-shadow: 0 2px 6px rgba(16, 32, 79, 0.06), 0 24px 56px rgba(27, 60, 142, 0.16);
}

.vo-badge {
  position: absolute;
  top: 0;
  left: 50%;
  margin: 0;
  padding: 6px 14px;
  border-radius: 999px;
  background: var(--vt-navy);
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  white-space: nowrap;
  color: #fff;
  transform: translate(-50%, -50%);
}

.vo-carte__titre {
  margin: 0;
  font-size: 20px;
  font-weight: 700;
  letter-spacing: -0.01em;
  color: var(--vt-ink);
}

.vo-carte__pour {
  min-height: 2.9em; /* deux lignes : les prix restent alignés d'une carte à l'autre */
  margin: 6px 0 0;
  font-size: 14px;
  line-height: 1.45;
  color: var(--vt-muted);
}

.vo-prix {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  gap: 4px 8px;
  margin: 18px 0 0;
}

.vo-prix__montant {
  font-size: 40px;
  font-weight: 800;
  line-height: 1;
  letter-spacing: -0.035em;
  white-space: nowrap;
  color: var(--vt-ink);
}

.vo-prix__periode {
  font-size: 15px;
  font-weight: 600;
  color: var(--vt-muted);
}

.vo-complement {
  min-height: 1.45em;
  margin: 10px 0 0;
  font-size: 13.5px;
  font-weight: 600;
  line-height: 1.45;
  color: var(--vt-green-700);
}

.vo-bouton {
  margin-top: 22px;
  min-height: 48px;
}

.vo-bouton:disabled,
.vo-pass__bouton:disabled {
  opacity: 0.55;
  cursor: wait;
  transform: none;
}

.vo-contenu {
  margin-top: 24px;
  padding-top: 22px;
  border-top: 1px solid var(--vt-line);
}

.vo-contenu__inclut {
  margin: 0 0 12px;
  font-size: 14px;
  font-weight: 700;
  color: var(--vt-ink);
}

.vo-points {
  display: flex;
  flex-direction: column;
  gap: 11px;
  margin: 0;
  padding: 0;
  list-style: none;
}

.vo-points li {
  display: flex;
  gap: 10px;
  font-size: 14.5px;
  line-height: 1.45;
  color: var(--vt-ink-soft);
}

.vo-points svg {
  width: 18px;
  height: 18px;
  flex-shrink: 0;
  margin-top: 1px;
  stroke-width: 2.6;
  color: var(--vt-green-700);
}

/* ---------- Attente et erreur ---------- */

.vo-carte--attente {
  min-height: 420px;
  gap: 14px;
}

.vo-attente {
  display: block;
  border-radius: 8px;
  background: linear-gradient(90deg, #eef1f7 0%, #f6f8fc 50%, #eef1f7 100%);
  background-size: 200% 100%;
  animation: vo-lueur 1.4s ease-in-out infinite;
}

.vo-attente--titre { width: 55%; height: 22px; }
.vo-attente--texte { width: 85%; height: 14px; }
.vo-attente--prix { width: 45%; height: 40px; margin-top: 12px; }
.vo-attente--bouton { width: 100%; height: 48px; margin-top: 18px; }

@keyframes vo-lueur {
  to { background-position: -200% 0; }
}

@media (prefers-reduced-motion: reduce) {
  .vo-attente { animation: none; }
}

.vo-erreur {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 14px;
  padding: 40px 0;
  text-align: center;
  color: var(--vt-muted);
}

.vo-erreur p {
  margin: 0;
}

/* ---------- Pass ---------- */

.vo-pass {
  display: grid;
  grid-template-columns: minmax(0, 0.9fr) minmax(0, 2fr);
  gap: 28px 40px;
  align-items: center;
  margin-top: 28px;
  padding: 28px 32px;
  border: 1px solid var(--vt-line);
  border-radius: var(--vt-radius);
  background: #fff;
}

.vo-pass__titre {
  margin: 0;
  font-size: 19px;
  font-weight: 700;
  line-height: 1.3;
  color: var(--vt-ink);
}

.vo-pass__texte {
  margin: 8px 0 0;
  font-size: 14.5px;
  line-height: 1.55;
  color: var(--vt-muted);
}

.vo-pass__liste {
  display: flex;
  flex-direction: column;
  margin: 0;
  padding: 0;
  list-style: none;
}

.vo-pass__item {
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto auto;
  gap: 8px 24px;
  align-items: center;
  padding: 16px 0;
}

.vo-pass__item + .vo-pass__item {
  border-top: 1px solid var(--vt-line);
}

.vo-pass__item:first-child {
  padding-top: 0;
}

.vo-pass__item:last-child {
  padding-bottom: 0;
}

.vo-pass__nom h4 {
  margin: 0;
  font-size: 16px;
  font-weight: 700;
  color: var(--vt-ink);
}

.vo-pass__nom p {
  margin: 3px 0 0;
  font-size: 14px;
  line-height: 1.45;
  color: var(--vt-muted);
}

.vo-pass__prix {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  margin: 0;
  text-align: right;
}

.vo-pass__prix strong {
  font-size: 22px;
  font-weight: 800;
  letter-spacing: -0.02em;
  white-space: nowrap;
  color: var(--vt-ink);
}

.vo-pass__prix span {
  font-size: 12.5px;
  font-weight: 600;
  white-space: nowrap;
  color: var(--vt-muted);
}

.vo-pass__bouton {
  min-width: 156px;
}

/* ---------- Écrans moyens : deux colonnes ---------- */

@media (max-width: 1100px) {
  .vo-grille--3,
  .vo-grille--4 {
    grid-template-columns: repeat(2, minmax(0, 1fr));
    max-width: 780px;
    margin: 0 auto;
    row-gap: 30px;
  }

  .vo-pass {
    grid-template-columns: minmax(0, 1fr);
    max-width: 780px;
    margin-left: auto;
    margin-right: auto;
  }
}

.vo-points-nav {
  display: none;
}

/* ---------- Téléphone : carrousel à glisser, cartes resserrées ---------- */

@media (max-width: 640px) {
  .vo-grille--2,
  .vo-grille--3,
  .vo-grille--4 {
    display: flex;
    gap: 12px;
    max-width: none;
    /* La liste va d'un bord à l'autre de l'écran ; la première et la dernière
       carte gardent la marge de la page. */
    margin: 0 calc(50% - 50vw);
    padding: 14px calc(50vw - 50%) 22px;
    overflow-x: auto;
    overscroll-behavior-x: contain;
    scroll-snap-type: x mandatory;
    scroll-padding: 0 calc(50vw - 50%);
    scrollbar-width: none;
    -webkit-overflow-scrolling: touch;
  }

  .vo-grille--2::-webkit-scrollbar,
  .vo-grille--3::-webkit-scrollbar,
  .vo-grille--4::-webkit-scrollbar {
    display: none;
  }

  /* La carte voisine dépasse d'environ 12 % : on voit qu'on peut glisser. */
  .vo-grille--2 > .vo-carte,
  .vo-grille--3 > .vo-carte,
  .vo-grille--4 > .vo-carte {
    flex: 0 0 min(84%, 340px);
    scroll-snap-align: center;
    scroll-snap-stop: always;
  }

  .vo-points-nav {
    display: flex;
    justify-content: center;
    gap: 4px;
    margin-top: 2px;
  }

  .vo-point {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 28px;
    height: 28px;
    padding: 0;
    border: 0;
    background: transparent;
    cursor: pointer;
  }

  .vo-point::before {
    content: '';
    width: 8px;
    height: 8px;
    border-radius: 999px;
    background: var(--vt-line-strong);
    transition: width 0.2s ease, background-color 0.2s ease;
  }

  .vo-point--actif::before {
    width: 22px;
    background: var(--vt-navy);
  }

  .vo-point:focus-visible {
    outline: 2px solid var(--vt-navy);
    outline-offset: 2px;
    border-radius: 999px;
  }

  .vo-carte {
    padding: 24px 20px 22px;
  }

  .vo-carte--reco {
    padding: 23px 19px 21px;
  }

  .vo-carte__titre {
    font-size: 19px;
  }

  .vo-carte__pour {
    min-height: 0;
    margin-top: 4px;
  }

  .vo-prix {
    margin-top: 12px;
  }

  .vo-prix__montant {
    font-size: 34px;
  }

  .vo-complement {
    min-height: 0;
    margin-top: 6px;
  }

  .vo-bouton {
    margin-top: 16px;
  }

  .vo-contenu {
    margin-top: 18px;
    padding-top: 16px;
  }

  .vo-points {
    gap: 8px;
  }

  .vo-points li {
    font-size: 14px;
  }

  .vo-carte--attente {
    min-height: 300px;
  }

  .vo-pass {
    padding: 22px 20px;
    gap: 16px;
  }

  .vo-pass__titre {
    font-size: 18px;
  }

  .vo-pass__item {
    grid-template-columns: minmax(0, 1fr) auto;
    gap: 12px 16px;
    align-items: start;
  }

  .vo-pass__bouton {
    grid-column: 1 / -1;
    width: 100%;
  }
}
</style>
