<template>
  <header class="bg-surface border-b border-border sticky top-0 z-30 backdrop-blur bg-opacity-95">
    <div class="container">
      <div class="flex items-center justify-between h-16">
        <!-- Left section: Menu toggle + Breadcrumbs -->
        <div class="flex items-center gap-md">
          <!-- Mobile menu toggle -->
          <button
            class="btn btn-secondary p-2 md:hidden"
            @click="$emit('toggle-menu')"
            aria-label="Menyuni ochish"
          >
            <Menu :size="20" />
          </button>
          
          <!-- Breadcrumbs -->
          <nav class="hidden md:flex items-center gap-sm text-sm">
            <span class="text-secondary">Talaba-AI</span>
            <ChevronRight :size="16" class="text-secondary" />
            <span class="text-primary font-medium">{{ currentPageTitle }}</span>
          </nav>
        </div>
        
        <!-- Center section: Search -->
        <div class="hidden md:flex flex-1 max-w-md mx-8">
          <div class="relative w-full">
            <input
              type="text"
              placeholder="Qidiruv..."
              v-model="searchQuery"
              class="input w-full pl-10"
              @keyup.enter="performSearch"
            />
            <Search
              :size="18"
              class="absolute left-3 top-1/2 transform -translate-y-1/2 text-secondary"
            />
          </div>
        </div>
        
        <!-- Right section: Actions -->
        <div class="flex items-center gap-sm">
          <!-- Theme toggle -->
          <button
            class="btn btn-secondary p-2"
            @click="$emit('toggle-theme')"
            :title="themeStore.isDarkMode ? 'Kun rejimi' : 'Tun rejimi'"
          >
            <Sun v-if="themeStore.isDarkMode" :size="20" />
            <Moon v-else :size="20" />
          </button>
          
          <!-- Notifications -->
          <button
            class="btn btn-secondary p-2 relative"
            @click="showNotifications = !showNotifications"
            title="Bildirishnomalar"
          >
            <Bell :size="20" />
            <span
              v-if="notificationCount > 0"
              class="absolute -top-1 -right-1 bg-error text-white text-xs w-5 h-5 rounded-full flex items-center justify-center"
            >
              {{ notificationCount > 9 ? '9+' : notificationCount }}
            </span>
          </button>
          
          <!-- User menu -->
          <div class="relative" v-if="userStore.isAuthenticated">
            <button
              class="btn btn-secondary p-2"
              @click="showUserMenu = !showUserMenu"
              title="Foydalanuvchi menyusi"
            >
              <User :size="20" />
            </button>
            
            <!-- User dropdown -->
            <div
              v-if="showUserMenu"
              class="absolute right-0 top-12 bg-surface border border-border rounded-md shadow-lg min-w-48 z-50"
            >
              <div class="p-4 border-b border-border">
                <p class="text-sm font-medium">{{ userStore.fullName }}</p>
                <p class="text-xs text-secondary">{{ userStore.profile?.email }}</p>
              </div>
              <div class="p-2">
                <router-link
                  to="/profile"
                  class="flex items-center gap-sm p-2 text-sm hover:bg-primary-light rounded-md"
                  @click="showUserMenu = false"
                >
                  <User :size="16" />
                  Profil
                </router-link>
                <router-link
                  to="/settings"
                  class="flex items-center gap-sm p-2 text-sm hover:bg-primary-light rounded-md"
                  @click="showUserMenu = false"
                >
                  <Settings :size="16" />
                  Sozlamalar
                </router-link>
                <button
                  class="flex items-center gap-sm p-2 text-sm hover:bg-primary-light rounded-md w-full text-left"
                  @click="handleLogout"
                >
                  <LogOut :size="16" />
                  Chiqish
                </button>
              </div>
            </div>
          </div>
          
          <!-- Login/Register buttons for guests -->
          <div v-else class="flex items-center gap-sm">
            <router-link
              to="/login"
              class="btn btn-secondary text-sm"
            >
              Kirish
            </router-link>
            <router-link
              to="/register"
              class="btn btn-primary text-sm"
            >
              Ro'yxat
            </router-link>
          </div>
        </div>
      </div>
    </div>
    
    <!-- Notifications dropdown -->
    <div
      v-if="showNotifications"
      class="absolute right-4 top-16 bg-surface border border-border rounded-md shadow-lg min-w-80 max-h-96 overflow-y-auto z-40"
    >
      <div class="p-4 border-b border-border">
        <h3 class="text-sm font-medium">Bildirishnomalar</h3>
      </div>
      <div class="p-2">
        <div v-if="recentNotifications.length === 0" class="p-4 text-center text-secondary text-sm">
          Yangi bildirishnomalar yo'q
        </div>
        <div
          v-for="notification in recentNotifications"
          :key="notification.id"
          class="p-3 border-b border-border last:border-b-0"
        >
          <div class="flex items-start gap-sm">
            <div
              class="w-2 h-2 rounded-full mt-2"
              :class="getNotificationIconClass(notification.type)"
            ></div>
            <div class="flex-1">
              <p class="text-sm font-medium">{{ notification.title }}</p>
              <p class="text-xs text-secondary mt-1">{{ notification.message }}</p>
              <p class="text-xs text-secondary mt-2">{{ formatTime(notification.timestamp) }}</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </header>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRoute } from 'vue-router'
