<template>
  <div class="flex h-screen bg-gray-100">
    <!-- Sidebar -->
    <div class="w-64 bg-white shadow-lg">
      <div class="p-6">
        <h1 class="text-2xl font-bold text-primary">Dashboard Builder</h1>
      </div>
      <nav class="mt-8">
        <router-link
          to="/dashboards"
          class="block px-6 py-3 text-gray-700 hover:bg-gray-100 hover:text-primary"
        >
          <span class="font-medium">📊 Dashboards</span>
        </router-link>
      </nav>
    </div>

    <!-- Main Content -->
    <div class="flex-1 flex flex-col">
      <!-- Header -->
      <header class="bg-white shadow">
        <div class="px-8 py-4 flex justify-between items-center">
          <h2 class="text-xl font-semibold text-gray-800">{{ pageTitle }}</h2>
          <div class="flex gap-4">
            <button
              @click="showHelp = !showHelp"
              class="px-4 py-2 text-gray-600 hover:text-primary"
            >
              ❓ Help
            </button>
          </div>
        </div>
      </header>

      <!-- Content -->
      <main class="flex-1 overflow-auto">
        <router-view />
      </main>
    </div>

    <!-- Help Modal -->
    <div v-if="showHelp" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center">
      <div class="bg-white rounded-lg p-8 max-w-md">
        <h3 class="text-lg font-bold mb-4">Getting Started</h3>
        <ul class="space-y-2 text-gray-700">
          <li>📊 Create a new dashboard from the Dashboards page</li>
          <li>✏️ Edit your dashboard to add widgets</li>
          <li>🎨 Drag and drop to arrange widgets</li>
          <li>📈 Configure charts and data sources</li>
          <li>💾 Save your layout automatically</li>
        </ul>
        <button
          @click="showHelp = false"
          class="mt-4 w-full px-4 py-2 bg-primary text-white rounded hover:bg-blue-600"
        >
          Close
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()
const showHelp = ref(false)

const pageTitle = computed(() => {
  const titles = {
    dashboards: 'My Dashboards',
    'dashboard-view': 'View Dashboard',
    'dashboard-builder': 'Edit Dashboard',
  }
  return titles[route.name] || 'Dashboard Builder'
})
</script>

<style scoped>
:deep(.router-link-active) {
  @apply bg-blue-50 text-primary;
}
</style>
