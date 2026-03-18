<template>
  <div class="p-8">
    <div class="flex items-center justify-between gap-4 mb-6">
      <router-link to="/dashboards" class="text-primary hover:underline">
        ← Back to Dashboards
      </router-link>
      <div class="flex gap-2">
        <button
          @click="saveDashboard"
          class="px-4 py-2 bg-success text-white rounded hover:bg-green-600"
        >
          💾 Save
        </button>
      </div>
    </div>

    <div v-if="loading" class="text-center py-12">
      <p class="text-gray-600">Loading dashboard builder...</p>
    </div>

    <div v-else-if="currentDashboard" class="space-y-6">
      <div class="bg-white rounded-lg shadow p-6">
        <h1 class="text-3xl font-bold text-gray-900">{{ currentDashboard.name }}</h1>
        <input
          v-model="currentDashboard.description"
          type="text"
          placeholder="Dashboard description"
          class="mt-2 px-4 py-2 border border-gray-300 rounded w-full focus:outline-none focus:border-primary"
        />
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-4 gap-6">
        <!-- Builder Panel -->
        <div class="lg:col-span-3">
          <div class="bg-white rounded-lg shadow p-6">
            <h2 class="text-lg font-semibold mb-4">Dashboard Canvas</h2>
            <div
              @dragover.prevent="dragOver = true"
              @dragleave="dragOver = false"
              @drop.prevent="handleDrop"
              :class="[
                'bg-gray-100 rounded p-6 min-h-96 transition',
                dragOver ? 'bg-blue-50 border-2 border-primary' : ''
              ]"
            >
              <div class="grid grid-cols-12 gap-2">
                <!-- Placeholder grid -->
                <div
                  v-for="i in 12"
                  :key="`col-${i}`"
                  class="bg-white bg-opacity-50 rounded text-center text-xs text-gray-400 py-2"
                >
                  Col {{ i }}
                </div>
              </div>
              <div v-if="widgets.length === 0" class="text-center py-12 text-gray-400">
                <p>🎯 Drag charts from the sidebar to build your dashboard</p>
              </div>
              <div v-else class="mt-6 space-y-3">
                <div
                  v-for="widget in widgets"
                  :key="widget.id"
                  class="bg-white rounded p-4 border-l-4 border-primary shadow hover:shadow-md transition"
                >
                  <div class="flex justify-between items-start">
                    <div>
                      <h3 class="font-semibold text-gray-900">{{ widget.title }}</h3>
                      <p class="text-sm text-gray-600">{{ widget.widget_type }}</p>
                    </div>
                    <button
                      @click="deleteWidget(widget.id)"
                      class="text-danger hover:text-red-700 font-bold"
                    >
                      ✕
                    </button>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Config Panel -->
        <div class="bg-white rounded-lg shadow p-6 h-fit sticky top-8">
          <h2 class="text-lg font-semibold mb-4">📊 Chart Types</h2>
          <p class="text-xs text-gray-600 mb-4">Drag a chart type to the canvas →</p>
          <div class="space-y-2">
            <div
              v-for="chartType in chartTypes"
              :key="chartType.id"
              draggable="true"
              @dragstart="dragStart(chartType)"
              class="p-3 border-2 border-gray-300 rounded cursor-move hover:border-primary hover:bg-blue-50 transition font-medium text-center select-none"
            >
              {{ chartType.icon }} {{ chartType.name }}
            </div>
          </div>
          
          <div class="mt-6 pt-4 border-t">
            <h3 class="text-sm font-semibold mb-3">Quick Add:</h3>
            <button
              @click="addWidgetQuick"
              class="w-full px-3 py-2 bg-primary text-white rounded text-sm hover:bg-blue-600 transition"
            >
              ➕ Add Default Chart
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useDashboardStore } from '@/stores/dashboard'

const props = defineProps({
  id: {
    type: [String, Number],
    required: true,
  },
})

const dashboardStore = useDashboardStore()
const loading = ref(false)
const dragOver = ref(false)
const draggedChart = ref(null)

const chartTypes = ref([
  { id: 'bar', name: 'Bar Chart', icon: '📊' },
  { id: 'line', name: 'Line Chart', icon: '📈' },
  { id: 'pie', name: 'Pie Chart', icon: '🥧' },
  { id: 'table', name: 'Table', icon: '📋' },
  { id: 'kpi', name: 'KPI Card', icon: '🎯' },
])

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
  } finally {
    loading.value = false
  }
})

const dragStart = (chartType) => {
  draggedChart.value = chartType
}

const handleDrop = async () => {
  dragOver.value = false
  if (!draggedChart.value) return

  const title = prompt(`Enter title for ${draggedChart.value.name}:`)
  if (title) {
    try {
      await dashboardStore.createWidget(parseInt(props.id), {
        widget_type: draggedChart.value.id,
        title: title,
        layout: { x: 0, y: 0, width: 4, height: 4 },
      })
      draggedChart.value = null
    } catch (err) {
      alert('Failed to add widget')
    }
  }
}

const addWidgetQuick = async () => {
  const title = `Chart ${widgets.value.length + 1}`
  try {
    await dashboardStore.createWidget(parseInt(props.id), {
      widget_type: 'bar',
      title: title,
      layout: { x: 0, y: 0, width: 4, height: 4 },
    })
  } catch (err) {
    alert('Failed to add widget')
  }
}

const deleteWidget = async (id) => {
  if (confirm('Delete this widget?')) {
    try {
      await dashboardStore.deleteWidget(id)
    } catch (err) {
      alert('Failed to delete widget')
    }
  }
}

const saveDashboard = async () => {
  try {
    await dashboardStore.updateDashboard(
      parseInt(props.id),
      currentDashboard.value.name,
      currentDashboard.value.description
    )
    alert('Dashboard saved!')
  } catch (err) {
    alert('Failed to save dashboard')
  }
}
</script>
