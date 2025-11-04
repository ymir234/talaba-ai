<template>
  <nav class="nav" :class="{ 'mobile-open': isMobileOpen }">
    <!-- Logo -->
    <div class="flex items-center gap-md mb-8">
      <div class="w-10 h-10 bg-primary-color rounded-md flex items-center justify-center">
        <BookOpen :size="24" class="text-primary-dark" />
      </div>
      <div>
        <h1 class="text-xl font-bold text-primary">Talaba-AI</h1>
        <p class="text-sm text-secondary">Ta'lim Platformasi</p>
      </div>
    </div>
    
    <!-- Navigation Menu -->
    <ul class="space-y-2">
      <li v-for="item in menuItems" :key="item.name">
        <router-link
          :to="item.path"
          class="nav-item"
          :class="{ active: $route.path === item.path }"
          @click="$emit('close-mobile')"
        >
          <component :is="item.icon" :size="20" />
          <span>{{ item.label }}</span>
          <span v-if="item.badge" class="ml-auto bg-primary text-primary-dark text-xs px-2 py-1 rounded-full">
            {{ item.badge }}
          </span>
        </router-link>
      </li>
    </ul>
    
    <!-- User Profile Section -->
    <div class="absolute bottom-4 left-4 right-4" v-if="userStore.isAuthenticated">
      <div class="bg-surface border rounded-md p-4">
        <div class="flex items-center gap-sm">
          <div class="w-8 h-8 bg-primary rounded-full flex items-center justify-center">
            <User :size="16" class="text-primary-dark" />
          </div>
          <div class="flex-1 min-w-0">
            <p class="text-sm font-medium text-primary truncate">
              {{ userStore.fullName }}
            </p>
            <p class="text-xs text-secondary">
              {{ getRoleDisplay(userStore.userRole) }}
            </p>
          </div>
        </div>
      </div>
    </div>
  </nav>
</template>

<script setup>
import { computed } from 'vue'
import { useUserStore } from '../stores/user'
import {
  Home,
  BookOpen,
  FileText,
  Brain,
  BarChart3,
  User,
  Settings,
  LogOut,
  TestTube,
  MessageSquare
} from 'lucide-vue-next'

const props = defineProps({
  isMobileOpen: {
    type: Boolean,
    default: false
  }
})

defineEmits(['close-mobile'])

const userStore = useUserStore()

const getRoleDisplay = (role) => {
  const roleMap = {
    student: 'Talaba',
    teacher: "O'qituvchi",
    applicant: 'Abituriyent'
  }
  return roleMap[role] || role
}

const menuItems = computed(() => {
  const items = [
    {
      name: 'home',
      path: '/',
      label: 'Bosh sahifa',
      icon: Home
    },
    {
      name: 'study-materials',
      path: '/study-materials',
      label: "O'quv materiallari",
      icon: BookOpen
    },
    {
      name: 'tests',
      path: '/tests',
      label: 'Testlar',
      icon: TestTube
    },
    {
      name: 'ai-chat',
      path: '/ai-chat',
      label: 'AI Maslahatchi',
      icon: MessageSquare,
      badge: 'AI'
    }
  ]
  
  // Add teacher-only items
  if (userStore.isTeacher) {
    items.splice(-1, 0, {
      name: 'analytics',
      path: '/analytics',
      label: 'Tahlil',
      icon: BarChart3
    })
  }
  
  // Add user items at the end
  items.push(
    {
      name: 'profile',
      path: '/profile',
      label: 'Profil',
      icon: User
    },
    {
      name: 'settings',
      path: '/settings',
      label: 'Sozlamalar',
      icon: Settings
    }
  )
  
  return items
})
</script>

<style scoped>
.nav {
  position: fixed;
  left: 0;
  top: 0;
  height: 100vh;
  background-color: var(--color-bg-primary);
  border-right: 1px solid var(--color-border);
  padding: var(--space-lg);
  z-index: 50;
  transition: transform var(--transition-normal);
}

@media (max-width: 768px) {
  .nav {
    transform: translateX(-100%);
  }
  
  .nav.mobile-open {
    transform: translateX(0);
  }
}

.space-y-2 > * + * {
  margin-top: var(--space-sm);
}

.min-w-0 {
  min-width: 0;
}

.truncate {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.w-10 {
  width: 2.5rem;
}

.h-10 {
  height: 2.5rem;
}

.w-8 {
  width: 2rem;
}

.h-8 {
  height: 2rem;
}
</style>