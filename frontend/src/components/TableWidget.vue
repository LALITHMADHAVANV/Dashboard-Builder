<template>
  <div class="bg-white rounded-lg shadow p-6 overflow-x-auto">
    <h3 class="text-lg font-semibold text-gray-900 mb-4">{{ widget.title }}</h3>
    <table class="w-full text-sm">
      <thead class="bg-gray-100">
        <tr>
          <th class="px-4 py-2 text-left font-semibold text-gray-900">Product</th>
          <th class="px-4 py-2 text-right font-semibold text-gray-900">Qty</th>
          <th class="px-4 py-2 text-right font-semibold text-gray-900">Revenue</th>
        </tr>
      </thead>
      <tbody>
        <tr
          v-for="product in dataStore.topProducts"
          :key="product.name"
          class="border-b hover:bg-gray-50"
        >
          <td class="px-4 py-2 text-gray-700">{{ product.name }}</td>
          <td class="px-4 py-2 text-right text-gray-700">{{ product.quantity }}</td>
          <td class="px-4 py-2 text-right text-gray-900 font-medium">
            {{ formatCurrency(product.revenue) }}
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { useDataStore } from '@/stores/data'
import { formatCurrency } from '@/utils/helpers'

const props = defineProps({
  widget: {
    type: Object,
    required: true,
  },
})

const dataStore = useDataStore()

onMounted(async () => {
  await dataStore.fetchTopProducts()
})
</script>
