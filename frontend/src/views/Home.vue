<template>
  <div class="space-y-8">
    <!-- Welcome Section -->
    <section class="text-center py-8">
      <h1 class="text-4xl font-bold text-primary mb-4">
        {{ getGreeting() }}, {{ userStore.isAuthenticated ? userStore.fullName : 'Mehmon' }}!
      </h1>
      <p class="text-xl text-secondary max-w-2xl mx-auto">
        AI yordamida o'qish va o'qitishni kuchaytiring. 
        Har bir qadamda aqlli maslahat va shaxsiylashtirilgan yechimlar.
      </p>
    </section>

    <!-- Quick Stats for authenticated users -->
    <section v-if="userStore.isAuthenticated" class="grid grid-cols-1 md:grid-cols-3 gap-6">
      <div class="card text-center">
        <div class="w-12 h-12 bg-primary-light rounded-full flex items-center justify-center mx-auto mb-4">
          <BookOpen :size="24" class="text-primary" />
        </div>
        <h3 class="text-lg font-semibold mb-2">O'quv materiallari</h3>
        <p class="text-3xl font-bold text-primary mb-2">{{ stats.materialsCount }}</p>
        <p class="text-sm text-secondary">Mavjud material</p>
      </div>
      
      <div class="card text-center">
        <div class="w-12 h-12 bg-success-light rounded-full flex items-center justify-center mx-auto mb-4">
          <TestTube :size="24" class="text-success" />
        </div>
        <h3 class="text-lg font-semibold mb-2">Test natijalari</h3>
        <p class="text-3xl font-bold text-success mb-2">{{ stats.averageScore }}%</p>
        <p class="text-sm text-secondary">O'rtacha ball</p>
      </div>
      
      <div class="card text-center">
        <div class="w-12 h-12 bg-warning-light rounded-full flex items-center justify-center mx-auto mb-4">
          <Brain :size="24" class="text-warning" />
        </div>
        <h3 class="text-lg font-semibold mb-2">AI chatlar</h3>
        <p class="text-3xl font-bold text-warning mb-2">{{ stats.aiChats }}</p>
        <p class="text-sm text-secondary">Jami suhbatlar</p>
      </div>
    </section>

    <!-- Quick Actions -->
    <section class="space-y-6">
      <h2 class="text-2xl font-bold text-primary">Tezkor amallar</h2>
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <!-- Generate Study Material -->
        <button
          class="card hover:shadow-lg transition-all duration-300 text-left group"
          @click="openGenerateMaterial"
        >
          <div class="flex items-center gap-3 mb-3">
            <div class="w-10 h-10 bg-primary-light rounded-lg flex items-center justify-center group-hover:bg-primary transition-colors">
              <Plus :size="20" class="text-primary group-hover:text-primary-dark" />
            </div>
            <h3 class="font-semibold">Material yaratish</h3>
          </div>
          <p class="text-sm text-secondary">
            AI yordamida o'quv materialini yarating
          </p>
        </button>

        <!-- Start Test -->
        <button
          class="card hover:shadow-lg transition-all duration-300 text-left group"
          @click="$router.push('/tests')"
        >
          <div class="flex items-center gap-3 mb-3">
            <div class="w-10 h-10 bg-success-light rounded-lg flex items-center justify-center group-hover:bg-success transition-colors">
              <Play :size="20" class="text-success group-hover:text-white" />
            </div>
            <h3 class="font-semibold">Test boshlash</h3>
          </div>
          <p class="text-sm text-secondary">
            Bilimlaringizni sinab ko'ring
          </p>
        </button>

        <!-- AI Chat -->
        <button
          class="card hover:shadow-lg transition-all duration-300 text-left group"
          @click="$router.push('/ai-chat')"
        >
          <div class="flex items-center gap-3 mb-3">
            <div class="w-10 h-10 bg-warning-light rounded-lg flex items-center justify-center group-hover:bg-warning transition-colors">
              <MessageSquare :size="20" class="text-warning group-hover:text-white" />
            </div>
            <h3 class="font-semibold">AI maslahat</h3>
          </div>
          <p class="text-sm text-secondary">
            AI bilan suhbatlashish
          </p>
        </button>

        <!-- View Analytics -->
        <button
          v-if="userStore.isTeacher"
          class="card hover:shadow-lg transition-all duration-300 text-left group"
          @click="$router.push('/analytics')"
        >
          <div class="flex items-center gap-3 mb-3">
            <div class="w-10 h-10 bg-info-light rounded-lg flex items-center justify-center group-hover:bg-info transition-colors">
              <BarChart3 :size="20" class="text-info group-hover:text-white" />
            </div>
            <h3 class="font-semibold">Tahlillar</h3>
          </div>
          <p class="text-sm text-secondary">
            Natijalarni ko'rish
          </p>
        </button>
      </div>
    </section>

    <!-- Recent Activity -->
    <section v-if="userStore.isAuthenticated" class="space-y-6">
      <h2 class="text-2xl font-bold text-primary">Oxirgi faoliyat</h2>
      <div class="space-y-3">
        <div
          v-for="activity in recentActivities"
          :key="activity.id"
          class="card flex items-center gap-4 hover:shadow-md transition-shadow"
        >
          <div class="w-10 h-10 rounded-full flex items-center justify-center" :class="getActivityIconClass(activity.type)">
            <component :is="getActivityIcon(activity.type)" :size="16" :class="getActivityIconColor(activity.type)" />
          </div>
          <div class="flex-1">
            <p class="font-medium">{{ activity.title }}</p>
            <p class="text-sm text-secondary">{{ activity.description }}</p>
          </div>
          <div class="text-sm text-secondary">
            {{ formatTime(activity.timestamp) }}
          </div>
        </div>
        
        <div v-if="recentActivities.length === 0" class="text-center py-8 text-secondary">
          <BookOpen :size="48" class="mx-auto mb-4 opacity-50" />
          <p>Hozircha faoliyat yo'q</p>
          <p class="text-sm">Birinchi qadamni qo'ying!</p>
        </div>
      </div>
    </section>

    <!-- Call to Action for Guests -->
    <section v-else class="bg-primary-light rounded-lg p-8 text-center">
      <h2 class="text-2xl font-bold text-primary-dark mb-4">
        Talaba-AI ga qo'shiling
      </h2>
      <p class="text-primary-dark mb-6">
        AI yordamida o'qish tajribangizni yanada samarali qiling
      </p>
      <div class="flex justify-center gap-4">
        <router-link to="/register" class="btn btn-primary">
          Ro'yxatdan o'tish
        </router-link>
        <router-link to="/login" class="btn btn-secondary">
          Kirish
        </router-link>
      </div>
    </section>

    <!-- Generate Material Modal -->
    <div
      v-if="showGenerateModal"
      class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4"
      @click="closeGenerateModal"
    >
      <div
        class="bg-surface rounded-lg max-w-md w-full p-6"
        @click.stop
      >
        <div class="flex items-center justify-between mb-4">
          <h3 class="text-lg font-semibold">Yangi o'quv materiali yaratish</h3>
          <button
            @click="closeGenerateModal"
            class="text-secondary hover:text-primary"
          >
            <X :size="20" />
          </button>
        </div>
        
        <form @submit.prevent="generateMaterial" class="space-y-4">
          <div>
            <label class="block text-sm font-medium mb-2">Mavzu</label>
            <input
              v-model="newMaterial.topic"
              type="text"
              class="input w-full"
              placeholder="Masalan: Algebra asoslari"
              required
            />
          </div>
          
          <div>
            <label class="block text-sm font-medium mb-2">Fan</label>
            <select v-model="newMaterial.subject" class="input w-full" required>
              <option value="">Tanlang</option>
              <option value="matematika">Matematika</option>
              <option value="fizika">Fizika</option>
              <option value="kimyo">Kimyo</option>
              <option value="biologiya">Biologiya</option>
              <option value="tarix">Tarix</option>
            </select>
          </div>
          
          <div>
            <label class="block text-sm font-medium mb-2">Qiyinchilik darajasi (1-10)</label>
            <input
              v-model.number="newMaterial.difficulty"
              type="number"
              min="1"
              max="10"
              class="input w-full"
              required
            />
          </div>
          
          <div class="flex gap-3 pt-4">
            <button
              type="button"
              @click="closeGenerateModal"
              class="btn btn-secondary flex-1"
            >
              Bekor qilish
            </button>
            <button
              type="submit"
              :disabled="isGenerating"
              class="btn btn-primary flex-1"
            >
              {{ isGenerating ? 'Yaratilmoqda...' : 'Yaratish' }}
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '../stores/user'
import { useNotificationStore } from '../stores/notification'
import { api } from '../utils/api'
import {
  BookOpen,
  TestTube,
  Brain,
  Plus,
  Play,
  MessageSquare,
  BarChart3,
  X,
  Clock,
  CheckCircle,
  AlertCircle
} from 'lucide-vue-next'

