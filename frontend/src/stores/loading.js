import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useLoadingStore = defineStore('loading', () => {
  // State
  const isLoading = ref(false)
  const loadingMessage = ref('')
  const loadingType = ref('default') // 'default', 'spinner', 'dots', 'pulse'
  
  // Actions
  const startLoading = (message = 'Yuklanmoqda...', type = 'spinner') => {
    isLoading.value = true
    loadingMessage.value = message
    loadingType.value = type
  }
  
  const stopLoading = () => {
    isLoading.value = false
    loadingMessage.value = ''
  }
  
  const setLoadingMessage = (message) => {
    loadingMessage.value = message
  }
  
  // Async loading helper
  const withLoading = async (asyncFn, message = 'Yuklanmoqda...') => {
    try {
      startLoading(message)
      return await asyncFn()
    } finally {
      stopLoading()
    }
  }
  
  return {
    // State
    isLoading,
    loadingMessage,
    loadingType,
    
    // Actions
    startLoading,
    stopLoading,
    setLoadingMessage,
    withLoading
  }
})