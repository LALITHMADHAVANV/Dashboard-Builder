# 📦 WHERE WE GIVE DATASET

## 🎯 Quick Answer

**Datasets are provided in THREE ways:**

1. **Seed Endpoint** - `/api/data/orders/seed` (Backend creates sample data)
2. **Database Model** - `CustomerOrder` table (Stores orders)
3. **API Endpoints** - Fetch & filter data for visualization

---

## 1️⃣ SEED DATA ENDPOINT

### Location
**File**: `backend/app/routes/data.py` (Lines 342-455)

### How It Works
```bash
# Call this endpoint to populate database with sample data
POST http://localhost:8000/api/data/orders/seed?user_id=1
```

### Response
```json
{
  "message": "Seeded 8 sample orders",
  "count": 8
}
```

### Code
```python
@router.post("/orders/seed", response_model=dict)
def seed_sample_data(user_id: int, db: Session = Depends(get_db)):
    """
    Populate database with sample order data
    """
    sample_orders = [
        {
            "customer_id": 1,
            "customer_name": "John Doe",
            "product_name": "Laptop",
            "category": "Electronics",
            "quantity": 1,
            "unit_price": 1200.00,
            "total_amount": 1200.00,
            "order_date": "2026-01-15",
            "status": "completed"
        },
        # ... 7 more orders
    ]
    
    # Insert all orders into database
    for order_data in sample_orders:
        db_order = CustomerOrder(
            customer_id=order_data["customer_id"],
            customer_name=order_data["customer_name"],
            # ... all fields
        )
        db.add(db_order)
    
    db.commit()
    return {"message": f"Seeded {count} sample orders", "count": count}
```

---

## 2️⃣ SAMPLE DATA STRUCTURE

### Database Model
**File**: `backend/app/models/customer_orders.py`

```python
class CustomerOrder(Base):
    __tablename__ = "customer_orders"
    
    id = Column(Integer, primary_key=True)
    customer_id = Column(Integer, nullable=False)
    customer_name = Column(String, nullable=False)
    product_name = Column(String, nullable=False)
    category = Column(String)  # Electronics, Furniture, Clothing
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Float, nullable=False)
    total_amount = Column(Float, nullable=False)
    order_date = Column(Date, nullable=False)
    status = Column(String)  # completed, pending, cancelled
    created_at = Column(DateTime)
    updated_at = Column(DateTime)
```

### Sample Orders (Pre-Loaded)
```javascript
[
  {
    id: 1,
    customer_name: "John Doe",
    product_name: "Laptop",
    category: "Electronics",
    quantity: 1,
    unit_price: 1200.00,
    total_amount: 1200.00,
    order_date: "2026-01-15",
    status: "completed"
  },
  {
    id: 2,
    customer_name: "Jane Smith",
    product_name: "Office Chair",
    category: "Furniture",
    quantity: 2,
    unit_price: 250.00,
    total_amount: 500.00,
    order_date: "2026-01-20",
    status: "completed"
  },
  {
    id: 3,
    customer_name: "Bob Johnson",
    product_name: "T-Shirt",
    category: "Clothing",
    quantity: 5,
    unit_price: 25.00,
    total_amount: 125.00,
    order_date: "2026-02-05",
    status: "completed"
  },
  // ... 5 more orders
]
```

### Data Categories
```
Categories:
- Electronics (Laptop, Monitor, Keyboard)
- Furniture (Office Chair, Desk, Bookshelf)
- Clothing (T-Shirt, Jeans)

Status:
- completed (7 orders)
- pending (1 order)
- cancelled (optional)

Dates:
- January 2026
- February 2026
- March 2026
```

---

## 3️⃣ API ENDPOINTS (Data Retrieval)

### Get All Orders
```bash
GET http://localhost:8000/api/data/orders?user_id=1
```

**Response**:
```json
[
  {
    "id": 1,
    "customer_name": "John Doe",
    "product_name": "Laptop",
    "category": "Electronics",
    "total_amount": 1200.00,
    "order_date": "2026-01-15",
    "status": "completed"
  },
  // ... more orders
]
```

### Get Orders Summary (For KPI)
```bash
GET http://localhost:8000/api/data/orders/summary?user_id=1
```

**Response**:
```json
{
  "total_orders": 8,
  "total_amount": 3805.00,
  "avg_order_value": 475.625,
  "completed_orders": 7,
  "pending_orders": 1
}
```

