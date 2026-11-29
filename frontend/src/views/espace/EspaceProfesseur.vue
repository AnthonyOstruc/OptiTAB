<template>
  <EspaceLayout title="Mes élèves" :prof="true">
    <AccueilProfesseur v-if="userStore.isTeacher" />
    <p v-else class="es-empty">
      <strong>Espace réservé aux professeurs</strong>
      Cet espace n’est pas ouvert sur votre compte.
    </p>
  </EspaceLayout>
</template>

<script setup>
import EspaceLayout from '@/components/espace/EspaceLayout.vue'
import AccueilProfesseur from '@/components/espace/AccueilProfesseur.vue'
import { useUserStore } from '@/stores/user'

const userStore = useUserStore()
</script>
