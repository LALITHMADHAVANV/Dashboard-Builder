<template>
  <div class="bg-white rounded-lg shadow p-4">
    <div class="flex items-center justify-between mb-4">
      <h3 class="font-semibold text-gray-900">📅 Date Filter</h3>
      <button
        v-if="isActive"
        @click="clearFilter"
        class="text-xs px-2 py-1 bg-danger text-white rounded hover:bg-red-600"
      >
        Clear Filter
      </button>
    </div>

    <div class="space-y-3">
      <!-- Date Range Inputs -->
      <div class="grid grid-cols-2 gap-3">
        <div>
          <label class="block text-xs font-medium text-gray-700 mb-1">
            Start Date
          </label>
          <input
            v-model="startDate"
            type="date"
            class="w-full px-3 py-2 border border-gray-300 rounded text-sm focus:outline-none focus:border-primary"
          />
        </div>
        <div>
          <label class="block text-xs font-medium text-gray-700 mb-1">
            End Date
          </label>
          <input
            v-model="endDate"
            type="date"
            class="w-full px-3 py-2 border border-gray-300 rounded text-sm focus:outline-none focus:border-primary"
          />
        </div>
      </div>

      <!-- Quick Filters -->
      <div class="flex gap-1 flex-wrap">
        <button
          @click="setQuickRange('today')"
          :class="['px-2 py-1 text-xs rounded', quickRange === 'today' ? 'bg-primary text-white' : 'bg-gray-100 hover:bg-gray-200']"
        >
          Today
        </button>
        <button
          @click="setQuickRange('week')"
          :class="['px-2 py-1 text-xs rounded', quickRange === 'week' ? 'bg-primary text-white' : 'bg-gray-100 hover:bg-gray-200']"
        >
          Last 7 Days
        </button>
        <button
          @click="setQuickRange('month')"
          :class="['px-2 py-1 text-xs rounded', quickRange === 'month' ? 'bg-primary text-white' : 'bg-gray-100 hover:bg-gray-200']"
        >
          Last 30 Days
        </button>
        <button
          @click="setQuickRange('all')"
          :class="['px-2 py-1 text-xs rounded', quickRange === 'all' ? 'bg-primary text-white' : 'bg-gray-100 hover:bg-gray-200']"
        >
          All Time
        </button>
      </div>

      <!-- Apply Button -->
      <button
        @click="applyFilter"
        class="w-full px-3 py-2 bg-primary text-white rounded hover:bg-blue-600 font-medium text-sm"
      >
        ✓ Apply Filter
      </button>

      <!-- Status -->
      <div v-if="isActive" class="text-xs text-success bg-green-50 p-2 rounded">
        ✓ Filtered: {{ formatDate(startDate) }} to {{ formatDate(endDate) }}
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'

const emit = defineEmits(['filter-change'])

const startDate = ref('')
const endDate = ref('')
const quickRange = ref('')
const isActive = ref(false)

const today = new Date()
const todayStr = today.toISOString().split('T')[0]

// Set default end date to today
endDate.value = todayStr

// Set default start date to 30 days ago
const thirtyDaysAgo = new Date(today.getTime() - 30 * 24 * 60 * 60 * 1000)
startDate.value = thirtyDaysAgo.toISOString().split('T')[0]

const setQuickRange = (range) => {
  quickRange.value = range
  const today = new Date()
  const todayStr = today.toISOString().split('T')[0]

  switch (range) {
    case 'today':
      startDate.value = todayStr
      endDate.value = todayStr
      break
    case 'week':
      const weekAgo = new Date(today.getTime() - 7 * 24 * 60 * 60 * 1000)
      startDate.value = weekAgo.toISOString().split('T')[0]
      endDate.value = todayStr
      break
    case 'month':
      const monthAgo = new Date(today.getTime() - 30 * 24 * 60 * 60 * 1000)
      startDate.value = monthAgo.toISOString().split('T')[0]
      endDate.value = todayStr
      break
    case 'all':
      startDate.value = '2020-01-01'
      endDate.value = todayStr
      break
  }
}

const applyFilter = () => {
  if (!startDate.value || !endDate.value) {
    alert('Please select both start and end dates')
    return
  }

  if (new Date(startDate.value) > new Date(endDate.value)) {
    alert('Start date must be before end date')
    return
  }

  isActive.value = true
  emit('filter-change', {
    startDate: startDate.value,
    endDate: endDate.value,
  })
}

const clearFilter = () => {
  isActive.value = false
  quickRange.value = ''
  emit('filter-change', null)
}

const formatDate = (dateStr) => {
  return new Date(dateStr).toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
  })
}
</script>
