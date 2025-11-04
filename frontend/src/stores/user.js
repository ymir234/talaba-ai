import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { apiClient } from '../utils/api'

export const useUserStore = defineStore('user', () => {
  // State
  const profile = ref(null)
  const isAuthenticated = ref(false)
  const loading = ref(false)
  const error = ref(null)
  
  // Mock user for demonstration
  const mockProfile = {
    id: 'user_123',
    email: 'student@example.com',
    full_name: 'Ali Valiyev',
    role: 'student',
    language: 'uzbek',
    country: 'Uzbekistan',
    theme: 'day',
    interests: ['matematika', 'fizika', 'dasturlash'],
    created_at: '2024-01-01T00:00:00Z',
    updated_at: '2024-01-01T00:00:00Z'
  }
  
  // Getters
  const fullName = computed(() => profile.value?.full_name || '')
  const userRole = computed(() => profile.value?.role || '')
  const userLanguage = computed(() => profile.value?.language || 'uzbek')
  const isStudent = computed(() => userRole.value === 'student')
  const isTeacher = computed(() => userRole.value === 'teacher')
  const isApplicant = computed(() => userRole.value === 'applicant')
  
  // Actions
  const login = async (credentials) => {
    loading.value = true
    error.value = null
    
    try {
      // Mock login - in real app, this would call the API
      await new Promise(resolve => setTimeout(resolve, 1000)) // Simulate API call
      
      // For demo, accept any credentials
      profile.value = { ...mockProfile }
      isAuthenticated.value = true
      
      // Save to localStorage
      localStorage.setItem('talaba-ai-user', JSON.stringify(profile.value))
      
      return { success: true, user: profile.value }
    } catch (err) {
      error.value = err.message || 'Kirishda xatolik yuz berdi'
      throw err
    } finally {
      loading.value = false
    }
  }
  
  const register = async (userData) => {
    loading.value = true
    error.value = null
    
    try {
      // Mock registration
      await new Promise(resolve => setTimeout(resolve, 1500)) // Simulate API call
      
      const newProfile = {
        ...mockProfile,
        ...userData,
        id: `user_${Date.now()}`, // Generate unique ID
        created_at: new Date().toISOString(),
        updated_at: new Date().toISOString()
      }
      
      profile.value = newProfile
      isAuthenticated.value = true
      
      // Save to localStorage
      localStorage.setItem('talaba-ai-user', JSON.stringify(profile.value))
      
      return { success: true, user: profile.value }
    } catch (err) {
      error.value = err.message || 'Ro\'yxatdan o\'tishda xatolik yuz berdi'
      throw err
    } finally {
      loading.value = false
    }
  }
  
  const logout = () => {
    profile.value = null
    isAuthenticated.value = false
    error.value = null
    
    // Clear from localStorage
    localStorage.removeItem('talaba-ai-user')
  }
  
  const loadUserProfile = async () => {
    if (isAuthenticated.value && profile.value) {
      return profile.value
    }
    
    loading.value = true
    error.value = null
    
    try {
      // Check localStorage first
      const savedProfile = localStorage.getItem('talaba-ai-user')
      if (savedProfile) {
        profile.value = JSON.parse(savedProfile)
        isAuthenticated.value = true
        return profile.value
      }
      
      // If no saved profile, try to load from API
      // const response = await apiClient.get('/users/profile/current')
      // profile.value = response.data
      // isAuthenticated.value = true
      
      throw new Error('No authenticated user found')
    } catch (err) {
      error.value = err.message || 'Profilni yuklashda xatolik'
      throw err
    } finally {
      loading.value = false
    }
  }
  
  const updateProfile = async (updates) => {
    if (!isAuthenticated.value || !profile.value) {
      throw new Error('No authenticated user')
    }
    
    loading.value = true
    error.value = null
    
    try {
      // Mock update
      await new Promise(resolve => setTimeout(resolve, 800))
      
      profile.value = {
        ...profile.value,
        ...updates,
        updated_at: new Date().toISOString()
      }
      
      // Save updated profile
      localStorage.setItem('talaba-ai-user', JSON.stringify(profile.value))
      
      // In real app, save to API
      // await apiClient.put(`/users/profile/${profile.value.id}`, updates)
      
      return { success: true, user: profile.value }
    } catch (err) {
      error.value = err.message || 'Profilni yangilashda xatolik'
      throw err
    } finally {
      loading.value = false
    }
  }
  
  const changePassword = async (currentPassword, newPassword) => {
    loading.value = true
    error.value = null
    
    try {
      // Mock password change
      await new Promise(resolve => setTimeout(resolve, 1000))
      
      // In real app, this would call the API
      // await apiClient.post('/auth/change-password', {
      //   current_password: currentPassword,
      //   new_password: newPassword
      // })
      
      return { success: true }
    } catch (err) {
      error.value = err.message || 'Parolni o\'zgartirishda xatolik'
      throw err
    } finally {
      loading.value = false
    }
  }
  
  const initializeAuth = () => {
    // Check if user was logged in on page load
    const savedProfile = localStorage.getItem('talaba-ai-user')
    if (savedProfile) {
      try {
        profile.value = JSON.parse(savedProfile)
        isAuthenticated.value = true
      } catch (err) {
        console.error('Failed to parse saved profile:', err)
        localStorage.removeItem('talaba-ai-user')
      }
    }
  }
  
  return {
    // State
    profile,
    isAuthenticated,
    loading,
    error,
    
    // Getters
    fullName,
    userRole,
    userLanguage,
    isStudent,
    isTeacher,
    isApplicant,
    
    // Actions
    login,
    register,
    logout,
    loadUserProfile,
    updateProfile,
    changePassword,
    initializeAuth
  }
})