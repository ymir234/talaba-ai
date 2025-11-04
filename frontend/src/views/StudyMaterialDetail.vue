<template>
  <div>
    <h1 class="text-3xl font-bold text-primary mb-6">Material tafsilotlari</h1>
    <div class="card">
      <h2 class="text-xl font-semibold mb-4">{{ material.title }}</h2>
      <div class="prose max-w-none">
        <div class="whitespace-pre-wrap text-secondary">{{ material.content }}</div>
      </div>
      <div class="mt-6 flex items-center gap-4">
        <span class="bg-primary-light text-primary px-3 py-1 rounded-full text-sm">
          {{ material.subject }}
        </span>
        <span class="bg-surface border px-3 py-1 rounded-full text-sm">
          Qiyinchilik: {{ material.difficulty_level }}/10
        </span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()
const material = ref({
  title: 'Algebra asoslari',
  subject: 'Matematika',
  difficulty_level: 5,
  content: 'Bu yerda material kontenti bo\'ladi...'
})

onMounted(() => {
  // Load material details based on route params
})
</script>