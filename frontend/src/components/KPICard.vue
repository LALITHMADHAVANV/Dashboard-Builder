<template>
  <div class="bg-white rounded-lg shadow p-6">
    <h3 class="text-lg font-semibold text-gray-900 mb-4">{{ widget.title }}</h3>
    <div class="text-4xl font-bold text-primary">
      {{ formatValue(value) }}
    </div>
    <p class="text-gray-600 text-sm mt-2">{{ widget.config?.label || 'Metric' }}</p>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useDataStore } from '@/stores/data'
import { formatCurrency, formatNumber } from '@/utils/helpers'

const props = defineProps({
  widget: {
    type: Object,
    required: true,
  },
})

const dataStore = useDataStore()
const value = ref(0)

onMounted(async () => {
  await dataStore.fetchOrdersSummary()
  
  if (props.widget.data_source === 'revenue') {
    value.value = dataStore.ordersSummary?.total_revenue || 0
  } else if (props.widget.data_source === 'orders') {
    value.value = dataStore.ordersSummary?.total_orders || 0
  }
})

const formatValue = (val) => {
  if (props.widget.data_source === 'revenue') {
    return formatCurrency(val)
  }
  return formatNumber(val)
}
</script>
