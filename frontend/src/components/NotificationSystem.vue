<template>
  <div class="fixed top-20 right-4 z-40 space-y-3 max-w-sm">
    <transition-group name="notification" tag="div">
      <div
        v-for="notification in visibleNotifications"
        :key="notification.id"
        class="bg-surface border border-border rounded-md shadow-lg p-4 animate-slide-in"
        :class="getNotificationClasses(notification)"
      >
        <div class="flex items-start gap-3">
          <!-- Icon -->
          <div class="flex-shrink-0 mt-0.5">
            <CheckCircle v-if="notification.type === 'success'" :size="20" class="text-success" />
            <XCircle v-else-if="notification.type === 'error'" :size="20" class="text-error" />
            <AlertTriangle v-else-if="notification.type === 'warning'" :size="20" class="text-warning" />
            <Info v-else :size="20" class="text-primary" />
          </div>
          
          <!-- Content -->
          <div class="flex-1 min-w-0">
            <h4 class="text-sm font-medium text-primary" v-if="notification.title">
              {{ notification.title }}
            </h4>
            <p class="text-sm text-secondary mt-1" :class="{ 'mt-0': !notification.title }">
              {{ notification.message }}
            </p>
            
            <!-- Actions -->
            <div v-if="notification.actions && notification.actions.length > 0" class="flex gap-2 mt-3">
              <button
                v-for="action in notification.actions"
                :key="action.label"
                class="text-xs px-3 py-1 rounded border"
                :class="getActionClasses(action.style)"
                @click="handleAction(action, notification.id)"
              >
                {{ action.label }}
              </button>
            </div>
          </div>
          
          <!-- Close button -->
          <button
            class="flex-shrink-0 text-secondary hover:text-primary transition-colors"
            @click="removeNotification(notification.id)"
            :aria-label="'Bildirishnomani yopish: ' + (notification.title || notification.message)"
          >
            <X :size="16" />
          </button>
        </div>
      </div>
    </transition-group>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useNotificationStore } from '../stores/notification'
import {
  CheckCircle,
  XCircle,
  AlertTriangle,
  Info,
  X
} from 'lucide-vue-next'

const notificationStore = useNotificationStore()

// Computed
const visibleNotifications = computed(() => {
  return notificationStore.notifications.slice(0, 5) // Show max 5 notifications
})

// Methods
const removeNotification = (id) => {
  notificationStore.removeNotification(id)
}

const handleAction = (action, notificationId) => {
  // Execute the action
  if (typeof action.action === 'function') {
    action.action()
  }
  // Remove notification after action
  removeNotification(notificationId)
}

const getNotificationClasses = (notification) => {
  const baseClasses = 'relative overflow-hidden'
  
  // Add color coding to the left border
  const colorClasses = {
    success: 'border-l-success',
    error: 'border-l-error', 
    warning: 'border-l-warning',
    info: 'border-l-primary'
  }
  
  return `${baseClasses} ${colorClasses[notification.type] || colorClasses.info}`
}

const getActionClasses = (style) => {
  const styles = {
    primary: 'bg-primary text-primary-dark border-primary hover:bg-primary-dark hover:text-primary',
    secondary: 'bg-surface text-primary border-primary hover:bg-primary-light',
    danger: 'bg-error text-white border-error hover:bg-error-dark'
  }
  
  return styles[style] || styles.secondary
}
</script>

<style scoped>
/* Notification animations */
.notification-enter-active,
.notification-leave-active {
  transition: all 0.3s ease-out;
}

.notification-enter-from {
  opacity: 0;
  transform: translateX(100%);
}

.notification-leave-to {
  opacity: 0;
  transform: translateX(100%);
}

.notification-move {
  transition: transform 0.3s ease-out;
}

.animate-slide-in {
  animation: slideIn 0.3s ease-out;
}

@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateX(100%);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

/* Border color classes */
.border-l-success {
  border-left: 4px solid var(--color-success);
}

.border-l-error {
  border-left: 4px solid var(--color-error);
}

.border-l-warning {
  border-left: 4px solid var(--color-warning);
}

.border-l-primary {
  border-left: 4px solid var(--color-primary);
}

/* Responsive adjustments */
@media (max-width: 640px) {
  .fixed.top-20.right-4 {
    top: 1rem;
    right: 1rem;
    left: 1rem;
    max-width: none;
  }
}
</style>