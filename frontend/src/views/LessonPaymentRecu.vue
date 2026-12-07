<template>
  <MainLayout header-variant="landing" footer-variant="landing">
    <div class="lpr">
      <div class="lpr__shell">
        <p class="lpr__kicker">OptiTAB — Cours particuliers</p>

        <div v-if="etat === 'chargement'" class="lpr__card" aria-busy="true">
          <div class="lpr-skel" style="height: 40px; width: 60%"></div>
          <div class="lpr-skel" style="height: 96px; margin-top: 20px"></div>
          <div class="lpr-skel" style="height: 160px; margin-top: 20px"></div>
        </div>

        <div v-else-if="etat === 'introuvable'" class="lpr__card lpr__card--centre">
          <h1>Reçu introuvable</h1>
          <p class="lpr__texte">Ce lien de reçu n’existe pas ou n’est plus valable. Vérifiez qu’il a été copié en entier, ou écrivez-nous.</p>
          <a :href="whatsappUrl" target="_blank" rel="noopener" class="lpr__btn lpr__btn--ghost">Nous écrire sur WhatsApp</a>
        </div>

        <template v-else-if="recu">
          <div class="lpr__tete">
            <h1 class="lpr__titre">Votre reçu</h1>
            <a :href="urlRecuPdf(jeton)" class="lpr__btn">
              <ArrowDownTrayIcon aria-hidden="true" />
              Télécharger le reçu (PDF)
            </a>
          </div>

          <article class="rc" aria-label="Reçu de paiement">
            <header class="rc__haut">
              <img src="/logo-optitab.png" alt="OptiTAB" width="132" height="42" />
              <div class="rc__titre">
                <strong>Reçu de paiement</strong>
                <span>N° {{ recu.numero }}</span>
              </div>
            </header>

            <div class="rc__montant">
              <div>
                <span class="rc__lbl">Montant payé</span>
                <strong class="rc__somme">{{ recu.montant }}</strong>
              </div>
              <div>
                <span class="rc__lbl">Date du paiement</span>
                <span class="rc__date">{{ recu.paye_le }}</span>
              </div>
              <span class="rc__etat" :class="{ 'is-rembourse': recu.rembourse }">{{ recu.rembourse ? 'Remboursé' : 'Payé' }}</span>
            </div>

            <div class="rc__parties">
              <div>
                <span class="rc__lbl">Émis par</span>
                <p>
                  <strong><span class="marque">{{ legalInfo.marque }}</span></strong><br />
                  {{ editeur.raisonSociale }}<br />
                  <template v-for="(ligne, i) in adresse" :key="i">{{ ligne }}<br /></template>
                  SIREN {{ siren }}<br />
                  {{ legalInfo.email }}
                </p>
              </div>
              <div>
                <span class="rc__lbl">Payé par</span>
                <p>
                  <strong class="rc__mail">{{ recu.payeur || 'Adresse non communiquée' }}</strong>
                  <template v-if="recu.eleve"><br />Élève : {{ recu.eleve }}</template>
                  <template v-if="recu.professeur"><br />Professeur : {{ recu.professeur }}</template>
                </p>
              </div>
            </div>

            <div class="rc__detail">
              <div class="rc__entete"><span>Désignation</span><span>Montant</span></div>
              <div class="rc__ligne">
                <div>
                  <strong>{{ recu.designation }}</strong>
                  <p v-for="(ligne, i) in recu.details" :key="i">{{ ligne }}</p>
                </div>
                <strong>{{ recu.montant }}</strong>
              </div>
            </div>

            <div class="rc__total">
              <span>Total payé</span>
              <strong>{{ recu.montant }}</strong>
            </div>
            <p class="rc__tva">{{ editeur.tva }}</p>

            <div class="rc__moyen">
              <span class="rc__lbl">Moyen de paiement</span>
              <p>{{ recu.moyen }} · paiement en ligne sécurisé par Stripe</p>
              <p v-if="recu.reference" class="rc__ref">Référence de la transaction : {{ recu.reference }}</p>
            </div>

            <p v-if="recu.rembourse" class="rc__note">Ce paiement a été remboursé en totalité.</p>
          </article>

          <p class="lpr__aide">
            Une question sur ce paiement ? Écrivez-nous à
            <a :href="`mailto:${legalInfo.email}`">{{ legalInfo.email }}</a>.
          </p>
        </template>
      </div>
    </div>
  </MainLayout>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import { ArrowDownTrayIcon } from '@heroicons/vue/24/outline'
