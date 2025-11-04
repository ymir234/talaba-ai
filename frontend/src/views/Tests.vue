<template>
  <div>
    <h1 class="text-3xl font-bold text-primary mb-6">Testlar</h1>
    
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <div v-for="test in tests" :key="test.id" class="card">
        <div class="mb-4">
          <h3 class="font-semibold text-lg mb-2">{{ test.title }}</h3>
          <p class="text-secondary text-sm">{{ test.subject }} • {{ test.difficulty_level }} daraja</p>
        </div>
        <div class="flex items-center gap-2 mb-4">
          <Clock :size="16" class="text-secondary" />
          <span class="text-sm text-secondary">20 daqiqa</span>
        </div>
        <router-link :to="`/tests/${test.id}`" class="btn btn-primary w-full">
          Testni boshlash
        </router-link>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Clock } from 'lucide-vue-next'
import { api } from '../utils/api'

const tests = ref([
  { id: 'test1', title: 'Algebra asoslari', subject: 'Matematika', difficulty_level: 5 },
  { id: 'test2', title: 'Mexanika', subject: 'Fizika', difficulty_level: 7 },
  { id: 'test3', title: 'Organik kimyo', subject: 'Kimyo', difficulty_level: 6 }
])

onMounted(() => {
  // Mock data already loaded
})
</script>