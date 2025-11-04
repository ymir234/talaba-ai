<template>
  <div class="min-h-screen flex items-center justify-center py-12 px-4 sm:px-6 lg:px-8">
    <div class="max-w-md w-full space-y-8">
      <!-- Header -->
      <div class="text-center">
        <div class="mx-auto h-12 w-12 bg-primary rounded-xl flex items-center justify-center mb-4">
          <BookOpen :size="24" class="text-primary-dark" />
        </div>
        <h2 class="text-3xl font-bold text-primary">Tizimga kirish</h2>
        <p class="mt-2 text-sm text-secondary">
          Talaba-AI platformasiga xush kelibsiz
        </p>
      </div>
      
      <!-- Login Form -->
      <form class="mt-8 space-y-6" @submit.prevent="handleLogin">
        <div class="space-y-4">
          <!-- Email -->
          <div>
            <label for="email" class="block text-sm font-medium text-primary mb-2">
              Email manzil
            </label>
            <input
              id="email"
              v-model="form.email"
              type="email"
              autocomplete="email"
              required
              class="input w-full"
              placeholder="student@example.com"
              :disabled="loading"
            />
          </div>
          
          <!-- Password -->
          <div>
            <label for="password" class="block text-sm font-medium text-primary mb-2">
              Parol
            </label>
            <div class="relative">
              <input
                id="password"
                v-model="form.password"
                :type="showPassword ? 'text' : 'password'"
                autocomplete="current-password"
                required
                class="input w-full pr-10"
                placeholder="Parolingizni kiriting"
                :disabled="loading"
              />
              <button
                type="button"
                class="absolute inset-y-0 right-0 pr-3 flex items-center"
                @click="showPassword = !showPassword"
                :disabled="loading"
              >
                <Eye v-if="!showPassword" :size="18" class="text-secondary" />
                <EyeOff v-else :size="18" class="text-secondary" />
              </button>
            </div>
          </div>
        </div>
        
        <!-- Remember me & Forgot password -->
        <div class="flex items-center justify-between">
          <div class="flex items-center">
            <input
              id="remember-me"
              v-model="form.rememberMe"
              type="checkbox"
              class="h-4 w-4 text-primary focus:ring-primary border-border rounded"
              :disabled="loading"
            />
            <label for="remember-me" class="ml-2 block text-sm text-secondary">
              Eslab qol
            </label>
          </div>
          
          <div class="text-sm">
            <a href="#" class="font-medium text-primary hover:text-primary-dark transition-colors">
              Parolni unutdingizmi?
            </a>
          </div>
        </div>
        
        <!-- Error message -->
        <div v-if="error" class="bg-error bg-opacity-10 border border-error rounded-md p-3">
          <div class="flex">
            <AlertCircle :size="16" class="text-error mt-0.5 mr-2" />
            <p class="text-sm text-error">{{ error }}</p>
          </div>
        </div>
        
        <!-- Submit button -->
        <div>
          <button
            type="submit"
            :disabled="loading || !isFormValid"
            class="group relative w-full flex justify-center py-3 px-4 border border-transparent text-sm font-medium rounded-md text-white bg-primary hover:bg-primary-dark focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
          >
            <span class="absolute left-0 inset-y-0 flex items-center pl-3">
              <Lock v-if="!loading" :size="16" class="text-primary group-hover:text-primary-dark" />
              <div v-else class="w-4 h-4 border-2 border-primary border-t-transparent rounded-full animate-spin"></div>
            </span>
            {{ loading ? 'Kirilmoqda...' : 'Kirish' }}
          </button>
        </div>
        
        <!-- Demo credentials -->
        <div class="bg-primary-light border border-primary rounded-md p-3">
          <p class="text-xs text-primary-dark font-medium mb-2">Demo hisob ma'lumotlari:</p>
          <div class="text-xs text-primary-dark space-y-1">
            <p><strong>Email:</strong> student@example.com</p>
            <p><strong>Parol:</strong> istalgan parol</p>
          </div>
          <button
            type="button"
            @click="fillDemoCredentials"
            class="text-xs text-primary-dark hover:text-primary font-medium mt-2 underline"
            :disabled="loading"
          >
            Demo ma'lumotlarni to'ldirish
          </button>
        </div>
      </form>
      
      <!-- Register link -->
      <div class="text-center">
        <p class="text-sm text-secondary">
          Hisobingiz yo'qmi?
          <router-link to="/register" class="font-medium text-primary hover:text-primary-dark transition-colors">
            Ro'yxatdan o'ting
          </router-link>
        </p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useUserStore } from '../stores/user'
