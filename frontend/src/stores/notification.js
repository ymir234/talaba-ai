import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useNotificationStore = defineStore('notification', () => {
  // State
  const notifications = ref([])
  const maxNotifications = ref(5)
  
  // Actions
  const addNotification = (notification) => {
    const newNotification = {
      id: generateId(),
      type: notification.type || 'info', // 'success', 'error', 'warning', 'info'
      title: notification.title || '',
      message: notification.message || '',
      duration: notification.duration || 5000, // Auto dismiss duration in ms
      persistent: notification.persistent || false, // Don't auto dismiss
      actions: notification.actions || [], // Custom actions
      timestamp: new Date(),
      ...notification
    }
    
    notifications.value.unshift(newNotification)
    
    // Limit notifications
    if (notifications.value.length > maxNotifications.value) {
      notifications.value = notifications.value.slice(0, maxNotifications.value)
    }
    
    // Auto dismiss if not persistent
    if (!newNotification.persistent && newNotification.duration > 0) {
      setTimeout(() => {
        removeNotification(newNotification.id)
      }, newNotification.duration)
    }
    
    return newNotification.id
  }
  
  const removeNotification = (id) => {
    const index = notifications.value.findIndex(n => n.id === id)
    if (index > -1) {
      notifications.value.splice(index, 1)
    }
  }
  
  const clearAllNotifications = () => {
    notifications.value = []
  }
  
  const clearNotificationsByType = (type) => {
    notifications.value = notifications.value.filter(n => n.type !== type)
  }
  
  // Convenience methods
  const showSuccess = (title, message, options = {}) => {
    return addNotification({
      type: 'success',
      title,
      message,
      ...options
    })
  }
  
  const showError = (title, message, options = {}) => {
    return addNotification({
      type: 'error',
      title,
      message,
      duration: 8000, // Errors stay longer
      ...options
    })
  }
  
  const showWarning = (title, message, options = {}) => {
    return addNotification({
      type: 'warning',
      title,
      message,
      duration: 6000,
      ...options
    })
  }
  
  const showInfo = (title, message, options = {}) => {
    return addNotification({
      type: 'info',
      title,
      message,
      ...options
    })
  }
  
  const showConfirm = (title, message, onConfirm, onCancel, options = {}) => {
    return addNotification({
      type: 'info',
      title,
      message,
      persistent: true,
      actions: [
        {
          label: 'Bekor qilish',
          action: () => {
            removeNotification(id)
            onCancel && onCancel()
          },
          style: 'secondary'
        },
        {
          label: 'Tasdiqlash',
          action: () => {
            removeNotification(id)
            onConfirm && onConfirm()
          },
          style: 'primary'
        }
      ],
      ...options
    })
  }
  
  // Generate unique ID
  const generateId = () => {
    return Date.now().toString(36) + Math.random().toString(36).substr(2)
  }
  
  return {
    // State
    notifications,
    
    // Actions
    addNotification,
    removeNotification,
    clearAllNotifications,
    clearNotificationsByType,
    
    // Convenience methods
    showSuccess,
    showError,
    showWarning,
    showInfo,
    showConfirm
  }
})