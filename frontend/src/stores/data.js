import { defineStore } from 'pinia'
import { ref } from 'vue'
import apiClient from '@/utils/api'

export const useDataStore = defineStore('data', () => {
  const orders = ref([])
  const ordersSummary = ref(null)
  const ordersByCategory = ref([])
  const ordersByDate = ref([])
  const topProducts = ref([])
  const loading = ref(false)
  const error = ref(null)
  const filters = ref({
    startDate: null,
    endDate: null,
    category: null,
  })

  const userId = ref(1) // TODO: Get from auth

  // Fetch orders with filters
  const fetchOrders = async (skip = 0, limit = 100) => {
    loading.value = true
    try {
      const params = new URLSearchParams({
        user_id: userId.value,
        skip,
        limit,
      })
      
      if (filters.value.startDate) params.append('start_date', filters.value.startDate)
      if (filters.value.endDate) params.append('end_date', filters.value.endDate)
      if (filters.value.category) params.append('category', filters.value.category)

      const response = await apiClient.get(`/api/data/orders?${params}`)
      orders.value = response.data
    } catch (err) {
      error.value = err.message
      console.error('Failed to fetch orders:', err)
    } finally {
      loading.value = false
    }
  }

  // Fetch orders summary (for KPI cards)
  const fetchOrdersSummary = async () => {
    try {
      const params = new URLSearchParams({
        user_id: userId.value,
      })
      
      if (filters.value.startDate) params.append('start_date', filters.value.startDate)
      if (filters.value.endDate) params.append('end_date', filters.value.endDate)
      if (filters.value.category) params.append('category', filters.value.category)

      const response = await apiClient.get(`/api/data/orders/summary?${params}`)
      ordersSummary.value = response.data
    } catch (err) {
      error.value = err.message
      console.error('Failed to fetch orders summary:', err)
    }
  }

  // Fetch orders by category
  const fetchOrdersByCategory = async () => {
    try {
      const params = new URLSearchParams({
        user_id: userId.value,
      })
      
      if (filters.value.startDate) params.append('start_date', filters.value.startDate)
      if (filters.value.endDate) params.append('end_date', filters.value.endDate)

      const response = await apiClient.get(`/api/data/orders/by-category?${params}`)
      ordersByCategory.value = response.data
    } catch (err) {
      error.value = err.message
      console.error('Failed to fetch orders by category:', err)
    }
  }

  // Fetch orders by date
  const fetchOrdersByDate = async () => {
    try {
      const params = new URLSearchParams({
        user_id: userId.value,
      })
      
      if (filters.value.startDate) params.append('start_date', filters.value.startDate)
      if (filters.value.endDate) params.append('end_date', filters.value.endDate)

      const response = await apiClient.get(`/api/data/orders/by-date?${params}`)
      ordersByDate.value = response.data
    } catch (err) {
      error.value = err.message
      console.error('Failed to fetch orders by date:', err)
    }
  }

  // Fetch top products
  const fetchTopProducts = async (limit = 10) => {
    try {
      const params = new URLSearchParams({
        user_id: userId.value,
        limit,
      })
      
      if (filters.value.startDate) params.append('start_date', filters.value.startDate)
      if (filters.value.endDate) params.append('end_date', filters.value.endDate)

      const response = await apiClient.get(`/api/data/orders/top-products?${params}`)
      topProducts.value = response.data
    } catch (err) {
      error.value = err.message
      console.error('Failed to fetch top products:', err)
    }
  }

  // Seed sample data
  const seedData = async () => {
    try {
      const response = await apiClient.post(
        `/api/data/orders/seed?user_id=${userId.value}`
      )
      return response.data
    } catch (err) {
      error.value = err.message
      console.error('Failed to seed data:', err)
      throw err
    }
  }

  // Update filters
  const setFilters = (newFilters) => {
    filters.value = { ...filters.value, ...newFilters }
  }

  // Fetch all data
  const fetchAllData = async () => {
    await Promise.all([
      fetchOrders(),
      fetchOrdersSummary(),
      fetchOrdersByCategory(),
      fetchOrdersByDate(),
      fetchTopProducts(),
    ])
  }

  return {
    orders,
    ordersSummary,
    ordersByCategory,
    ordersByDate,
    topProducts,
    loading,
    error,
    filters,
    userId,
    fetchOrders,
    fetchOrdersSummary,
    fetchOrdersByCategory,
    fetchOrdersByDate,
    fetchTopProducts,
    seedData,
    setFilters,
    fetchAllData,
  }
})