const router = useRouter()
const userStore = useUserStore()
const notificationStore = useNotificationStore()

// Local state
const stats = ref({
  materialsCount: 0,
  averageScore: 0,
  aiChats: 0
})

const recentActivities = ref([])
const showGenerateModal = ref(false)
const isGenerating = ref(false)
const newMaterial = ref({
  topic: '',
  subject: '',
  difficulty: 5
})

// Methods
const getGreeting = () => {
  const hour = new Date().getHours()
  if (hour < 12) return 'Xayrli tong'
  if (hour < 18) return 'Xayrli kun'
  return 'Xayrli kech'
}

const openGenerateMaterial = () => {
  if (!userStore.isAuthenticated) {
    notificationStore.showWarning(
      'Kirish talab etiladi',
      'Material yaratish uchun tizimga kirish kerak'
    )
    router.push('/login')
    return
  }
  showGenerateModal.value = true
}

const closeGenerateModal = () => {
  showGenerateModal.value = false
  newMaterial.value = { topic: '', subject: '', difficulty: 5 }
}

const generateMaterial = async () => {
  try {
    isGenerating.value = true
    
    const response = await api.materials.generate({
      topic: newMaterial.value.topic,
      subject: newMaterial.value.subject,
      difficulty: newMaterial.value.difficulty
    })
    
    if (response.data.success) {
      notificationStore.showSuccess(
        'Mukammal!',
        'O\'quv materiali muvaffaqiyatli yaratildi'
      )
      
      // Navigate to the new material
      router.push(`/study-materials/${response.data.material.id}`)
      closeGenerateModal()
    }
  } catch (error) {
    notificationStore.showError(
      'Xatolik',
      'Material yaratishda xatolik yuz berdi'
    )
  } finally {
    isGenerating.value = false
  }
}

