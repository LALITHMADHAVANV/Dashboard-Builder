<template>
  <div v-if="widget" class="bg-white rounded-lg shadow p-6">
    <div class="flex justify-between items-center mb-4">
      <h3 class="text-lg font-semibold">⚙️ Widget Settings</h3>
      <button
        @click="$emit('close')"
        class="text-gray-400 hover:text-gray-600"
      >
        ✕
      </button>
    </div>

    <div class="space-y-4">
      <!-- Widget Title -->
      <div>
        <label class="block text-sm font-medium text-gray-700 mb-1">
          Widget Title
        </label>
        <input
          v-model="settings.title"
          type="text"
          class="w-full px-3 py-2 border border-gray-300 rounded focus:outline-none focus:border-primary"
        />
      </div>

      <!-- Widget Type (Read-only) -->
      <div>
        <label class="block text-sm font-medium text-gray-700 mb-1">
          Widget Type
        </label>
        <input
          :value="capitalizeType(widget.widget_type)"
          type="text"
          disabled
          class="w-full px-3 py-2 border border-gray-300 rounded bg-gray-50"
        />
      </div>

      <!-- Description -->
      <div>
        <label class="block text-sm font-medium text-gray-700 mb-1">
          Description
        </label>
        <textarea
          v-model="settings.description"
          rows="2"
          class="w-full px-3 py-2 border border-gray-300 rounded focus:outline-none focus:border-primary"
          placeholder="Optional description"
        />
      </div>

      <hr class="my-4" />

      <!-- Size Settings -->
      <div class="grid grid-cols-2 gap-4">
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">
            Width (Columns)
          </label>
          <input
            v-model.number="settings.width"
            type="number"
            min="1"
            max="12"
            class="w-full px-3 py-2 border border-gray-300 rounded focus:outline-none focus:border-primary"
          />
        </div>
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">
            Height (Rows)
          </label>
          <input
            v-model.number="settings.height"
            type="number"
            min="1"
            class="w-full px-3 py-2 border border-gray-300 rounded focus:outline-none focus:border-primary"
          />
        </div>
      </div>

      <hr class="my-4" />

      <!-- Chart Settings -->
      <template v-if="isChartWidget">
        <!-- X-Axis Data -->
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">
            X-Axis Data
          </label>
          <select
            v-model="settings.xAxisData"
            class="w-full px-3 py-2 border border-gray-300 rounded focus:outline-none focus:border-primary"
          >
            <option value="">Select X-Axis</option>
            <option v-for="field in dataFields" :key="field" :value="field">
              {{ field }}
            </option>
          </select>
        </div>

        <!-- Y-Axis Data -->
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">
            Y-Axis Data
          </label>
          <select
            v-model="settings.yAxisData"
            class="w-full px-3 py-2 border border-gray-300 rounded focus:outline-none focus:border-primary"
          >
            <option value="">Select Y-Axis</option>
            <option v-for="field in dataFields" :key="field" :value="field">
              {{ field }}
            </option>
          </select>
        </div>

        <!-- Chart Color -->
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">
            Chart Color (Hex)
          </label>
          <div class="flex gap-2">
            <input
              v-model="settings.chartColor"
              type="color"
              class="w-12 h-10 border border-gray-300 rounded cursor-pointer"
            />
            <input
              v-model="settings.chartColor"
              type="text"
              placeholder="#54bd95"
              class="flex-1 px-3 py-2 border border-gray-300 rounded focus:outline-none focus:border-primary font-mono text-sm"
            />
          </div>
        </div>

        <!-- Data Labels -->
        <div class="flex items-center gap-3">
          <input
            v-model="settings.showDataLabels"
            type="checkbox"
            id="dataLabels"
            class="rounded"
          />
          <label for="dataLabels" class="text-sm font-medium text-gray-700">
            Show Data Labels
          </label>
        </div>
      </template>

      <!-- Pie Chart Settings -->
      <template v-if="widget.widget_type === 'pie'">
        <!-- Legend -->
        <div class="flex items-center gap-3">
          <input
            v-model="settings.showLegend"
            type="checkbox"
            id="legend"
            class="rounded"
          />
          <label for="legend" class="text-sm font-medium text-gray-700">
            Show Legend
          </label>
        </div>

        <!-- Data Field -->
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">
            Data Field
          </label>
          <select
            v-model="settings.pieDataField"
            class="w-full px-3 py-2 border border-gray-300 rounded focus:outline-none focus:border-primary"
          >
            <option value="">Select Field</option>
            <option v-for="field in dataFields" :key="field" :value="field">
              {{ field }}
            </option>
          </select>
        </div>
      </template>

      <!-- KPI Settings -->
      <template v-if="widget.widget_type === 'kpi'">
        <!-- Metric Selection -->
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">
            Select Metric
          </label>
          <select
            v-model="settings.kpiMetric"
            class="w-full px-3 py-2 border border-gray-300 rounded focus:outline-none focus:border-primary"
          >
            <option value="">Select metric</option>
            <option v-for="field in dataFields" :key="field" :value="field">
              {{ field }}
            </option>
          </select>
        </div>

        <!-- Aggregation -->
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">
            Aggregation
          </label>
          <select
            v-model="settings.aggregation"
            class="w-full px-3 py-2 border border-gray-300 rounded focus:outline-none focus:border-primary"
          >
            <option value="Sum">Sum</option>
            <option value="Average">Average</option>
            <option value="Count">Count</option>
          </select>
        </div>

        <!-- Data Format -->
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">
            Data Format
          </label>
          <select
            v-model="settings.dataFormat"
            class="w-full px-3 py-2 border border-gray-300 rounded focus:outline-none focus:border-primary"
          >
            <option value="Number">Number</option>
            <option value="Currency">Currency</option>
          </select>
        </div>

        <!-- Decimal Precision -->
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">
            Decimal Precision
          </label>
          <input
            v-model.number="settings.decimalPrecision"
            type="number"
            min="0"
            max="5"
            class="w-full px-3 py-2 border border-gray-300 rounded focus:outline-none focus:border-primary"
          />
        </div>
      </template>

      <!-- Table Settings -->
      <template v-if="widget.widget_type === 'table'">
        <!-- Column Selection -->
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-2">
            Columns to Display
          </label>
          <div class="space-y-2 max-h-40 overflow-y-auto border border-gray-300 rounded p-2">
            <div v-for="field in dataFields" :key="field" class="flex items-center gap-2">
              <input
                :checked="settings.selectedColumns.includes(field)"
                @change="toggleColumn(field)"
                type="checkbox"
                :id="`col-${field}`"
                class="rounded"
              />
              <label :for="`col-${field}`" class="text-sm">{{ field }}</label>
            </div>
          </div>
        </div>

        <!-- Sort By -->
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">
            Sort By
          </label>
          <select
            v-model="settings.sortBy"
            class="w-full px-3 py-2 border border-gray-300 rounded focus:outline-none focus:border-primary"
          >
            <option value="">Default</option>
            <option v-for="field in dataFields" :key="field" :value="field">
              {{ field }}
            </option>
          </select>
        </div>

        <!-- Sort Order -->
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">
            Sort Order
          </label>
          <select
            v-model="settings.sortOrder"
            class="w-full px-3 py-2 border border-gray-300 rounded focus:outline-none focus:border-primary"
          >
            <option value="asc">Ascending</option>
            <option value="desc">Descending</option>
          </select>
        </div>

        <!-- Pagination -->
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">
            Rows Per Page
          </label>
          <select
            v-model.number="settings.rowsPerPage"
            class="w-full px-3 py-2 border border-gray-300 rounded focus:outline-none focus:border-primary"
          >
            <option value="5">5</option>
            <option value="10">10</option>
            <option value="15">15</option>
            <option value="20">20</option>
          </select>
        </div>

        <!-- Font Size -->
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">
            Font Size (px)
          </label>
          <input
            v-model.number="settings.fontSize"
            type="number"
            min="12"
            max="18"
            class="w-full px-3 py-2 border border-gray-300 rounded focus:outline-none focus:border-primary"
          />
        </div>

        <!-- Header Background Color -->
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">
            Header Background (Hex)
          </label>
          <div class="flex gap-2">
            <input
              v-model="settings.headerBgColor"
              type="color"
              class="w-12 h-10 border border-gray-300 rounded cursor-pointer"
            />
            <input
              v-model="settings.headerBgColor"
              type="text"
              placeholder="#54bd95"
              class="flex-1 px-3 py-2 border border-gray-300 rounded focus:outline-none focus:border-primary font-mono text-sm"
            />
          </div>
        </div>
      </template>

      <hr class="my-4" />

      <!-- Action Buttons -->
      <div class="flex gap-2">
        <button
          @click="saveSettings"
          class="flex-1 px-4 py-2 bg-primary text-white rounded hover:bg-blue-600 font-medium"
        >
          💾 Save Settings
        </button>
        <button
          @click="$emit('close')"
          class="flex-1 px-4 py-2 border border-gray-300 rounded hover:bg-gray-50"
        >
          Cancel
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useDashboardStore } from '@/stores/dashboard'

