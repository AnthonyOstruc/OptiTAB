<template>
  <MainLayout header-variant="landing" footer-variant="landing">
    <div class="lpc">
      <div class="lpc__shell">
        <p class="lpc__kicker">OptiTAB — Cours particuliers</p>

        <div v-if="etat === 'chargement'" class="lpc__card" aria-busy="true">
          <div class="lpc-skel" style="height: 32px; width: 70%"></div>
          <div class="lpc-skel" style="height: 120px; margin-top: 18px"></div>
        </div>

        <div v-else-if="etat === 'introuvable'" class="lpc__card lpc__card--centre">
          <h1>Lien introuvable</h1>
          <p class="lpc__texte">Ce lien de paiement n’existe pas ou n’est plus valable. Vérifiez qu’il a été copié en entier, ou écrivez-nous.</p>
          <a :href="whatsappUrl" target="_blank" rel="noopener" class="lpc__btn lpc__btn--ghost">Nous écrire sur WhatsApp</a>
        </div>

        <template v-else-if="cours">
          <h1 class="lpc__titre">Régler le cours de {{ cours.eleve }}</h1>

          <p v-if="annule && cours.statut === 'a_regler'" class="lpc__notice" role="status">
            Paiement annulé : aucun montant n’a été débité. Vous pouvez réessayer ci-dessous.
          </p>

          <div class="lpc__card">
            <dl class="lpc-recap">
              <div><dt>Date</dt><dd>{{ capitaliser(cours.jour) }}</dd></div>
              <div><dt>Horaire</dt><dd>{{ cours.heure_fr }} · {{ cours.duree_fr }}</dd></div>
              <div><dt>Format</dt><dd>{{ cours.format_fr }}</dd></div>
            </dl>

            <div v-if="lignesBilan.length" class="lpc-bilan">
              <p class="lpc-bilan__titre">Bilan du cours</p>
              <p v-for="(ligne, i) in lignesBilan" :key="i">{{ ligne }}</p>
            </div>

            <div class="lpc-total">
              <span>Montant</span>
              <strong>{{ euros(cours.montant) }}</strong>
            </div>

            <template v-if="cours.statut === 'a_regler'">
              <p v-if="erreur" class="lpc__erreur" role="alert">{{ erreur }}</p>
              <button type="button" class="lpc__btn" :disabled="envoi" @click="payer">
                {{ envoi ? 'Ouverture du paiement…' : `Payer ${euros(cours.montant)}` }}
              </button>
              <p class="lpc__secure">
                <LockClosedIcon aria-hidden="true" />
                Paiement sécurisé par Stripe. Un reçu vous est envoyé par e-mail.
              </p>
            </template>

            <p v-else-if="cours.statut === 'paye'" class="lpc-etat lpc-etat--ok">
              <CheckCircleIcon aria-hidden="true" />
              Ce cours est réglé. Merci !
            </p>
            <p v-else class="lpc-etat">
              {{ cours.statut === 'annule' ? 'Ce cours a été annulé : il n’y a rien à régler.' : 'Ce cours a été remboursé.' }}
            </p>
          </div>
        </template>
      </div>
    </div>
  </MainLayout>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import { CheckCircleIcon, LockClosedIcon } from '@heroicons/vue/24/outline'
import MainLayout from '@/components/layout/MainLayout.vue'
import { getCoursAPayer, payerCours } from '@/api/coursParticuliers'
import { euros } from '@/utils/coursParticuliers'
import { buildWhatsappUrl } from '@/config/bioLandingContent'

const route = useRoute()
const code = String(route.params.code || '')
const annule = route.query.annule === '1'

const etat = ref('chargement')
const cours = ref(null)
const envoi = ref(false)
const erreur = ref('')

const lignesBilan = computed(() => (cours.value?.bilan || '').split('\n').map((l) => l.trim()).filter(Boolean))
const whatsappUrl = buildWhatsappUrl('Bonjour, mon lien de paiement de cours ne fonctionne pas.')
const capitaliser = (t) => t.charAt(0).toUpperCase() + t.slice(1)

async function payer() {
  envoi.value = true
  erreur.value = ''
  try {
    const { data } = await payerCours(code)
    if (data?.url) {
      // Redirection vers Stripe : aucune donnée bancaire ne passe par OptiTAB.
      window.location.href = data.url
      return
    }
    erreur.value = 'Le paiement n’a pas pu être ouvert. Réessayez.'
  } catch (e) {
    if (!e?.response) erreur.value = 'Connexion au serveur impossible. Vérifiez votre connexion internet et réessayez.'
    else if (e.response.status === 429) erreur.value = 'Trop de tentatives depuis cet appareil. Patientez quelques minutes avant de réessayer.'
    else erreur.value = e.response.data?.error || 'Le paiement n’a pas pu être initialisé. Réessayez dans un instant.'
  }
  envoi.value = false
}

