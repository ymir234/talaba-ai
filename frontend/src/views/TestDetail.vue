<template>
  <div class="max-w-4xl mx-auto">
    <div class="text-center mb-8">
      <h1 class="text-3xl font-bold text-primary mb-4">Test</h1>
      <p class="text-secondary">Mavzu: {{ test.title }} | Savollar: {{ questions.length }}</p>
    </div>
    
    <div v-if="currentQuestion" class="card">
      <div class="mb-6">
        <div class="flex items-center justify-between mb-4">
          <span class="text-sm text-secondary">Savol {{ currentIndex + 1 }} / {{ questions.length }}</span>
          <span class="text-sm text-secondary">{{ formatTime(timer) }}</span>
        </div>
        <div class="w-full bg-primary-light rounded-full h-2">
          <div class="bg-primary h-full rounded-full transition-all" :style="{ width: progress + '%' }"></div>
        </div>
      </div>
      
      <div class="mb-6">
        <h3 class="text-lg font-medium mb-4">{{ currentQuestion.question }}</h3>
        <div class="space-y-3">
          <label v-for="(option, index) in currentQuestion.options" :key="index" class="flex items-center p-3 border rounded-lg cursor-pointer hover:bg-primary-light transition-colors">
            <input v-model="currentAnswer" type="radio" :value="index" class="mr-3">
            <span>{{ option }}</span>
          </label>
        </div>
      </div>
      
      <div class="flex justify-between">
        <button @click="previousQuestion" class="btn btn-secondary" :disabled="currentIndex === 0">
          Oldingi
        </button>
        <button @click="nextQuestion" class="btn btn-primary">
          {{ currentIndex === questions.length - 1 ? 'Yakunlash' : 'Keyingi' }}
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

const test = ref({
  title: 'Algebra testi'
})

const questions = ref([
  {
    id: 1,
    question: '2x + 5 = 13 tenglamaning yechimi nima?',
    options: ['x = 3', 'x = 4', 'x = 5', 'x = 6'],
    correct: 1
  },
  {
    id: 2,
    question: '25 sonining ildizi qanchaga teng?',
    options: ['3', '4', '5', '6'],
    correct: 2
  }
])

const currentIndex = ref(0)
const currentAnswer = ref(null)
const answers = ref([])
const timer = ref(1200) // 20 minutes in seconds
const timerInterval = ref(null)

const currentQuestion = computed(() => questions.value[currentIndex.value])
const progress = computed(() => ((currentIndex.value + 1) / questions.value.length) * 100)

const nextQuestion = () => {
  if (currentAnswer.value !== null) {
    answers.value[currentIndex.value] = currentAnswer.value
  }
  
  if (currentIndex.value < questions.value.length - 1) {
    currentIndex.value++
    currentAnswer.value = answers.value[currentIndex.value]
  } else {
    // Submit test
    submitTest()
  }
}

const previousQuestion = () => {
  if (currentIndex.value > 0) {
    answers.value[currentIndex.value] = currentAnswer.value
    currentIndex.value--
    currentAnswer.value = answers.value[currentIndex.value]
  }
}

const submitTest = async () => {
  clearInterval(timerInterval.value)
  
  try {
    const response = await fetch('/api/tests/submit', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        test_id: 'test_1',
        answers: answers.value
      })
    })
    
    const result = await response.json()
    router.push(`/test-result/${result.result_id}`)
  } catch (error) {
    console.error('Error submitting test:', error)
  }
}

const formatTime = (seconds) => {
  const mins = Math.floor(seconds / 60)
  const secs = seconds % 60
  return `${mins}:${secs.toString().padStart(2, '0')}`
}

onMounted(() => {
  timerInterval.value = setInterval(() => {
    if (timer.value > 0) {
      timer.value--
    } else {
      submitTest()
    }
  }, 1000)
})

onUnmounted(() => {
  clearInterval(timerInterval.value)
})
</script>