const props = defineProps({
  widget: {
    type: Object,
    required: true,
  },
})

const emit = defineEmits(['close', 'save'])

const settings = ref({
  title: '',
  description: '',
  width: 4,
  height: 4,
  xAxisData: '',
  yAxisData: '',
  chartColor: '#54bd95',
  showDataLabels: false,
  showLegend: false,
  pieDataField: '',
  kpiMetric: '',
  aggregation: 'Sum',
  dataFormat: 'Number',
  decimalPrecision: 0,
  selectedColumns: [],
  sortBy: '',
  sortOrder: 'asc',
  rowsPerPage: 10,
  fontSize: 14,
  headerBgColor: '#54bd95',
})

const dataFields = ref([
  'Customer ID',
  'Customer name',
  'Email id',
  'Phone number',
  'Address',
  'Order ID',
  'Order date',
  'Product',
  'Quantity',
  'Unit price',
  'Total amount',
  'Status',
  'Created by',
])

const isChartWidget = computed(() => {
  return ['bar', 'line', 'area', 'scatter'].includes(props.widget?.widget_type)
})

const capitalizeType = (type) => {
  return type
    .split('_')
    .map((word) => word.charAt(0).toUpperCase() + word.slice(1))
    .join(' ')
}

const toggleColumn = (field) => {
  const index = settings.value.selectedColumns.indexOf(field)
  if (index > -1) {
    settings.value.selectedColumns.splice(index, 1)
  } else {
    settings.value.selectedColumns.push(field)
  }
}

const saveSettings = async () => {
  const dashboardStore = useDashboardStore()
  try {
    await dashboardStore.updateWidgetConfig(props.widget.id, settings.value)
    emit('save', settings.value)
  } catch (error) {
    console.error('Failed to save settings:', error)
  }
}

onMounted(() => {
  if (props.widget) {
    settings.value.title = props.widget.title || 'Untitled'
    settings.value.description = props.widget.description || ''
    settings.value.width = props.widget.layout?.width || 4
    settings.value.height = props.widget.layout?.height || 4
    
    // Load saved settings if they exist
    if (props.widget.config) {
      Object.assign(settings.value, props.widget.config)
    }
  }
})
</script>
