<template>
  <div class="max-w-2xl mx-auto text-center">
    <div class="card">
      <div class="w-16 h-16 bg-success-light rounded-full flex items-center justify-center mx-auto mb-6">
        <CheckCircle :size="32" class="text-success" />
      </div>
      
      <h1 class="text-3xl font-bold text-primary mb-4">Test yakunlandi!</h1>
      
      <div class="grid grid-cols-2 gap-6 mb-8">
        <div>
          <div class="text-4xl font-bold text-success mb-2">{{ result.score }}%</div>
          <p class="text-secondary">Ball</p>
        </div>
        <div>
          <div class="text-4xl font-bold text-primary mb-2">{{ result.correct_answers }}/{{ result.total_questions }}</div>
          <p class="text-secondary">To'g'ri javoblar</p>
        </div>
      </div>
      
      <div class="space-y-4 mb-8">
        <div class="flex justify-between items-center p-3 bg-success-light rounded-lg">
          <span>To'g'ri javoblar</span>
          <span class="font-semibold">{{ result.correct_answers }}</span>
        </div>
        <div class="flex justify-between items-center p-3 bg-error-light rounded-lg">
          <span>Xato javoblar</span>
          <span class="font-semibold">{{ result.total_questions - result.correct_answers }}</span>
        </div>
      </div>
      
      <div class="flex gap-4 justify-center">
        <router-link to="/tests" class="btn btn-secondary">
          Boshqa test
        </router-link>
        <button @click="viewAnswers" class="btn btn-primary">
          Javoblarni ko'rish
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { CheckCircle } from 'lucide-vue-next'

const route = useRoute()
const router = useRouter()

const result = ref({
  score: 85,
  correct_answers: 17,
  total_questions: 20
})

const viewAnswers = () => {
  router.push('/tests/test_1?showAnswers=true')
}

onMounted(() => {
  // Load test result data
  console.log('Test result for:', route.params.resultId)
})
</script>

<style scoped>
.bg-success-light {
  background-color: rgba(34, 197, 94, 0.1);
}

.bg-error-light {
  background-color: rgba(239, 68, 68, 0.1);
}
</style>