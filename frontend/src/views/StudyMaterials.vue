<template>
  <div>
    <div class="flex items-center justify-between mb-6">
      <h1 class="text-3xl font-bold text-primary">O'quv materiallari</h1>
      <button @click="showGenerateModal = true" class="btn btn-primary">
        <Plus :size="16" />
        Yangi material
      </button>
    </div>
    
    <!-- Filters -->
    <div class="card mb-6">
      <div class="flex flex-wrap gap-4 items-center">
        <div>
          <label class="block text-sm font-medium mb-2">Fan</label>
          <select v-model="filters.subject" class="input w-48">
            <option value="">Barcha fanlar</option>
            <option value="matematika">Matematika</option>
            <option value="fizika">Fizika</option>
            <option value="kimyo">Kimyo</option>
          </select>
        </div>
        <div>
          <label class="block text-sm font-medium mb-2">Qiyinchilik</label>
          <select v-model="filters.difficulty" class="input w-32">
            <option value="">Barcha darajalar</option>
            <option v-for="i in 10" :key="i" :value="i">{{ i }}</option>
          </select>
        </div>
        <button @click="loadMaterials" class="btn btn-secondary">
          Filtrlash
        </button>
      </div>
    </div>
    
    <!-- Materials Grid -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <div v-for="material in materials" :key="material.id" class="card">
        <div class="flex items-start justify-between mb-3">
          <h3 class="font-semibold">{{ material.title }}</h3>
          <span class="bg-primary-light text-primary text-xs px-2 py-1 rounded-full">
            {{ material.difficulty_level }}/10
          </span>
        </div>
        <p class="text-sm text-secondary mb-4">{{ material.subject }}</p>
        <router-link :to="`/study-materials/${material.id}`" class="btn btn-secondary w-full">
          O'qish
        </router-link>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Plus } from 'lucide-vue-next'
import { api } from '../utils/api'

const materials = ref([])
const showGenerateModal = ref(false)
const filters = ref({
  subject: '',
  difficulty: ''
})

const loadMaterials = async () => {
  try {
    const response = await api.materials.list(filters.value)
    materials.value = response.data
  } catch (error) {
    console.error('Error loading materials:', error)
  }
}

onMounted(() => {
  loadMaterials()
})
</script>