const getActivityIconClass = (type) => {
  const classes = {
    material: 'bg-primary-light',
    test: 'bg-success-light',
    chat: 'bg-warning-light',
    other: 'bg-surface border'
  }
  return classes[type] || classes.other
}

const getActivityIconColor = (type) => {
  const colors = {
    material: 'text-primary',
    test: 'text-success',
    chat: 'text-warning',
    other: 'text-secondary'
  }
  return colors[type] || colors.other
}

const getActivityIcon = (type) => {
  const icons = {
    material: BookOpen,
    test: CheckCircle,
    chat: MessageSquare,
    other: Clock
  }
  return icons[type] || icons.other
}

const formatTime = (timestamp) => {
  const now = new Date()
  const time = new Date(timestamp)
  const diff = now - time
  
  const minutes = Math.floor(diff / 60000)
  const hours = Math.floor(minutes / 60)
  const days = Math.floor(hours / 24)
  
  if (days > 0) return `${days} kun oldin`
  if (hours > 0) return `${hours} soat oldin`
  if (minutes > 0) return `${minutes} daqiqa oldin`
  return 'Hozir'
}

// Load dashboard data
const loadDashboardData = async () => {
  if (!userStore.isAuthenticated) return
  
  try {
    // Load user statistics
    // const statsResponse = await api.analytics.user(userStore.profile.id)
    // stats.value = statsResponse.data
    
    // Load recent activities
    // const activitiesResponse = await api.user.activities(userStore.profile.id)
    // recentActivities.value = activitiesResponse.data
    
    // Mock data for demonstration
    stats.value = {
      materialsCount: 12,
      averageScore: 85,
      aiChats: 24
    }
    
    recentActivities.value = [
      {
        id: 1,
        type: 'material',
        title: 'Yangi material yaratildi',
        description: 'Algebra asoslari - Matematika',
        timestamp: new Date(Date.now() - 1000 * 60 * 30)
      },
      {
        id: 2,
        type: 'test',
        title: 'Test yakunlandi',
        description: 'Fizika - 90% natija',
        timestamp: new Date(Date.now() - 1000 * 60 * 120)
      },
      {
        id: 3,
        type: 'chat',
        title: 'AI chat',
        description: 'Matematik masala yechish',
        timestamp: new Date(Date.now() - 1000 * 60 * 180)
      }
    ]
  } catch (error) {
    console.error('Error loading dashboard data:', error)
  }
}