import MainLayout from '@/components/layout/MainLayout.vue'
import { getRecuVersement, urlRecuPdf } from '@/api/lessonPayment'
import { buildWhatsappUrl } from '@/config/bioLandingContent'
import { legalInfo } from '@/config/legalInfo'

// Page publique du reçu (lien du courriel de confirmation). Mêmes informations
// que le PDF, calculées par le serveur ; l'émetteur vient des pages légales.
const route = useRoute()
const jeton = String(route.params.jeton || '')

const etat = ref('chargement')
const recu = ref(null)

const editeur = legalInfo.editeur
const adresse = editeur.adresse.split(/,\s*(.+)/).filter(Boolean)
const siren = editeur.siren.split(' (')[0]
const whatsappUrl = buildWhatsappUrl('Bonjour, mon lien de reçu ne fonctionne pas.')

onMounted(async () => {
  try {
    const { data } = await getRecuVersement(jeton)
    recu.value = data.recu
    etat.value = 'pret'
  } catch {
    etat.value = 'introuvable'
  }
})
</script>

<style scoped>
.lpr {
  min-height: 100%;
  background: linear-gradient(180deg, #f8fbff 0%, #ffffff 45%, #f6f8ff 100%);
}

.lpr__shell {
  max-width: 760px;
  margin: 0 auto;
  padding: 30px 16px 72px;
}

.lpr__kicker {
  margin: 0;
  font-size: 0.82rem;
  font-weight: 800;
  letter-spacing: 0.02em;
  color: #2a38b7;
}

.lpr__tete {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 12px 16px;
  margin: 10px 0 20px;
}

.lpr__titre,
.lpr__card h1 {
  margin: 0;
  font-size: clamp(1.5rem, 5vw, 2rem);
  line-height: 1.2;
  color: #0f172a;
}

.lpr__card h1 {
  margin-bottom: 14px;
}

.lpr__card {
  margin-top: 14px;
  padding: 22px 20px;
  border: 1px solid #cfe0ff;
  border-radius: 16px;
  background: #fff;
  box-shadow: 0 10px 26px rgba(30, 58, 138, 0.07);
}

.lpr__card--centre {
  text-align: center;
}

.lpr__texte {
  margin: 0 0 18px;
  line-height: 1.6;
  color: #475569;
}

.lpr__btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  min-height: 48px;
  padding: 0 20px;
  border: 0;
  border-radius: 12px;
  background: #1b3c8e;
  box-shadow: 0 8px 18px rgba(27, 60, 142, 0.22);
  font-family: inherit;
  font-size: 0.98rem;
  font-weight: 700;
  color: #fff;
  text-decoration: none;
  white-space: nowrap;
}

.lpr__btn:hover {
  background: #122a66;
  color: #fff;
}

.lpr__btn svg {
  width: 19px;
  height: 19px;
}

.lpr__btn--ghost {
  border: 1px solid #cfe0ff;
  background: #fff;
  box-shadow: none;
  color: #2a38b7;
}

.lpr__btn--ghost:hover {
  background: #f4f8ff;
  color: #2a38b7;
}

.lpr__aide {
  margin: 18px 0 0;
  font-size: 0.9rem;
  text-align: center;
  color: #64748b;
}

.lpr__aide a {
  font-weight: 700;
  color: #1b3c8e;
}

/* ---------- Le reçu, comme sur le PDF ---------- */

.rc {
  padding: 30px 32px 28px;
  border: 1px solid #e3e7ef;
  border-top: 5px solid #1b3c8e;
  border-radius: 16px;
  background: #fff;
  box-shadow: 0 10px 26px rgba(30, 58, 138, 0.07);
  color: #172033;
}

.rc__haut {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  padding-bottom: 20px;
  border-bottom: 1px solid #e3e7ef;
}

