<template>
  <div>
    <h1 class="text-3xl font-bold text-primary mb-6">Tahlillar</h1>
    
    <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
      <div class="card text-center">
        <div class="text-3xl font-bold text-primary mb-2">{{ stats.totalTests }}</div>
        <p class="text-secondary">Jami testlar</p>
      </div>
      <div class="card text-center">
        <div class="text-3xl font-bold text-success mb-2">{{ stats.averageScore }}%</div>
        <p class="text-secondary">O'rtacha ball</p>
      </div>
      <div class="card text-center">
        <div class="text-3xl font-bold text-warning mb-2">+{{ stats.improvement }}</div>
        <p class="text-secondary">Yaxshilanish</p>
      </div>
    </div>
    
    <div class="card">
      <h2 class="text-xl font-semibold mb-4">Oxirgi natijalar</h2>
      <div class="space-y-3">
        <div v-for="result in recentResults" :key="result.id" class="flex items-center justify-between p-3 bg-surface rounded-lg">
          <div>
            <p class="font-medium">{{ result.subject }}</p>
            <p class="text-sm text-secondary">{{ formatDate(result.date) }}</p>
          </div>
          <div class="text-right">
            <p class="font-semibold">{{ result.score }}%</p>
            <div class="w-20 bg-primary-light rounded-full h-2 mt-1">
              <div class="bg-primary h-full rounded-full" :style="{ width: result.score + '%' }"></div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const stats = ref({
  totalTests: 24,
  averageScore: 85,
  improvement: 12
})

const recentResults = ref([
  { id: 1, subject: 'Algebra', score: 92, date: new Date() },
  { id: 2, subject: 'Fizika', score: 78, date: new Date(Date.now() - 86400000) },
  { id: 3, subject: 'Kimyo', score: 88, date: new Date(Date.now() - 172800000) }
])

const formatDate = (date) => {
  return new Date(date).toLocaleDateString('uz-UZ')
}
</script>