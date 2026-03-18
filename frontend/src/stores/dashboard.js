import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import apiClient from '@/utils/api'

export const useDashboardStore = defineStore('dashboard', () => {
  const userId = ref(1) // TODO: Get from auth
  const dashboards = ref([])
  const currentDashboard = ref(null)
  const widgets = ref([])
  const loading = ref(false)
  const error = ref(null)

  // Computed
  const currentDashboardId = computed(() => currentDashboard.value?.id)
  const widgetsByDashboard = computed(() => 
    widgets.value.filter(w => w.dashboard_id === currentDashboardId.value)
  )

  // Fetch all dashboards
  const fetchDashboards = async () => {
    loading.value = true
    error.value = null
    try {
      const response = await apiClient.get(`/api/dashboards?user_id=${userId.value}`)
      dashboards.value = response.data
    } catch (err) {
      error.value = err.message
      console.error('Failed to fetch dashboards:', err)
    } finally {
      loading.value = false
    }
  }

  // Create dashboard
  const createDashboard = async (name, description = '') => {
    try {
      const response = await apiClient.post(
        `/api/dashboards?user_id=${userId.value}`,
        { name, description }
      )
      dashboards.value.push(response.data)
      return response.data
    } catch (err) {
      error.value = err.message
      console.error('Failed to create dashboard:', err)
      throw err
    }
  }

  // Update dashboard
  const updateDashboard = async (dashboardId, name, description) => {
    try {
      const response = await apiClient.put(
        `/api/dashboards/${dashboardId}?user_id=${userId.value}`,
        { name, description }
      )
      const index = dashboards.value.findIndex(d => d.id === dashboardId)
      if (index !== -1) {
        dashboards.value[index] = response.data
      }
      if (currentDashboard.value?.id === dashboardId) {
        currentDashboard.value = response.data
      }
      return response.data
    } catch (err) {
      error.value = err.message
      console.error('Failed to update dashboard:', err)
      throw err
    }
  }

  // Delete dashboard
  const deleteDashboard = async (dashboardId) => {
    try {
      await apiClient.delete(
        `/api/dashboards/${dashboardId}?user_id=${userId.value}`
      )
      dashboards.value = dashboards.value.filter(d => d.id !== dashboardId)
      if (currentDashboard.value?.id === dashboardId) {
        currentDashboard.value = null
      }
    } catch (err) {
      error.value = err.message
      console.error('Failed to delete dashboard:', err)
      throw err
    }
  }

  // Set current dashboard
  const setCurrentDashboard = (dashboard) => {
    currentDashboard.value = dashboard
  }

  // Fetch widgets for dashboard
  const fetchWidgets = async (dashboardId) => {
    loading.value = true
    try {
      const response = await apiClient.get(
        `/api/widgets/dashboard/${dashboardId}?user_id=${userId.value}`
      )
      widgets.value = response.data
    } catch (err) {
      error.value = err.message
      console.error('Failed to fetch widgets:', err)
    } finally {
      loading.value = false
    }
  }

  // Create widget
  const createWidget = async (dashboardId, widgetData) => {
    try {
      const response = await apiClient.post(
        `/api/widgets?user_id=${userId.value}`,
        { ...widgetData, dashboard_id: dashboardId }
      )
      widgets.value.push(response.data)
      return response.data
    } catch (err) {
      error.value = err.message
      console.error('Failed to create widget:', err)
      throw err
    }
  }

  // Update widget
  const updateWidget = async (widgetId, widgetData) => {
    try {
      const response = await apiClient.put(
        `/api/widgets/${widgetId}?user_id=${userId.value}`,
        widgetData
      )
      const index = widgets.value.findIndex(w => w.id === widgetId)
      if (index !== -1) {
        widgets.value[index] = response.data
      }
      return response.data
    } catch (err) {
      error.value = err.message
      console.error('Failed to update widget:', err)
      throw err
    }
  }

  // Update widget layout
  const updateWidgetLayout = async (widgetId, layout) => {
    try {
      const response = await apiClient.post(
        `/api/widgets/${widgetId}/layout?user_id=${userId.value}`,
        layout
      )
      const index = widgets.value.findIndex(w => w.id === widgetId)
      if (index !== -1) {
        widgets.value[index] = response.data
      }
      return response.data
    } catch (err) {
      error.value = err.message
      console.error('Failed to update widget layout:', err)
      throw err
    }
  }

  // Update widget config
  const updateWidgetConfig = async (widgetId, config) => {
    try {
      const response = await apiClient.post(
        `/api/widgets/${widgetId}/config?user_id=${userId.value}`,
        config
      )
      const index = widgets.value.findIndex(w => w.id === widgetId)
      if (index !== -1) {
        widgets.value[index] = response.data
      }
      return response.data
    } catch (err) {
      error.value = err.message
      console.error('Failed to update widget config:', err)
      throw err
    }
  }

  // Delete widget
  const deleteWidget = async (widgetId) => {
    try {
      await apiClient.delete(
        `/api/widgets/${widgetId}?user_id=${userId.value}`
      )
      widgets.value = widgets.value.filter(w => w.id !== widgetId)
    } catch (err) {
      error.value = err.message
      console.error('Failed to delete widget:', err)
      throw err
    }
  }

  return {
    userId,
    dashboards,
    currentDashboard,
    widgets,
    loading,
    error,
    currentDashboardId,
    widgetsByDashboard,
    fetchDashboards,
    createDashboard,
    updateDashboard,
    deleteDashboard,
    setCurrentDashboard,
    fetchWidgets,
    createWidget,
    updateWidget,
    updateWidgetLayout,
    updateWidgetConfig,
    deleteWidget,
  }
})
