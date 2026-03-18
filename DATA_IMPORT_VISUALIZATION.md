# 📊 DATA IMPORT TO VISUALIZATION FLOW

## 🔄 Complete Data Pipeline

```
┌─────────────────────────────────────────────────────────────────────┐
│                         DATA FLOW DIAGRAM                           │
└─────────────────────────────────────────────────────────────────────┘

1. API ENDPOINTS (Backend)
   ├── GET /api/data/orders
   ├── GET /api/data/orders/summary
   ├── GET /api/data/orders/by-category
   ├── GET /api/data/orders/by-date
   └── GET /api/data/orders/top-products
            ↓
2. PINIA STORE (Data Management)
   ├── data.js (useDataStore)
   ├── fetchOrders()
   ├── fetchOrdersByCategory()
   ├── fetchOrdersByDate()
   └── data reactive refs
            ↓
3. COMPONENTS (Visualization)
   ├── ChartWidget.vue
   ├── TableWidget.vue
   ├── KPICard.vue
   └── DateFilter.vue
            ↓
4. CHART.JS (Rendering)
   └── Canvas output
```

---

## 📍 STEP-BY-STEP FLOW

### Step 1: API Fetch (Backend)
**File**: `backend/app/routes/data.py`

```python
@router.get("/data/orders")
def get_orders(
    user_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    category: Optional[str] = None,
):
    """Returns: List of orders with filters"""
```

**Available Endpoints**:
- `/api/data/orders` - All orders
- `/api/data/orders/summary` - Aggregated totals
- `/api/data/orders/by-category` - Grouped by category
- `/api/data/orders/by-date` - Grouped by date
- `/api/data/orders/top-products` - Top products

---

### Step 2: Pinia Store (Data Management)
**File**: `frontend/src/stores/data.js`

#### Data Structure
```javascript
// Stores hold data in reactive refs
const orders = ref([])                    // Raw orders
const ordersSummary = ref(null)          // KPI totals
const ordersByCategory = ref([])         // For category charts
const ordersByDate = ref([])             // For date charts
const topProducts = ref([])              // For product charts
const filters = ref({                    // Applied filters
  startDate: null,
  endDate: null,
  category: null,
})
```

#### Fetch Functions
```javascript
// 1. Fetch all orders
const fetchOrders = async () => {
  const params = {
    user_id: userId.value,
    skip: 0,
    limit: 100,
    start_date: filters.value.startDate,
    end_date: filters.value.endDate,
    category: filters.value.category,
  }
  const response = await apiClient.get('/api/data/orders', { params })
  orders.value = response.data
}

// 2. Fetch category data
const fetchOrdersByCategory = async () => {
  const response = await apiClient.get('/api/data/orders/by-category')
  ordersByCategory.value = response.data
}

// 3. Fetch date data
const fetchOrdersByDate = async () => {
  const response = await apiClient.get('/api/data/orders/by-date')
  ordersByDate.value = response.data
}

// 4. Fetch all at once
const fetchAllData = async () => {
  await Promise.all([
    fetchOrders(),
    fetchOrdersByCategory(),
    fetchOrdersByDate(),
    fetchOrdersSummary(),
    fetchTopProducts(),
  ])
}
```

---

### Step 3: Components Use Store Data
**File**: `frontend/src/components/ChartWidget.vue`

#### Import & Setup
```javascript
import { useDataStore } from '@/stores/data'

const dataStore = useDataStore()

onMounted(async () => {
  // Fetch data when component mounts
  if (widget.data_source === 'category') {
    await dataStore.fetchOrdersByCategory()
  } else if (widget.data_source === 'date') {
    await dataStore.fetchOrdersByDate()
  }
})
```

#### Access Data
```javascript
// Data from store
const labels = dataStore.ordersByCategory.map(item => item.name)
const data = dataStore.ordersByCategory.map(item => item.total)

// Or get summary data
const summary = dataStore.ordersSummary  // { total_orders, total_amount, etc. }
```

---

### Step 4: Render Visualization
**File**: `frontend/src/components/ChartWidget.vue`

```javascript
import { Chart } from 'chart.js'

const renderCategoryChart = () => {
  // Create chart using data from store
  chartInstance = new Chart(chartCanvas.value, {
    type: 'bar',  // or 'line', 'pie'
    data: {
      labels: labels,
      datasets: [{
        label: 'Revenue',
        data: data,
        backgroundColor: '#3b82f6',
      }]
    },
    options: { responsive: true }
  })
}
```