onMounted(async () => {
  try {
    const { data } = await getCoursAPayer(code)
    cours.value = data.cours
    etat.value = 'pret'
  } catch {
    etat.value = 'introuvable'
  }
})
</script>

<style scoped>
.lpc {
  min-height: 100%;
  background: linear-gradient(180deg, #f8fbff 0%, #ffffff 45%, #f6f8ff 100%);
}

.lpc__shell {
  max-width: 560px;
  margin: 0 auto;
  padding: 30px 16px 72px;
}

.lpc__kicker {
  margin: 0;
  font-size: 0.82rem;
  font-weight: 800;
  letter-spacing: 0.02em;
  color: #2a38b7;
}

.lpc__titre,
.lpc__card h1 {
  margin: 10px 0 20px;
  font-size: clamp(1.5rem, 5vw, 2rem);
  line-height: 1.2;
  color: #0f172a;
}

.lpc__notice {
  margin: 0 0 16px;
  padding: 12px 14px;
  border: 1px solid #cfe0ff;
  border-radius: 12px;
  background: #f1f5ff;
  font-size: 0.92rem;
  line-height: 1.5;
  color: #1e3a8a;
}

.lpc__card {
  padding: 22px 20px;
  border: 1px solid #cfe0ff;
  border-radius: 16px;
  background: #fff;
  box-shadow: 0 10px 26px rgba(30, 58, 138, 0.07);
}

.lpc__card--centre {
  text-align: center;
}

.lpc__texte {
  margin: 0 0 18px;
  line-height: 1.6;
  color: #475569;
}

.lpc-recap {
  margin: 0;
}

.lpc-recap > div {
  display: flex;
  justify-content: space-between;
  gap: 16px;
  padding: 11px 0;
  border-bottom: 1px solid #eef2f7;
}

.lpc-recap > div:first-child {
  padding-top: 0;
}

.lpc-recap dt {
  font-size: 0.92rem;
  color: #64748b;
}

.lpc-recap dd {
  margin: 0;
  font-size: 0.95rem;
  font-weight: 700;
  color: #0f172a;
  text-align: right;
}

.lpc-bilan {
  margin-top: 16px;
  padding: 14px 16px;
  border-left: 3px solid #1b3c8e;
  border-radius: 10px;
  background: #f1f4fb;
}

.lpc-bilan p {
  margin: 0 0 6px;
  font-size: 0.95rem;
  line-height: 1.55;
  color: #1e293b;
}

.lpc-bilan p:last-child {
  margin-bottom: 0;
}

.lpc-bilan .lpc-bilan__titre {
  margin-bottom: 8px;
  font-size: 0.75rem;
  font-weight: 800;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: #1b3c8e;
}

.lpc-total {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  margin: 18px 0 16px;
}

.lpc-total span {
  font-weight: 700;
  color: #334155;
}

.lpc-total strong {
  font-size: 1.9rem;
  font-weight: 800;
  color: #0f172a;
}

.lpc__btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 100%;
  min-height: 54px;
  border: 0;
  border-radius: 14px;
  background: linear-gradient(180deg, #3247d6 0%, #2a38b7 100%);
  box-shadow: 0 10px 22px rgba(42, 56, 183, 0.25);
  font-family: inherit;
  font-size: 1.05rem;
  font-weight: 800;
  color: #fff;
  text-decoration: none;
  cursor: pointer;
}

.lpc__btn:disabled {
  opacity: 0.6;
  cursor: wait;
}

.lpc__btn--ghost {
  width: auto;
  padding: 0 20px;
  border: 1px solid #cfe0ff;
  background: #fff;
  box-shadow: none;
  font-size: 0.95rem;
  color: #2a38b7;
}

.lpc__secure {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  margin: 12px 0 0;
  font-size: 0.82rem;
  color: #64748b;
}

.lpc__secure svg {
  width: 15px;
  height: 15px;
  color: #3b8544;
}

.lpc__erreur {
  margin: 0 0 12px;
  padding: 10px 12px;
  border-radius: 10px;
  background: #fef2f2;
  font-size: 0.9rem;
  font-weight: 600;
  color: #b91c1c;
}

.lpc-etat {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  margin: 0;
  padding: 14px;
  border-radius: 12px;
  background: #f1f5f9;
  font-weight: 700;
  color: #334155;
}

.lpc-etat--ok {
  background: #eaf4ea;
  color: #2f6d37;
}

.lpc-etat svg {
  width: 22px;
  height: 22px;
}

.lpc-skel {
  border-radius: 10px;
  background: linear-gradient(90deg, #eef1f6 0%, #f6f8fb 50%, #eef1f6 100%);
  background-size: 200% 100%;
  animation: lpc-shimmer 1.4s ease infinite;
}

@keyframes lpc-shimmer {
  to {
    background-position: -200% 0;
  }
}
</style>
