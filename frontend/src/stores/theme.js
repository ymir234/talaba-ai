import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useThemeStore = defineStore('theme', () => {
  // State
  const theme = ref('day')
  
  // Getters
  const isDarkMode = computed(() => theme.value === 'night')
  
  // Actions
  const initializeTheme = () => {
    // Check localStorage first
    const savedTheme = localStorage.getItem('talaba-ai-theme')
    if (savedTheme) {
      theme.value = savedTheme
    } else {
      // Check system preference
      const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches
      theme.value = prefersDark ? 'night' : 'day'
    }
    
    // Apply theme to document
    applyTheme()
    
    // Listen for system theme changes
    window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', (e) => {
      if (!localStorage.getItem('talaba-ai-theme')) {
        theme.value = e.matches ? 'night' : 'day'
        applyTheme()
      }
    })
  }
  
  const toggleTheme = () => {
    theme.value = theme.value === 'day' ? 'night' : 'day'
    applyTheme()
    saveTheme()
  }
  
  const setTheme = (newTheme) => {
    theme.value = newTheme
    applyTheme()
    saveTheme()
  }
  
  const applyTheme = () => {
    document.documentElement.setAttribute('data-theme', theme.value)
  }
  
  const saveTheme = () => {
    localStorage.setItem('talaba-ai-theme', theme.value)
  }
  
  return {
    // State
    theme,
    // Getters
    isDarkMode,
    // Actions
    initializeTheme,
    toggleTheme,
    setTheme,
    applyTheme,
    saveTheme
  }
})