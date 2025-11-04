<template>
  <div class="max-w-2xl mx-auto">
    <div class="text-center mb-8">
      <h1 class="text-3xl font-bold text-primary mb-4">Ro'yxatdan o'tish</h1>
      <p class="text-secondary">Talaba-AI ga qo'shiling va AI yordamida o'rganishni boshlang</p>
    </div>
    
    <div class="card">
      <form @submit.prevent="handleRegister" class="space-y-6">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div>
            <label class="block text-sm font-medium mb-2">Ism</label>
            <input v-model="form.firstName" type="text" class="input w-full" required>
          </div>
          <div>
            <label class="block text-sm font-medium mb-2">Familiya</label>
            <input v-model="form.lastName" type="text" class="input w-full" required>
          </div>
        </div>
        
        <div>
          <label class="block text-sm font-medium mb-2">Email</label>
          <input v-model="form.email" type="email" class="input w-full" required>
        </div>
        
        <div>
          <label class="block text-sm font-medium mb-2">Parol</label>
          <input v-model="form.password" type="password" class="input w-full" required>
        </div>
        
        <div>
          <label class="block text-sm font-medium mb-2">Rol</label>
          <select v-model="form.role" class="input w-full" required>
            <option value="">Rolni tanlang</option>
            <option value="student">Talaba</option>
            <option value="teacher">O'qituvchi</option>
            <option value="applicant">Abituriyent</option>
          </select>
        </div>
        
        <button type="submit" class="btn btn-primary w-full" :disabled="loading">
          {{ loading ? 'Ro\'yxatdan o\'tilmoqda...' : 'Ro\'yxatdan o\'tish' }}
        </button>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '../stores/user'
import { useNotificationStore } from '../stores/notification'

const router = useRouter()
const userStore = useUserStore()
const notificationStore = useNotificationStore()

const form = ref({
  firstName: '',
  lastName: '',
  email: '',
  password: '',
  role: 'student'
})

const loading = ref(false)

const handleRegister = async () => {
  loading.value = true
  try {
    await userStore.register({
      full_name: `${form.value.firstName} ${form.value.lastName}`,
      email: form.value.email,
      role: form.value.role,
      password: form.value.password
    })
    
    notificationStore.showSuccess('Mukammal!', 'Muvaffaqiyatli ro\'yxatdan o\'tdingiz')
    router.push('/')
  } catch (error) {
    notificationStore.showError('Xatolik', error.message)
  } finally {
    loading.value = false
  }
}
</script>