### Get Orders by Category
```bash
GET http://localhost:8000/api/data/orders/by-category?user_id=1
```

**Response**:
```json
[
  {
    "name": "Electronics",
    "total": 2350.00,
    "count": 4
  },
  {
    "name": "Furniture",
    "total": 1350.00,
    "count": 3
  },
  {
    "name": "Clothing",
    "total": 305.00,
    "count": 2
  }
]
```

### Get Orders by Date
```bash
GET http://localhost:8000/api/data/orders/by-date?user_id=1
```

**Response**:
```json
[
  {
    "date": "2026-01-15",
    "total": 1200.00,
    "count": 1
  },
  {
    "date": "2026-01-20",
    "total": 500.00,
    "count": 1
  },
  // ... more dates
]
```

---

## 🔄 COMPLETE DATA FLOW

### Step 1: Seed Data into Database
```bash
curl -X POST "http://localhost:8000/api/data/orders/seed?user_id=1"

Response: Seeded 8 sample orders
```

### Step 2: Database Table Populated
```
customer_orders table:
┌─────┬────────────────┬─────────────┬─────────────┬──────────┐
│ id  │ customer_name  │ product_name│ category    │ total_am │
├─────┼────────────────┼─────────────┼─────────────┼──────────┤
│  1  │ John Doe       │ Laptop      │ Electronics │ 1200.00  │
│  2  │ Jane Smith     │ Office Chair│ Furniture   │  500.00  │
│  3  │ Bob Johnson    │ T-Shirt     │ Clothing    │  125.00  │
│  4  │ John Doe       │ Monitor     │ Electronics │  800.00  │
│  5  │ Alice Brown    │ Desk        │ Furniture   │  500.00  │
│  6  │ Charlie Wilson │ Jeans       │ Clothing    │  180.00  │
│  7  │ Jane Smith     │ Keyboard    │ Electronics │  150.00  │
│  8  │ Bob Johnson    │ Bookshelf   │ Furniture   │  350.00  │
└─────┴────────────────┴─────────────┴─────────────┴──────────┘
```

### Step 3: Frontend Fetches Data
```javascript
// In data.js store
const fetchOrders = async () => {
  const response = await apiClient.get('/api/data/orders')
  orders.value = response.data  // 8 orders
}

const fetchOrdersByCategory = async () => {
  const response = await apiClient.get('/api/data/orders/by-category')
  ordersByCategory.value = response.data  // Grouped by category
}
```

### Step 4: Components Display Data
```vue
<!-- ChartWidget.vue -->
<template>
  <canvas ref="chartCanvas"></canvas>
</template>

<script setup>
const dataStore = useDataStore()

onMounted(async () => {
  await dataStore.fetchOrdersByCategory()
  
  // Data from store
  const labels = dataStore.ordersByCategory.map(item => item.name)
  // labels = ["Electronics", "Furniture", "Clothing"]
  
  const data = dataStore.ordersByCategory.map(item => item.total)
  // data = [2350.00, 1350.00, 305.00]
  
  renderChart(labels, data)
})
</script>
```

### Step 5: User Sees Visualization
```
Dashboard displays:
├── Bar Chart (Sales by Category)
│   └── Electronics: 2350, Furniture: 1350, Clothing: 305
├── Line Chart (Sales by Date)
│   └── Trend over 2 months
├── Table (All Orders)
│   └── 8 rows with columns: ID, Name, Product, Amount, Status
└── KPI Cards (Summary)
    └── Total: $3,805 | Avg: $475 | Count: 8
```

---

## 📍 FILE LOCATIONS

### Where Dataset is Defined
| File | Purpose | Location |
|------|---------|----------|
| **customer_orders.py** | Database model | `backend/app/models/` |
| **data.py** | Seed endpoint & API | `backend/app/routes/` |
| **schemas.py** | Data validation | `backend/app/schemas/` |

### Where Dataset is Stored
| Item | Location |
|------|----------|
| **Database** | `backend/dashboard_builder.db` |
| **Table** | `customer_orders` (8 records by default) |
| **Data Type** | SQLite 3 |

### Where Dataset is Used
| File | Purpose |
|------|---------|
| **data.js** | Fetch & manage data |
| **ChartWidget.vue** | Display charts |
| **TableWidget.vue** | Display tables |
| **KPICard.vue** | Display metrics |

---

## 🔧 HOW TO ADD MORE DATA

