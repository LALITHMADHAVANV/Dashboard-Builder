<template>
  <div class="p-8">
    <div class="flex items-center justify-between gap-4 mb-6">
      <router-link to="/dashboards" class="text-primary hover:underline">
        ← Back to Dashboards
      </router-link>
      <router-link
        :to="{ name: 'dashboard-builder', params: { id } }"
        class="px-4 py-2 bg-primary text-white rounded hover:bg-blue-600"
      >
        ⚙️ Configure
      </router-link>
    </div>

    <div v-if="loading" class="text-center py-12">
      <p class="text-gray-600">Loading dashboard...</p>
    </div>

    <div v-else-if="currentDashboard" class="space-y-6">
      <div class="bg-white rounded-lg shadow p-6">
        <h1 class="text-3xl font-bold text-gray-900">{{ currentDashboard.name }}</h1>
        <p class="text-gray-600 mt-1">{{ currentDashboard.description || 'No description' }}</p>
      </div>

      <!-- Date Filter -->
      <DateFilter @filter-change="handleFilterChange" />

      <!-- Widgets Grid -->
      <div v-if="widgets.length === 0" class="bg-white rounded-lg shadow p-12 text-center">
        <p class="text-gray-600 mb-4">No widgets configured yet</p>
        <router-link
          :to="{ name: 'dashboard-builder', params: { id } }"
          class="px-6 py-2 bg-primary text-white rounded hover:bg-blue-600"
        >
          Configure Dashboard
        </router-link>
      </div>

      <div v-else class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        <div
          v-for="widget in widgets"
          :key="widget.id"
          class="bg-white rounded-lg shadow p-6 hover:shadow-lg transition group relative"
        >
          <!-- Widget Header -->
          <div class="flex justify-between items-start mb-4">
            <div>
              <h3 class="font-semibold text-gray-900">{{ widget.title }}</h3>
              <p class="text-xs text-gray-600">{{ capitalizeType(widget.widget_type) }}</p>
            </div>
            <button
              @click="openWidgetSettings(widget)"
              class="opacity-0 group-hover:opacity-100 transition p-2 hover:bg-gray-100 rounded"
              title="Widget Settings"
            >
              ⚙️
            </button>
          </div>

          <!-- Widget Content -->
          <div class="min-h-64">
            <div v-if="['bar', 'line', 'pie'].includes(widget.widget_type)" class="bg-gray-100 rounded p-4 text-center text-gray-500">
              📊 {{ capitalizeType(widget.widget_type) }}
            </div>
            <div v-else-if="widget.widget_type === 'table'" class="bg-gray-100 rounded p-4 text-center text-gray-500">
              📋 Table Widget
            </div>
            <div v-else-if="widget.widget_type === 'kpi'" class="bg-gray-100 rounded p-4 text-center text-gray-500">
              🎯 KPI Card
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Widget Settings Modal -->
    <div
      v-if="selectedWidget && showSettings"
      class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4"
    >
      <div class="bg-white rounded-lg max-w-md w-full max-h-96 overflow-y-auto">
        <WidgetSettingsPanel
          :widget="selectedWidget"
          @close="showSettings = false"
          @save="saveWidgetSettings"
        />
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useDashboardStore } from '@/stores/dashboard'
import { useDataStore } from '@/stores/data'
import DateFilter from '@/components/DateFilter.vue'
import WidgetSettingsPanel from '@/components/WidgetSettingsPanel.vue'

const props = defineProps({
  id: {
    type: [String, Number],
    required: true,
  },
})

const dashboardStore = useDashboardStore()
const dataStore = useDataStore()
const loading = ref(false)
const showSettings = ref(false)
const selectedWidget = ref(null)
const dateFilter = ref(null)

const currentDashboard = computed(() =>
  dashboardStore.dashboards.find(d => d.id === parseInt(props.id))
)

const widgets = computed(() =>
  dashboardStore.widgets.filter(w => w.dashboard_id === parseInt(props.id))
)

onMounted(async () => {
  loading.value = true
  try {
    if (!dashboardStore.dashboards.length) {
      await dashboardStore.fetchDashboards()
    }
    await dashboardStore.fetchWidgets(parseInt(props.id))
    if (!dataStore.orders || dataStore.orders.length === 0) {
      await dataStore.fetchOrders()
    }
  } finally {
    loading.value = false
  }
})

const handleFilterChange = (filter) => {
  dateFilter.value = filter
}

const openWidgetSettings = (widget) => {
  selectedWidget.value = widget
  showSettings.value = true
}

const saveWidgetSettings = (settings) => {
  console.log('Widget settings saved:', settings)
  selectedWidget.value = null
  showSettings.value = false
}

const capitalizeType = (type) => {
  return type
    .split('_')
    .map((word) => word.charAt(0).toUpperCase() + word.slice(1))
    .join(' ')
}
</script>
