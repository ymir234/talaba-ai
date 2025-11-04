<template>
  <div>
    <h1 class="text-3xl font-bold text-primary mb-6">Profil sozlamalari</h1>
    
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
      <!-- Profile Info -->
      <div class="lg:col-span-2">
        <div class="card">
          <h2 class="text-xl font-semibold mb-4">Shaxsiy ma'lumotlar</h2>
          <form @submit.prevent="updateProfile" class="space-y-4">
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div>
                <label class="block text-sm font-medium mb-2">Ism</label>
                <input v-model="profile.full_name" type="text" class="input w-full">
              </div>
              <div>
                <label class="block text-sm font-medium mb-2">Email</label>
                <input v-model="profile.email" type="email" class="input w-full">
              </div>
            </div>
            <div>
              <label class="block text-sm font-medium mb-2">Rol</label>
              <select v-model="profile.role" class="input w-full">
                <option value="student">Talaba</option>
                <option value="teacher">O'qituvchi</option>
                <option value="applicant">Abituriyent</option>
              </select>
            </div>
            <button type="submit" class="btn btn-primary" :disabled="loading">
              Saqlash
            </button>
          </form>
        </div>
      </div>
      
      <!-- Quick Stats -->
      <div>
        <div class="card">
          <h3 class="font-semibold mb-4">Statistika</h3>
          <div class="space-y-3">
            <div class="flex justify-between">
              <span class="text-secondary">Testlar soni:</span>
              <span class="font-semibold">24</span>
            </div>
            <div class="flex justify-between">
              <span class="text-secondary">O'rtacha ball:</span>
              <span class="font-semibold">85%</span>
            </div>
            <div class="flex justify-between">
              <span class="text-secondary">AI chatlar:</span>
              <span class="font-semibold">156</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useUserStore } from '../stores/user'
import { useNotificationStore } from '../stores/notification'

const userStore = useUserStore()
const notificationStore = useNotificationStore()

const loading = ref(false)
const profile = ref({})

onMounted(() => {
  if (userStore.profile) {
    profile.value = { ...userStore.profile }
  }
})

const updateProfile = async () => {
  loading.value = true
  try {
    await userStore.updateProfile(profile.value)
    notificationStore.showSuccess('Saqlandi', 'Profil muvaffaqiyatli yangilandi')
  } catch (error) {
    notificationStore.showError('Xatolik', error.message)
  } finally {
    loading.value = false
  }
}
</script>