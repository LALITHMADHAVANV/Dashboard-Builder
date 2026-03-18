import { createRouter, createWebHistory } from 'vue-router'
import DashboardList from '@/pages/DashboardList.vue'
import DashboardView from '@/pages/DashboardView.vue'
import DashboardBuilder from '@/pages/DashboardBuilder.vue'

const routes = [
  {
    path: '/',
    name: 'home',
    redirect: '/dashboards',
  },
  {
    path: '/dashboards',
    name: 'dashboards',
    component: DashboardList,
  },
  {
    path: '/dashboards/:id',
    name: 'dashboard-view',
    component: DashboardView,
    props: true,
  },
  {
    path: '/dashboards/:id/edit',
    name: 'dashboard-builder',
    component: DashboardBuilder,
    props: true,
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