import { useThemeStore } from '../stores/theme'
import { useUserStore } from '../stores/user'
import { useNotificationStore } from '../stores/notification'
import {
  Menu,
  Search,
  Sun,
  Moon,
  Bell,
  User,
  Settings,
  LogOut,
  ChevronRight
} from 'lucide-vue-next'

defineEmits(['toggle-menu', 'toggle-theme'])

const route = useRoute()
const themeStore = useThemeStore()
const userStore = useUserStore()
const notificationStore = useNotificationStore()

// Local state
const searchQuery = ref('')
const showNotifications = ref(false)
const showUserMenu = ref(false)

// Computed
const currentPageTitle = computed(() => {
  const routeName = route.name
  const titles = {
    Home: 'Bosh sahifa',
    StudyMaterials: "O'quv materiallari",
    StudyMaterialDetail: "O'quv material",
    Tests: 'Testlar',
    TestDetail: 'Test',
    TestResult: 'Test natijasi',
    AIChat: 'AI Maslahatchi',
    Analytics: 'Tahlil',
    Profile: 'Profil',
    Login: 'Kirish',
    Register: "Ro'yxatdan o'tish",
    NotFound: 'Sahifa topilmadi'
  }
  return titles[routeName] || 'Talaba-AI'
})

const notificationCount = computed(() => {
  return notificationStore.notifications.length
})

const recentNotifications = computed(() => {
  return notificationStore.notifications.slice(0, 5)
})

// Methods
const performSearch = () => {
  if (searchQuery.value.trim()) {
    // Implement search functionality
    console.log('Searching for:', searchQuery.value)
    searchQuery.value = ''
  }
}

const handleLogout = () => {
  showUserMenu.value = false
  userStore.logout()
  // Navigate to home page
  window.location.href = '/'
}

const getNotificationIconClass = (type) => {
  const classes = {
    success: 'bg-success',
    error: 'bg-error',
    warning: 'bg-warning',
    info: 'bg-primary'
  }
  return classes[type] || classes.info
}

const formatTime = (timestamp) => {
  const now = new Date()
  const diff = now - new Date(timestamp)
  const minutes = Math.floor(diff / 60000)
  const hours = Math.floor(minutes / 60)
  const days = Math.floor(hours / 24)
  
  if (days > 0) return `${days} kun oldin`
  if (hours > 0) return `${hours} soat oldin`
  if (minutes > 0) return `${minutes} daqiqa oldin`
  return 'Hozir'
}

// Close dropdowns when clicking outside
const handleClickOutside = (event) => {
  if (!event.target.closest('.relative')) {
    showNotifications.value = false
    showUserMenu.value = false
  }
}

onMounted(() => {
  document.addEventListener('click', handleClickOutside)
})

onUnmounted(() => {
  document.removeEventListener('click', handleClickOutside)
})
</script>

<style scoped>
.sticky {
  position: sticky;
}

.backdrop-blur {
  backdrop-filter: blur(8px);
}

.bg-opacity-95 {
  background-color: rgba(255, 255, 255, 0.95);
}

[data-theme="night"] .bg-opacity-95 {
  background-color: rgba(24, 24, 27, 0.95);
}
</style>