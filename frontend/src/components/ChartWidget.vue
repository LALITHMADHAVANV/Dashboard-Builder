<template>
  <div class="bg-white rounded-lg shadow p-6">
    <h3 class="text-lg font-semibold text-gray-900 mb-4">{{ widget.title }}</h3>
    <canvas ref="chartCanvas"></canvas>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Chart, registerables } from 'chart.js'
import { useDataStore } from '@/stores/data'
import { CHART_COLORS } from '@/utils/helpers'

Chart.register(...registerables)

const props = defineProps({
  widget: {
    type: Object,
    required: true,
  },
})

const dataStore = useDataStore()
const chartCanvas = ref(null)
let chartInstance = null

onMounted(async () => {
  if (props.widget.data_source === 'category') {
    await dataStore.fetchOrdersByCategory()
    renderCategoryChart()
  } else if (props.widget.data_source === 'date') {
    await dataStore.fetchOrdersByDate()
    renderDateChart()
  }
})

const renderCategoryChart = () => {
  if (!chartCanvas.value) return

  const labels = dataStore.ordersByCategory.map(item => item.name)
  const data = dataStore.ordersByCategory.map(item => item.total)

  if (chartInstance) chartInstance.destroy()

  chartInstance = new Chart(chartCanvas.value, {
    type: props.widget.widget_type || 'bar',
    data: {
      labels: labels,
      datasets: [
        {
          label: 'Revenue',
          data: data,
          backgroundColor: CHART_COLORS,
          borderColor: CHART_COLORS.map(c => c + '99'),
          borderWidth: 1,
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: true,
      plugins: {
        legend: {
          display: true,
        },
      },
    },
  })
}

const renderDateChart = () => {
  if (!chartCanvas.value) return

  const labels = dataStore.ordersByDate.map(item => item.date)
  const data = dataStore.ordersByDate.map(item => item.total)

  if (chartInstance) chartInstance.destroy()

  chartInstance = new Chart(chartCanvas.value, {
    type: 'line',
    data: {
      labels: labels,
      datasets: [
        {
          label: 'Daily Revenue',
          data: data,
          borderColor: CHART_COLORS[0],
          backgroundColor: CHART_COLORS[0] + '20',
          tension: 0.4,
          fill: true,
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: true,
      plugins: {
        legend: {
          display: true,
        },
      },
    },
  })
}
</script>
