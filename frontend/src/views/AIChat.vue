<template>
  <div class="max-w-4xl mx-auto">
    <h1 class="text-3xl font-bold text-primary mb-6">AI Maslahatchi</h1>
    
    <!-- Chat Interface -->
    <div class="card h-96 mb-6">
      <div class="flex flex-col h-full">
        <div class="flex-1 overflow-y-auto space-y-4 mb-4">
          <div v-for="message in messages" :key="message.id" class="flex" :class="message.type === 'user' ? 'justify-end' : 'justify-start'">
            <div class="max-w-xs lg:max-w-md px-4 py-2 rounded-lg" :class="message.type === 'user' ? 'bg-primary text-primary-dark' : 'bg-surface border'">
              <p class="text-sm">{{ message.content }}</p>
            </div>
          </div>
        </div>
        <div class="flex gap-2">
          <input v-model="newMessage" @keyup.enter="sendMessage" placeholder="Savolingizni yozing..." class="input flex-1">
          <button @click="sendMessage" class="btn btn-primary">
            <Send :size="16" />
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Send } from 'lucide-vue-next'
import { api } from '../utils/api'

const messages = ref([
  { id: 1, type: 'ai', content: 'Salom! Men sizning AI maslahatchingizman. Qanday savolga javob berishim mumkin?' }
])
const newMessage = ref('')

const sendMessage = async () => {
  if (!newMessage.value.trim()) return
  
  const userMessage = { id: Date.now(), type: 'user', content: newMessage.value }
  messages.value.push(userMessage)
  
  const question = newMessage.value
  newMessage.value = ''
  
  try {
    const response = await api.ai.chat(question)
    const aiMessage = { 
      id: Date.now() + 1, 
      type: 'ai', 
      content: response.data.answer 
    }
    messages.value.push(aiMessage)
  } catch (error) {
    messages.value.push({
      id: Date.now() + 1,
      type: 'ai',
      content: 'Kechirasiz, javob berishda muammo yuz berdi. Iltimos, qaytadan urinib ko\'ring.'
    })
  }
}
</script>