onMounted(() => {
  loadDashboardData()
})
</script>

<style scoped>
.grid {
  display: grid;
}

.grid-cols-1 {
  grid-template-columns: repeat(1, minmax(0, 1fr));
}

@media (min-width: 768px) {
  .md\:grid-cols-2 {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
  
  .md\:grid-cols-3 {
    grid-template-columns: repeat(3, minmax(0, 1fr));
  }
}

@media (min-width: 1024px) {
  .lg\:grid-cols-4 {
    grid-template-columns: repeat(4, minmax(0, 1fr));
  }
}

.gap-4 {
  gap: var(--space-lg);
}

.gap-6 {
  gap: var(--space-xl);
}

.space-y-3 > * + * {
  margin-top: var(--space-sm);
}

.space-y-6 > * + * {
  margin-top: var(--space-xl);
}

.space-y-8 > * + * {
  margin-top: var(--space-2xl);
}

.space-y-4 > * + * {
  margin-top: var(--space-md);
}

.space-x-3 > * + * {
  margin-left: var(--space-sm);
}

.text-center {
  text-align: center;
}

.text-left {
  text-align: left;
}

.text-right {
  text-align: right;
}

.max-w-2xl {
  max-width: 42rem;
}

.max-w-md {
  max-width: 28rem;
}

.mx-auto {
  margin-left: auto;
  margin-right: auto;
}

.w-full {
  width: 100%;
}

.flex-1 {
  flex: 1;
}

.group:hover .group-hover\:bg-primary {
  background-color: var(--color-primary);
}

.group:hover .group-hover\:text-primary-dark {
  color: var(--color-primary-dark);
}

.group:hover .group-hover\:bg-success {
  background-color: var(--color-success);
}

.group:hover .group-hover\:text-white {
  color: white;
}

.group:hover .group-hover\:bg-warning {
  background-color: var(--color-warning);
}

.bg-primary-light {
  background-color: var(--color-primary-light);
}

.bg-success-light {
  background-color: rgba(34, 197, 94, 0.1);
}

.bg-warning-light {
  background-color: rgba(249, 115, 22, 0.1);
}

.bg-info-light {
  background-color: rgba(59, 130, 246, 0.1);
}

.text-info {
  color: #3b82f6;
}

.border {
  border: 1px solid var(--color-border);
}

.hover\:shadow-lg:hover {
  box-shadow: var(--shadow-lg);
}

.hover\:shadow-md:hover {
  box-shadow: var(--shadow-md);
}

.transition-all {
  transition-property: all;
  transition-timing-function: cubic-bezier(0.4, 0, 0.2, 1);
  transition-duration: 150ms;
}

.transition-colors {
  transition-property: color, background-color, border-color;
  transition-timing-function: cubic-bezier(0.4, 0, 0.2, 1);
  transition-duration: 150ms;
}

.transition-shadow {
  transition-property: box-shadow;
  transition-timing-function: cubic-bezier(0.4, 0, 0.2, 1);
  transition-duration: 150ms;
}

.duration-300 {
  transition-duration: 300ms;
}
</style>