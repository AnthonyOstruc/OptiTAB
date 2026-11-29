<template>
  <EspaceLayout :title="estProf ? 'Mes élèves' : estParent ? 'Espace parent' : 'Accueil'" :parent="estParent" :prof="estProf">
    <AccueilProfesseur v-if="estProf" />
    <AccueilParent v-else-if="estParent" :exemple="exemple" />
    <AccueilEleve v-else :exemple="exemple" />
  </EspaceLayout>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import EspaceLayout from '@/components/espace/EspaceLayout.vue'
import AccueilEleve from '@/components/espace/AccueilEleve.vue'
import AccueilParent from '@/components/espace/AccueilParent.vue'
import AccueilProfesseur from '@/components/espace/AccueilProfesseur.vue'
import { useUserStore } from '@/stores/user'
import { peutVoirExemple } from '@/config/espace'

const route = useRoute()
const userStore = useUserStore()

// Démonstrations (compte démo et administrateurs uniquement) :
// ?exemple=1 remplit l'écran avec des données d'exemple,
// ?vue=parent montre l'espace parent avec un enfant d'exemple.
const demo = computed(() => peutVoirExemple(userStore))
const vueParentDemo = computed(() => demo.value && route.query.vue === 'parent')
const exemple = computed(() => demo.value && (route.query.exemple === '1' || vueParentDemo.value))
const estParent = computed(() => userStore.role === 'parent' || vueParentDemo.value)
// Profil « Professeur » (comptes autorisés) : l'accueil est la liste des élèves.
const estProf = computed(() => userStore.isTeacher && userStore.role === 'teacher' && !vueParentDemo.value && route.query.exemple !== '1')
</script>