import { useNotificationStore } from '../stores/notification'
import {
  BookOpen,
  Eye,
  EyeOff,
  AlertCircle,
  Lock
} from 'lucide-vue-next'

const router = useRouter()
const route = useRoute()
const userStore = useUserStore()
const notificationStore = useNotificationStore()

// Form state
const form = ref({
  email: '',
  password: '',
  rememberMe: false
})

const showPassword = ref(false)
const loading = ref(false)
const error = ref('')

// Computed
const isFormValid = computed(() => {
  return form.value.email.trim() && form.value.password.trim()
})

// Methods
const handleLogin = async () => {
  if (!isFormValid.value) return
  
  loading.value = true
  error.value = ''
  
  try {
    await userStore.login({
      email: form.value.email.trim(),
      password: form.value.password,
      rememberMe: form.value.rememberMe
    })
    
    notificationStore.showSuccess(
      'Xush kelibsiz!',
      'Talaba-AI platformasiga muvaffaqiyatli kirdingiz'
    )
    
    // Redirect to intended page or dashboard
    const redirectTo = route.query.redirect || '/'
    router.push(redirectTo)
  } catch (err) {
    error.value = err.message || 'Kirishda xatolik yuz berdi'
  } finally {
    loading.value = false
  }
}

const fillDemoCredentials = () => {
  form.value.email = 'student@example.com'
  form.value.password = 'demo123'
}

</script>

<style scoped>
.min-h-screen {
  min-height: 100vh;
}

.py-12 {
  padding-top: 3rem;
  padding-bottom: 3rem;
}

.px-4 {
  padding-left: 1rem;
  padding-right: 1rem;
}

@media (min-width: 640px) {
  .sm\:px-6 {
    padding-left: 1.5rem;
    padding-right: 1.5rem;
  }
}

@media (min-width: 1024px) {
  .lg\:px-8 {
    padding-left: 2rem;
    padding-right: 2rem;
  }
}

.space-y-6 > * + * {
  margin-top: 1.5rem;
}

.space-y-4 > * + * {
  margin-top: 1rem;
}

.space-y-1 > * + * {
  margin-top: 0.25rem;
}

.inset-y-0 {
  top: 0;
  bottom: 0;
}

.right-0 {
  right: 0;
}

.left-0 {
  left: 0;
}

.pr-3 {
  padding-right: 0.75rem;
}

.pl-3 {
  padding-left: 0.75rem;
}

.pr-10 {
  padding-right: 2.5rem;
}

.w-12 {
  width: 3rem;
}

.h-12 {
  height: 3rem;
}

.h-4 {
  height: 1rem;
}

.w-4 {
  width: 1rem;
}

.group:hover .group-hover\:text-primary-dark {
  color: var(--color-primary-dark);
}

.bg-opacity-10 {
  background-color: rgba(239, 68, 68, 0.1);
}

.border-error {
  border-color: var(--color-error);
}

.focus\:ring-primary:focus {
  --tw-ring-color: var(--color-primary);
}

.focus\:ring-offset-2:focus {
  --tw-ring-offset-width: 2px;
}

.focus\:outline-none:focus {
  outline: 2px solid transparent;
  outline-offset: 2px;
}

.focus\:ring-2:focus {
  --tw-ring-offset-shadow: var(--tw-ring-inset) 0 0 0 var(--tw-ring-offset-width) var(--tw-ring-offset-color);
  --tw-ring-shadow: var(--tw-ring-inset) 0 0 0 calc(2px + var(--tw-ring-offset-width)) var(--tw-ring-color);
  box-shadow: var(--tw-ring-offset-shadow), var(--tw-ring-shadow), var(--tw-shadow, 0 0 #0000);
}

.rounded-full {
  border-radius: 9999px;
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