.rc__haut img {
  width: 132px;
  height: auto;
}

.rc__titre {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 2px;
  text-align: right;
}

.rc__titre strong {
  font-size: 1.35rem;
  line-height: 1.2;
}

.rc__titre span {
  font-size: 0.88rem;
  color: #667085;
}

.rc__lbl {
  display: block;
  margin-bottom: 6px;
  font-size: 0.7rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #667085;
}

.rc__montant {
  display: grid;
  grid-template-columns: auto 1fr auto;
  align-items: center;
  gap: 12px 40px;
  margin-top: 22px;
  padding: 18px 22px;
  border-radius: 12px;
  background: #eef1f8;
}

.rc__somme {
  font-size: 1.9rem;
  font-weight: 800;
  line-height: 1.1;
  color: #1b3c8e;
}

.rc__date {
  font-weight: 700;
}

.rc__etat {
  padding: 6px 14px;
  border-radius: 999px;
  background: #3b8544;
  font-size: 0.75rem;
  font-weight: 800;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #fff;
}

.rc__etat.is-rembourse {
  background: #a8620f;
}

.rc__parties {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 20px 32px;
  margin-top: 26px;
}

.rc__parties p {
  margin: 0;
  font-size: 0.92rem;
  line-height: 1.6;
  color: #667085;
}

.rc__parties strong {
  color: #172033;
}

.rc__mail {
  overflow-wrap: anywhere;
}

.rc__detail {
  margin-top: 28px;
  border-bottom: 1px solid #e3e7ef;
}

.rc__entete {
  display: flex;
  justify-content: space-between;
  padding: 9px 14px;
  border-radius: 8px;
  background: #f5f7fb;
  font-size: 0.7rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #667085;
}

.rc__ligne {
  display: flex;
  justify-content: space-between;
  gap: 16px;
  padding: 16px 14px 18px;
}

.rc__ligne strong {
  font-size: 1rem;
  white-space: nowrap;
}

.rc__ligne p {
  margin: 4px 0 0;
  font-size: 0.9rem;
  line-height: 1.5;
  color: #667085;
}

.rc__total {
  display: flex;
  align-items: baseline;
  justify-content: flex-end;
  gap: 40px;
  margin-top: 16px;
  padding: 0 14px;
}

.rc__total span {
  font-weight: 700;
}

.rc__total strong {
  font-size: 1.2rem;
  font-weight: 800;
  color: #1b3c8e;
}

.rc__tva {
  margin: 6px 0 0;
  padding: 0 14px;
  font-size: 0.8rem;
  text-align: right;
  color: #667085;
}

.rc__moyen {
  margin-top: 24px;
}

.rc__moyen p {
  margin: 0;
  font-size: 0.92rem;
}

.rc__moyen .rc__ref {
  margin-top: 4px;
  font-size: 0.8rem;
  color: #667085;
  overflow-wrap: anywhere;
}

.rc__note {
  margin: 20px 0 0;
  padding: 12px 16px;
  border-radius: 10px;
  background: #fdf3e6;
  font-size: 0.9rem;
  font-weight: 700;
  color: #a8620f;
}

.lpr-skel {
  border-radius: 10px;
  background: linear-gradient(90deg, #eef1f6 0%, #f6f8fb 50%, #eef1f6 100%);
  background-size: 200% 100%;
  animation: lpr-shimmer 1.4s ease infinite;
}

@keyframes lpr-shimmer {
  to {
    background-position: -200% 0;
  }
}

@media (max-width: 640px) {
  .lpr__tete .lpr__btn {
    width: 100%;
  }

  .rc {
    padding: 22px 18px 20px;
  }

  .rc__haut img {
    width: 104px;
  }

  .rc__titre strong {
    font-size: 1.1rem;
  }

  .rc__montant {
    grid-template-columns: 1fr auto;
    gap: 14px;
    padding: 16px;
  }

  .rc__montant > div:nth-child(2) {
    grid-column: 1 / -1;
    grid-row: 2;
  }

  .rc__parties {
    grid-template-columns: minmax(0, 1fr);
  }

  .rc__total {
    justify-content: space-between;
  }
}
</style>
