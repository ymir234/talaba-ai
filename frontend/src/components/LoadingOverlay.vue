<template>
  <div v-if="isLoading" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
    <div class="bg-surface rounded-md p-8 max-w-sm mx-4 animate-fade-in">
      <div class="flex flex-col items-center gap-4">
        <!-- Loading spinner -->
        <div class="relative">
          <div class="w-12 h-12 border-4 border-primary border-opacity-20 rounded-full"></div>
          <div class="absolute top-0 left-0 w-12 h-12 border-4 border-primary border-t-transparent rounded-full animate-spin"></div>
        </div>
        
        <!-- Loading message -->
        <div class="text-center">
          <p class="text-lg font-medium text-primary">{{ message }}</p>
          <p class="text-sm text-secondary mt-1">Iltimos kuting...</p>
        </div>
        
        <!-- Progress bar for longer operations -->
        <div v-if="showProgress" class="w-full">
          <div class="bg-primary-light rounded-full h-2 overflow-hidden">
            <div 
              class="bg-primary h-full transition-all duration-300 ease-out"
              :style="{ width: progress + '%' }"
            ></div>
          </div>
          <p class="text-xs text-secondary mt-2 text-center">{{ progress }}%</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, ref, onMounted, onUnmounted } from 'vue'
import { useLoadingStore } from '../stores/loading'

const loadingStore = useLoadingStore()

// Local state for progress animation
const progress = ref(0)
const showProgress = ref(false)
let progressInterval = null

// Computed
const isLoading = computed(() => loadingStore.isLoading)
const message = computed(() => loadingStore.loadingMessage)

// Progress simulation
const startProgress = () => {
  showProgress.value = true
  progress.value = 0
  
  progressInterval = setInterval(() => {
    if (progress.value < 90) {
      progress.value += Math.random() * 15 + 5 // Random increment
    }
  }, 200)
}

const stopProgress = () => {
  if (progressInterval) {
    clearInterval(progressInterval)
    progressInterval = null
  }
  
  // Complete the progress
  progress.value = 100
  setTimeout(() => {
    progress.value = 0
    showProgress.value = false
  }, 500)
}

onMounted(() => {
  if (isLoading.value) {
    startProgress()
  }
})

onUnmounted(() => {
  stopProgress()
})

// Watch for loading state changes
watch(isLoading, (newValue) => {
  if (newValue) {
    startProgress()
  } else {
    stopProgress()
  }
})
</script>

<style scoped>
.animate-fade-in {
  animation: fadeIn 0.3s ease-out;
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: scale(0.95);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}

.animate-spin {
  animation: spin 1s linear infinite;
}

@keyframes spin {
  from {
    transform: rotate(0deg);
  }
  to {
    transform: rotate(360deg);
  }
}
</style>