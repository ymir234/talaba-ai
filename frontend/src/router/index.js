import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '../stores/user'
import { useNotificationStore } from '../stores/notification'

// Lazy-loaded views
const Home = () => import('../views/Home.vue')
const Profile = () => import('../views/Profile.vue')
const StudyMaterials = () => import('../views/StudyMaterials.vue')
const StudyMaterialDetail = () => import('../views/StudyMaterialDetail.vue')
const Tests = () => import('../views/Tests.vue')
const TestDetail = () => import('../views/TestDetail.vue')
const TestResult = () => import('../views/TestResult.vue')
const AIChat = () => import('../views/AIChat.vue')
const Analytics = () => import('../views/Analytics.vue')
const Login = () => import('../views/Login.vue')
const Register = () => import('../views/Register.vue')
const NotFound = () => import('../views/NotFound.vue')

const routes = [
  {
    path: '/',
    name: 'Home',
    component: Home,
    meta: {
      title: 'Bosh sahifa',
      requiresAuth: false,
      transition: 'fade'
    }
  },
  {
    path: '/login',
    name: 'Login',
    component: Login,
    meta: {
      title: 'Kirish',
      requiresGuest: true,
      transition: 'slide-left'
    }
  },
  {
    path: '/register',
    name: 'Register',
    component: Register,
    meta: {
      title: 'Ro\'yxatdan o\'tish',
      requiresGuest: true,
      transition: 'slide-right'
    }
  },
  {
    path: '/profile',
    name: 'Profile',
    component: Profile,
    meta: {
      title: 'Profil',
      requiresAuth: true,
      transition: 'fade'
    }
  },
  {
    path: '/study-materials',
    name: 'StudyMaterials',
    component: StudyMaterials,
    meta: {
      title: 'O\'quv materiallari',
      requiresAuth: true,
      transition: 'fade'
    }
  },
  {
    path: '/study-materials/:id',
    name: 'StudyMaterialDetail',
    component: StudyMaterialDetail,
    meta: {
      title: 'O\'quv material',
      requiresAuth: true,
      transition: 'fade'
    }
  },
  {
    path: '/tests',
    name: 'Tests',
    component: Tests,
    meta: {
      title: 'Testlar',
      requiresAuth: true,
      transition: 'fade'
    }
  },
  {
    path: '/tests/:id',
    name: 'TestDetail',
    component: TestDetail,
    meta: {
      title: 'Test',
      requiresAuth: true,
      transition: 'fade'
    }
  },
  {
    path: '/test-result/:resultId',
    name: 'TestResult',
    component: TestResult,
    meta: {
      title: 'Test natijasi',
      requiresAuth: true,
      transition: 'fade'
    }
  },
  {
    path: '/ai-chat',
    name: 'AIChat',
    component: AIChat,
    meta: {
      title: 'AI Maslahatchi',
      requiresAuth: true,
      transition: 'fade'
    }
  },
  {
    path: '/analytics',
    name: 'Analytics',
    component: Analytics,
    meta: {
      title: 'Tahlil',
      requiresAuth: true,
      transition: 'fade'
    }
  },
  {
    path: '/:pathMatch(.*)*',
    name: 'NotFound',
    component: NotFound,
    meta: {
      title: 'Sahifa topilmadi',
      requiresAuth: false,
      transition: 'fade'
    }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) {
      return savedPosition
    } else if (to.hash) {
      return {
        el: to.hash,
        behavior: 'smooth'
      }
    } else {
      return { top: 0 }
    }
  }
})

// Navigation Guards
router.beforeEach(async (to, from, next) => {
  const userStore = useUserStore()
  const notificationStore = useNotificationStore()
  
  // Set page title
  if (to.meta.title) {
    document.title = `${to.meta.title} - Talaba-AI`
  }
  
  // Check authentication
  const requiresAuth = to.matched.some(record => record.meta.requiresAuth)
  const requiresGuest = to.matched.some(record => record.meta.requiresGuest)
  
  if (requiresAuth && !userStore.isAuthenticated) {
    notificationStore.addNotification({
      type: 'warning',
      title: 'Kirish talab etiladi',
      message: 'Bu sahifani ko\'rish uchun tizimga kiring'
    })
    next({
      name: 'Login',
      query: { redirect: to.fullPath }
    })
    return
  }
  
  if (requiresGuest && userStore.isAuthenticated) {
    notificationStore.addNotification({
      type: 'info',
      title: 'E\'tibor',
      message: 'Siz allaqachon tizimga kiritgansiz'
    })
    next({ name: 'Home' })
    return
  }
  
  // Load user profile if authenticated and visiting protected route
  if (requiresAuth && userStore.isAuthenticated && !userStore.profile) {
    try {
      await userStore.loadUserProfile()
    } catch (error) {
      console.error('Failed to load user profile:', error)
      notificationStore.addNotification({
        type: 'error',
        title: 'Xatolik',
        message: 'Foydalanuvchi ma\'lumotlarini yuklashda xatolik yuz berdi'
      })
    }
  }
  
  next()
})

// After navigation
router.afterEach((to, from) => {
  // Close mobile menu after navigation
  const app = document.getElementById('app')
  if (app) {
    app.classList.remove('mobile-menu-open')
  }
  
  // Track page views (analytics)
  if (typeof gtag !== 'undefined') {
    gtag('config', 'GA_MEASUREMENT_ID', {
      page_title: to.meta.title,
      page_location: window.location.href,
      page_path: to.path
    })
  }
})

export default router