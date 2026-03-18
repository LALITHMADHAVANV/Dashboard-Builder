<template>
  <div class="p-8">
    <div class="flex justify-between items-center mb-8">
      <div>
        <h1 class="text-3xl font-bold text-gray-900">My Dashboards</h1>
        <p class="text-gray-600 mt-1">Create and manage your dashboards</p>
      </div>
      <button
        @click="showCreateModal = true"
        class="px-6 py-3 bg-primary text-white rounded-lg hover:bg-blue-600 font-medium"
      >
        + New Dashboard
      </button>
    </div>

    <!-- Loading State -->
    <div v-if="loading" class="text-center py-12">
      <p class="text-gray-600">Loading dashboards...</p>
    </div>

    <!-- Error State -->
    <div v-if="error" class="bg-danger bg-opacity-10 text-danger p-4 rounded-lg mb-6">
      {{ error }}
    </div>

    <!-- Empty State -->
    <div v-if="!loading && dashboardStore.dashboards.length === 0" class="bg-white rounded-lg p-12 text-center">
      <p class="text-gray-600 mb-4">No dashboards yet. Create your first dashboard to get started!</p>
      <button
        @click="showCreateModal = true"
        class="px-6 py-2 bg-primary text-white rounded hover:bg-blue-600"
      >
        Create Dashboard
      </button>
    </div>

    <!-- Dashboards Grid -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <div
        v-for="dashboard in dashboardStore.dashboards"
        :key="dashboard.id"
        class="bg-white rounded-lg shadow hover:shadow-lg transition cursor-pointer group"
      >
        <div class="p-6">
          <h3 class="text-lg font-semibold text-gray-900 group-hover:text-primary">
            {{ dashboard.name }}
          </h3>
          <p class="text-gray-600 text-sm mt-2">
            {{ dashboard.description || 'No description' }}
          </p>
          <p class="text-gray-400 text-xs mt-4">
            Created {{ formatDate(dashboard.created_at) }}
          </p>
        </div>
        <div class="px-6 py-3 bg-gray-50 flex gap-2 border-t">
          <button
            @click="viewDashboard(dashboard.id)"
            class="flex-1 px-3 py-2 bg-primary text-white rounded text-sm hover:bg-blue-600"
          >
            View
          </button>
          <button
            @click="editDashboard(dashboard.id)"
            class="flex-1 px-3 py-2 bg-gray-200 text-gray-700 rounded text-sm hover:bg-gray-300"
          >
            Edit
          </button>
          <button
            @click="deleteDashboard(dashboard.id)"
            class="px-3 py-2 bg-danger bg-opacity-10 text-danger rounded text-sm hover:bg-opacity-20"
          >
            🗑️
          </button>
        </div>
      </div>
    </div>

    <!-- Create Dashboard Modal -->
    <div v-if="showCreateModal" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <div class="bg-white rounded-lg p-8 max-w-md w-full mx-4">
        <h2 class="text-2xl font-bold mb-6">Create New Dashboard</h2>
        <input
          v-model="newDashboard.name"
          type="text"
          placeholder="Dashboard name"
          class="w-full px-4 py-2 border border-gray-300 rounded-lg mb-4 focus:outline-none focus:border-primary"
        />
        <textarea
          v-model="newDashboard.description"
          placeholder="Description (optional)"
          rows="3"
          class="w-full px-4 py-2 border border-gray-300 rounded-lg mb-6 focus:outline-none focus:border-primary"
        />
        <div class="flex gap-3">
          <button
            @click="showCreateModal = false"
            class="flex-1 px-4 py-2 border border-gray-300 rounded-lg hover:bg-gray-50"
          >
            Cancel
          </button>
          <button
            @click="createNewDashboard"
            class="flex-1 px-4 py-2 bg-primary text-white rounded-lg hover:bg-blue-600"
          >
            Create
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useDashboardStore } from '@/stores/dashboard'
import { formatDate } from '@/utils/helpers'

const router = useRouter()
const dashboardStore = useDashboardStore()
const loading = ref(false)
const error = ref(null)
const showCreateModal = ref(false)
const newDashboard = ref({ name: '', description: '' })

onMounted(async () => {
  loading.value = true
  try {
    await dashboardStore.fetchDashboards()
  } catch (err) {
    error.value = 'Failed to load dashboards'
  } finally {
    loading.value = false
  }
})

const createNewDashboard = async () => {
  if (!newDashboard.value.name.trim()) {
    error.value = 'Please enter a dashboard name'
    return
  }

  try {
    const dashboard = await dashboardStore.createDashboard(
      newDashboard.value.name,
      newDashboard.value.description
    )
    showCreateModal.value = false
    newDashboard.value = { name: '', description: '' }
    error.value = null
  } catch (err) {
    error.value = 'Failed to create dashboard'
  }
}

const viewDashboard = (id) => {
  router.push({ name: 'dashboard-view', params: { id } })
}

const editDashboard = (id) => {
  router.push({ name: 'dashboard-builder', params: { id } })
}

const deleteDashboard = async (id) => {
  if (confirm('Are you sure you want to delete this dashboard?')) {
    try {
      await dashboardStore.deleteDashboard(id)
      error.value = null
    } catch (err) {
      error.value = 'Failed to delete dashboard'
    }
  }
}
</script>