### Method 1: Manual Insert via API
```bash
# Add single order via API endpoint
POST http://localhost:8000/api/data/orders/create
{
  "customer_id": 10,
  "customer_name": "New Customer",
  "product_name": "New Product",
  "category": "Electronics",
  "quantity": 1,
  "unit_price": 500.00,
  "total_amount": 500.00,
  "order_date": "2026-03-17",
  "status": "completed"
}
```

### Method 2: Seed Data (Python Script)
```python
# backend/seed_data.py
from app.database import SessionLocal
from app.models import CustomerOrder

db = SessionLocal()

# Add orders manually
new_orders = [
    {
        "customer_name": "David Lee",
        "product_name": "Headphones",
        "category": "Electronics",
        "quantity": 1,
        "unit_price": 200,
        "total_amount": 200,
        "order_date": "2026-03-17",
        "status": "completed"
    },
]

for order in new_orders:
    db_order = CustomerOrder(**order)
    db.add(db_order)

db.commit()
```

### Method 3: Modify Seed Function
```python
# Edit backend/app/routes/data.py
# Add new order to sample_orders list

sample_orders = [
    # ... existing orders ...
    {
        "customer_id": 9,
        "customer_name": "New Customer",
        "product_name": "New Product",
        "category": "New Category",
        "quantity": 1,
        "unit_price": 999.00,
        "total_amount": 999.00,
        "order_date": "2026-03-17",
        "status": "completed"
    },
]

# Then call: POST /api/data/orders/seed?user_id=1
```

---

## 📊 SAMPLE DATA BREAKDOWN

### By Category
```
Electronics: 4 orders
├── Laptop ($1200)
├── Monitor ($800)
├── Keyboard ($150)
└── Total: $2350

Furniture: 3 orders
├── Office Chair ($500)
├── Desk ($500)
├── Bookshelf ($350)
└── Total: $1350

Clothing: 2 orders
├── T-Shirt ($125)
├── Jeans ($180)
└── Total: $305
```

### By Status
```
Completed: 7 orders ($3625)
├── All orders except one desk order
└── 87.5% completion rate

Pending: 1 order ($500)
├── Alice Brown's Desk order
└── 12.5% pending rate
```

### By Date
```
January 2026: 2 orders ($1700)
├── Jan 15: Laptop ($1200)
├── Jan 20: Office Chair ($500)
└── Average: $850

February 2026: 5 orders ($1955)
├── Feb 05: T-Shirt ($125)
├── Feb 10: Monitor ($800)
├── Feb 15: Desk ($500)
├── Feb 20: Jeans ($180)
└── Average: $391

March 2026: 1 order ($150)
├── Mar 01: Keyboard ($150)
└── Average: $150
```

---

## ✅ VERIFICATION

### Check if Data is Seeded
```bash
# Via API
curl "http://localhost:8000/api/data/orders?user_id=1"

# Via Database (SQLite)
sqlite3 backend/dashboard_builder.db
SELECT COUNT(*) FROM customer_orders;
# Output: 8
```

### View All Orders
```bash
SELECT * FROM customer_orders;
```

### View Summary
```bash
SELECT 
  COUNT(*) as total_orders,
  SUM(total_amount) as total_revenue,
  AVG(total_amount) as avg_order,
  category,
  status
FROM customer_orders
GROUP BY category, status;
```

---

## 🎯 SUMMARY

### Dataset Location: 3 Places

1. **Seed Function**
   - Location: `backend/app/routes/data.py` (Line 342)
   - 8 hardcoded sample orders
   - Endpoint: `POST /api/data/orders/seed?user_id=1`

2. **Database**
   - Location: `backend/dashboard_builder.db`
   - Table: `customer_orders`
   - 8 rows after seeding

3. **API Endpoints**
   - Location: `backend/app/routes/data.py`
   - GET `/api/data/orders` - All orders
   - GET `/api/data/orders/by-category` - Grouped by category
   - GET `/api/data/orders/by-date` - Grouped by date
   - GET `/api/data/orders/summary` - Aggregated totals

### Data Flow
```
Seed Data (8 orders) 
  ↓
Database (customer_orders table)
  ↓
API Endpoints (GET /api/data/...)
  ↓
Frontend Store (data.js)
  ↓
Components (ChartWidget, TableWidget, KPICard)
  ↓
Visualization (Charts, Tables, KPIs)
```

**Everything connected and ready to visualize!** ✅
