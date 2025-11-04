import axios from 'axios'
import { useNotificationStore } from '../stores/notification'

// Create axios instance
const apiClient = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || '/api',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json'
  }
})

// Request interceptor
apiClient.interceptors.request.use(
  (config) => {
    // Add auth token if available
    const token = localStorage.getItem('talaba-ai-token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    
    // Add request timestamp for debugging
    config.metadata = { startTime: new Date() }
    
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Response interceptor
apiClient.interceptors.response.use(
  (response) => {
    // Calculate request duration for monitoring
    const endTime = new Date()
    const duration = endTime - response.config.metadata?.startTime
    
    // Log slow requests in development
    if (import.meta.env.DEV && duration > 2000) {
      console.warn(`Slow API request: ${response.config.url} took ${duration}ms`)
    }
    
    return response
  },
  (error) => {
    const notificationStore = useNotificationStore()
    
    // Handle common HTTP errors
    const status = error.response?.status
    const message = error.response?.data?.message || error.message || 'Noma\'lum xatolik'
    
    switch (status) {
      case 400:
        notificationStore.showError('Noto\'g\'ri so\'rov', message)
        break
      case 401:
        // Unauthorized - clear auth and redirect to login
        localStorage.removeItem('talaba-ai-token')
        localStorage.removeItem('talaba-ai-user')
        notificationStore.showError('Kirish talab etiladi', 'Iltimos, qaytadan kirishni harakat qiling')
        window.location.href = '/login'
        break
      case 403:
        notificationStore.showError('Ruxsat yo\'q', 'Bu amalni bajarish uchun ruxsat yo\'q')
        break
      case 404:
        notificationStore.showError('Topilmadi', 'So\'ralgan ma\'lumot topilmadi')
        break
      case 422:
        notificationStore.showError('Ma\'lumot noto\'g\'ri', message)
        break
      case 429:
        notificationStore.showWarning('Juda ko\'p so\'rov', 'Iltimos, biroz kuting va qaytadan urinib ko\'ring')
        break
      case 500:
        notificationStore.showError('Server xatoligi', 'Serverda xatolik yuz berdi. Iltimos, keyinroq qaytadan urinib ko\'ring')
        break
      case 502:
      case 503:
      case 504:
        notificationStore.showError('Xizmat mavjud emas', 'Hozirda xizmat ishlamayapti. Iltimos, keyinroq qaytadan urinib ko\'ring')
        break
      default:
        if (!error.response) {
          // Network error
          notificationStore.showError('Tarmoq xatoligi', 'Internetga ulanishda muammo. Internet ulanishini tekshiring')
        } else {
          notificationStore.showError('Xatolik', message)
        }
    }
    
    return Promise.reject(error)
  }
)

// API methods
export const api = {
  // Health check
  health: () => apiClient.get('/health'),
  
  // User endpoints
  user: {
    profile: {
      get: (userId) => apiClient.get(`/users/profile/${userId}`),
      create: (profileData) => apiClient.post('/users/profile', profileData),
      update: (userId, profileData) => apiClient.put(`/users/profile/${userId}`, profileData),
      current: () => apiClient.get('/users/profile/current')
    },
    
    auth: {
      login: (credentials) => apiClient.post('/auth/login', credentials),
      register: (userData) => apiClient.post('/auth/register', userData),
      logout: () => apiClient.post('/auth/logout'),
      refresh: () => apiClient.post('/auth/refresh')
    }
  },
  
  // Study materials
  materials: {
    list: (params = {}) => apiClient.get('/materials', { params }),
    get: (id) => apiClient.get(`/materials/${id}`),
    generate: (params) => apiClient.post('/materials/generate', params),
    create: (materialData) => apiClient.post('/materials', materialData),
    update: (id, materialData) => apiClient.put(`/materials/${id}`, materialData),
    delete: (id) => apiClient.delete(`/materials/${id}`)
  },
  
  // Tests
  tests: {
    list: (params = {}) => apiClient.get('/tests', { params }),
    get: (id) => apiClient.get(`/tests/${id}`),
    generate: (params) => apiClient.post('/tests/generate', params),
    submit: (testData) => apiClient.post('/tests/submit', testData),
    results: (userId) => apiClient.get(`/tests/results/${userId}`)
  },
  
  // AI Chat
  ai: {
    chat: (question, context = '') => apiClient.post('/ai/chat', { question, context }),
    suggest: (topic) => apiClient.get(`/ai/suggestions/${topic}`),
    generateContent: (params) => apiClient.post('/ai/generate-content', params)
  },
  
  // Analytics
  analytics: {
    user: (userId) => apiClient.get(`/analytics/${userId}`),
    studyProgress: (userId, period = 'week') => apiClient.get(`/analytics/${userId}/progress`, { params: { period } }),
    testResults: (userId, period = 'month') => apiClient.get(`/analytics/${userId}/test-results`, { params: { period } })
  }
}

export default apiClient
export { apiClient }