---

## 📂 FILE LOCATIONS

### Data Fetching

| File | Purpose | Lines |
|------|---------|-------|
| `backend/app/routes/data.py` | API endpoints | 450+ |
| `frontend/src/utils/api.js` | API client | 80+ |
| `frontend/src/stores/data.js` | Data store | 170+ |

### Visualization

| File | Purpose | Lines |
|------|---------|-------|
| `frontend/src/components/ChartWidget.vue` | Chart rendering | 106 |
| `frontend/src/components/TableWidget.vue` | Table rendering | 150+ |
| `frontend/src/components/KPICard.vue` | KPI display | 120+ |
| `frontend/src/pages/DashboardView.vue` | Dashboard page | 180+ |

---

## 🔗 COMPLETE IMPORT CHAIN

### 1. In DashboardView.vue (Main Page)
```vue
<script setup>
import { useDataStore } from '@/stores/data'

const dataStore = useDataStore()

onMounted(async () => {
  // Fetch all data when dashboard loads
  await dataStore.fetchAllData()
})
</script>

<template>
  <ChartWidget :widget="widget" />
  <TableWidget :widget="widget" />
  <KPICard :widget="widget" />
</template>
```

### 2. In ChartWidget.vue (Chart Component)
```vue
<script setup>
import { useDataStore } from '@/stores/data'

const dataStore = useDataStore()

onMounted(async () => {
  // Get specific data
  await dataStore.fetchOrdersByCategory()
  
  // Use data for chart
  const labels = dataStore.ordersByCategory.map(item => item.name)
  const data = dataStore.ordersByCategory.map(item => item.total)
  
  // Render chart
  renderChart(labels, data)
})
</script>

<template>
  <canvas ref="chartCanvas"></canvas>
</template>
```

### 3. In TableWidget.vue (Table Component)
```vue
<script setup>
import { useDataStore } from '@/stores/data'

const dataStore = useDataStore()

onMounted(async () => {
  await dataStore.fetchOrders()
})
</script>

<template>
  <table>
    <tr v-for="order in dataStore.orders" :key="order.id">
      <td>{{ order.customer_name }}</td>
      <td>{{ order.amount }}</td>
      <td>{{ order.status }}</td>
    </tr>
  </table>
</template>
```

---

## 🔄 DATA FLOW SEQUENCE

```
User visits /dashboards/:id/view
    ↓
DashboardView.vue mounts
    ↓
dataStore.fetchAllData() called
    ↓
API calls:
  - GET /api/data/orders
  - GET /api/data/orders/by-category
  - GET /api/data/orders/by-date
  - GET /api/data/orders/summary
    ↓
Responses received
    ↓
Store updates:
  - orders.value = [...]
  - ordersByCategory.value = [...]
  - ordersByDate.value = [...]
  - ordersSummary.value = {...}
    ↓
Components re-render (reactivity)
    ↓
ChartWidget:
  - reads dataStore.ordersByCategory
  - maps to labels & data
  - creates Chart.js instance
    ↓
TableWidget:
  - reads dataStore.orders
  - renders table rows
    ↓
KPICard:
  - reads dataStore.ordersSummary
  - displays totals
    ↓
User sees dashboard with charts, tables, KPIs
```

---

## 📊 DATA TRANSFORMATION

### Raw Data (From Backend)
```json
{
  "id": 1,
  "customer_name": "John Doe",
  "amount": 500.00,
  "order_date": "2026-03-15",
  "status": "completed",
  "category": "Electronics"
}
```

### Transformed (For Chart)
```javascript
// By Category
{
  "name": "Electronics",
  "total": 5000,
  "count": 10
}

// By Date
{
  "date": "2026-03-15",
  "total": 3500,
  "count": 7
}

// Summary
{
  "total_orders": 100,
  "total_amount": 50000,
  "avg_order_value": 500,
  "completed_orders": 95
}
```

### For Chart Rendering
```javascript
labels = ["Electronics", "Clothing", "Books"]
data = [5000, 3000, 2000]
```

---

## 🎨 WIDGET TYPES & DATA

