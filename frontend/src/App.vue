<template>
  <div id="app" :data-theme="themeStore.theme">
    <!-- Mobile Menu Overlay -->
    <div 
      v-if="mobileMenuOpen" 
      class="fixed inset-0 bg-black bg-opacity-50 z-40 md:hidden"
      @click="closeMobileMenu"
    ></div>
    
    <!-- Navigation Sidebar -->
    <Navigation 
      :is-mobile-open="mobileMenuOpen"
      @close-mobile="closeMobileMenu"
    />
    
    <!-- Main Content Area -->
    <div class="min-h-screen transition-all duration-300">
      <!-- Header -->
      <Header 
        @toggle-menu="toggleMobileMenu"
        @toggle-theme="themeStore.toggleTheme"
      />
      
      <!-- Page Content -->
      <main class="container py-8">
        <router-view v-slot="{ Component, route }">
          <transition
            :name="route.meta.transition || 'fade'"
            mode="out-in"
          >
            <component :is="Component" :key="route.path" />
          </transition>
        </router-view>
      </main>
    </div>
    
    <!-- Loading Overlay -->
    <LoadingOverlay v-if="loadingStore.isLoading" />
    
    <!-- Notification System -->
    <NotificationSystem />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useThemeStore } from './stores/theme'
import { useLoadingStore } from './stores/loading'
import { useNotificationStore } from './stores/notification'
import Navigation from './components/Navigation.vue'
import Header from './components/Header.vue'
import LoadingOverlay from './components/LoadingOverlay.vue'
import NotificationSystem from './components/NotificationSystem.vue'

// Stores
const themeStore = useThemeStore()
const loadingStore = useLoadingStore()
const notificationStore = useNotificationStore()

// Mobile menu state
const mobileMenuOpen = ref(false)

const toggleMobileMenu = () => {
  mobileMenuOpen.value = !mobileMenuOpen.value
}

const closeMobileMenu = () => {
  mobileMenuOpen.value = false
}

// Initialize app
onMounted(async () => {
  try {
    // Apply saved theme
    themeStore.initializeTheme()
    
    // Load user profile if logged in
    // await userStore.loadUserProfile()
    
    // Show welcome notification
    notificationStore.addNotification({
      type: 'success',
      title: 'Xush kelibsiz!',
      message: 'Talaba-AI platformasiga muvaffaqiyatli kirdingiz'
    })
  } catch (error) {
    console.error('App initialization error:', error)
    notificationStore.addNotification({
      type: 'error',
      title: 'Xatolik',
      message: 'Platformani ishga tushirishda xatolik yuz berdi'
    })
  }
})
</script>

<style scoped>
/* Page Transitions */
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.3s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

.slide-left-enter-active,
.slide-left-leave-active {
  transition: transform 0.3s ease;
}

.slide-left-enter-from {
  transform: translateX(100%);
}

.slide-left-leave-to {
  transform: translateX(-100%);
}

.slide-right-enter-active,
.slide-right-leave-active {
  transition: transform 0.3s ease;
}

.slide-right-enter-from {
  transform: translateX(-100%);
}

.slide-right-leave-to {
  transform: translateX(100%);
}
</style>