### ChartWidget.vue
**Data Source**: `ordersByCategory` or `ordersByDate`
```javascript
// Bar Chart
type: 'bar'
x: category/date
y: total amount

// Line Chart
type: 'line'
x: date
y: total amount over time

// Pie Chart
type: 'pie'
category: percentage breakdown
```

### TableWidget.vue
**Data Source**: `orders`
```javascript
// Displays all orders with columns:
- ID
- Customer Name
- Amount
- Order Date
- Status
- Category
```

### KPICard.vue
**Data Source**: `ordersSummary`
```javascript
// Displays metrics:
- Total Orders
- Total Revenue
- Average Order Value
- Completed Orders %
```

---

## 🔧 HOW TO ADD NEW DATA

### 1. Create Backend Endpoint
**File**: `backend/app/routes/data.py`

```python
@router.get("/data/custom")
def get_custom_data(user_id: int, db: Session = Depends(get_db)):
    """Your custom data endpoint"""
    data = db.query(CustomerOrder).all()
    return data
```

### 2. Add Store Method
**File**: `frontend/src/stores/data.js`

```javascript
const customData = ref([])

const fetchCustomData = async () => {
  const response = await apiClient.get('/api/data/custom')
  customData.value = response.data
}

return {
  // ... existing
  customData,
  fetchCustomData,
}
```

### 3. Use in Component
**File**: `frontend/src/components/YourWidget.vue`

```vue
<script setup>
import { useDataStore } from '@/stores/data'

const dataStore = useDataStore()

onMounted(async () => {
  await dataStore.fetchCustomData()
})

const chartData = computed(() => {
  return dataStore.customData.map(item => ({
    x: item.name,
    y: item.value
  }))
})
</script>

<template>
  <div>
    <div v-for="item in dataStore.customData">
      {{ item.name }}: {{ item.value }}
    </div>
  </div>
</template>
```

---

## 🚀 LIVE EXAMPLE

### Step-by-Step in Application

1. **User visits dashboard**
   ```
   URL: http://localhost:3000/dashboards/1/view
   ```

2. **DashboardView.vue mounts**
   ```javascript
   onMounted(async () => {
     await dataStore.fetchAllData()  // Fetch all data
   })
   ```

3. **API calls made**
   ```
   GET http://localhost:8000/api/data/orders?user_id=1
   GET http://localhost:8000/api/data/orders/by-category?user_id=1
   GET http://localhost:8000/api/data/orders/by-date?user_id=1
   GET http://localhost:8000/api/data/orders/summary?user_id=1
   ```

4. **Store updates**
   ```javascript
   orders.value = [  // 100 items
     { id: 1, customer_name: "John", amount: 500, ... },
     ...
   ]
   ordersByCategory.value = [  // 5 items
     { name: "Electronics", total: 5000 },
     ...
   ]
   ```

5. **Components render**
   ```
   ChartWidget reads ordersByCategory
   ├─ Maps to labels = ["Electronics", "Clothing", ...]
   ├─ Maps to data = [5000, 3000, ...]
   └─ Renders bar/line/pie chart
   
   TableWidget reads orders
   ├─ Loops through 100 items
   └─ Renders table rows
   
   KPICard reads ordersSummary
   ├─ Shows total: 50000
   ├─ Shows count: 100
   └─ Shows avg: 500
   ```

6. **User sees**
   ```
   Dashboard with:
   - 📊 Bar chart of sales by category
   - 📈 Line chart of trends over time
   - 📋 Table of all orders
   - 🎯 KPI cards with totals
   ```

---

## 📌 KEY FILES REFERENCE

| Task | File | Location |
|------|------|----------|
| Fetch data | `data.js` | `frontend/src/stores/` |
| API endpoints | `data.py` | `backend/app/routes/` |
| Chart rendering | `ChartWidget.vue` | `frontend/src/components/` |
| Table display | `TableWidget.vue` | `frontend/src/components/` |
| KPI display | `KPICard.vue` | `frontend/src/components/` |
| Main page | `DashboardView.vue` | `frontend/src/pages/` |

---

## ✅ SUMMARY

**Data Import to Visualization:**
1. ✅ API endpoints serve data
2. ✅ Store manages data state
3. ✅ Components consume store
4. ✅ Chart.js renders visualization
5. ✅ User sees results

**All connected and reactive!**

