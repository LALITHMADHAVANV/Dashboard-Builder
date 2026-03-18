<<<<<<< HEAD
# Data API Documentation

## Base URL
`http://localhost:8000`

## Endpoints

### 1. Get Orders
**GET** `/api/data/orders`

Retrieve customer orders with optional filtering and pagination.

**Query Parameters:**
- `user_id` (int, required): User ID
- `skip` (int, optional): Records to skip (default: 0)
- `limit` (int, optional): Max records to return (default: 100, max: 1000)
- `start_date` (str, optional): Filter from date (YYYY-MM-DD)
- `end_date` (str, optional): Filter until date (YYYY-MM-DD)
- `category` (str, optional): Filter by product category
- `status` (str, optional): Filter by order status (completed, pending, cancelled)

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "customer_id": 1,
    "customer_name": "John Doe",
    "product_name": "Laptop",
    "category": "Electronics",
    "quantity": 1,
    "unit_price": 1200.00,
    "total_amount": 1200.00,
    "order_date": "2026-01-15",
    "status": "completed",
    "created_at": "2026-03-17T10:30:00",
    "updated_at": "2026-03-17T10:30:00"
  }
]
```

---

### 2. Get Orders Summary
**GET** `/api/data/orders/summary`

Get aggregated metrics for KPI cards.

**Query Parameters:**
- `user_id` (int, required): User ID
- `start_date` (str, optional): Filter from date
- `end_date` (str, optional): Filter until date
- `category` (str, optional): Filter by category

**Response (200 OK):**
```json
{
  "total_orders": 50,
  "total_revenue": 25000.00,
  "avg_order_value": 500.00,
  "categories": [
    {
      "name": "Electronics",
      "count": 15,
      "total": 12000.00
    },
    {
      "name": "Furniture",
      "count": 20,
      "total": 10000.00
    }
  ],
  "statuses": [
    {
      "status": "completed",
      "count": 45
    },
    {
      "status": "pending",
      "count": 5
    }
  ]
}
```

---

### 3. Get Orders by Category
**GET** `/api/data/orders/by-category`

Get orders grouped by category for pie/bar charts.

**Query Parameters:**
- `user_id` (int, required): User ID
- `start_date` (str, optional): Filter from date
- `end_date` (str, optional): Filter until date

**Response (200 OK):**
```json
[
  {
    "name": "Electronics",
    "count": 15,
    "total": 12000.00
  },
  {
    "name": "Furniture",
    "count": 20,
    "total": 10000.00
  },
  {
    "name": "Clothing",
    "count": 15,
    "total": 3000.00
  }
]
```

---

### 4. Get Orders by Date
**GET** `/api/data/orders/by-date`

Get orders grouped by date for time series charts.

**Query Parameters:**
- `user_id` (int, required): User ID
- `start_date` (str, optional): Filter from date
- `end_date` (str, optional): Filter until date

**Response (200 OK):**
```json
[
  {
    "date": "2026-01-15",
    "count": 5,
    "total": 3500.00
  },
  {
    "date": "2026-01-20",
    "count": 8,
    "total": 4200.00
  }
]
```

---

### 5. Get Top Products
**GET** `/api/data/orders/top-products`

Get top selling products by revenue.

**Query Parameters:**
- `user_id` (int, required): User ID
- `limit` (int, optional): Max products to return (default: 10, max: 100)
- `start_date` (str, optional): Filter from date
- `end_date` (str, optional): Filter until date

**Response (200 OK):**
```json
[
  {
    "name": "Laptop",
    "quantity": 25,
    "revenue": 30000.00
  },
  {
    "name": "Monitor",
    "quantity": 40,
    "revenue": 16000.00
  },
  {
    "name": "Keyboard",
    "quantity": 100,
    "revenue": 15000.00
  }
]
```

---

### 6. Create Sample Order
**POST** `/api/data/orders`

Create a single order (for testing/seeding).

**Query Parameters:**
- `user_id` (int, required): User ID

**Request Body:**
```json
{
  "customer_id": 1,
  "customer_name": "John Doe",
  "product_name": "Laptop",
  "category": "Electronics",
  "quantity": 1,
  "unit_price": 1200.00,
  "total_amount": 1200.00,
  "order_date": "2026-03-17",
  "status": "completed"
}
```

**Response (201 Created):**
```json
{
  "id": 100,
  "customer_id": 1,
  "customer_name": "John Doe",
  "product_name": "Laptop",
  "category": "Electronics",
  "quantity": 1,
  "unit_price": 1200.00,
  "total_amount": 1200.00,
  "order_date": "2026-03-17",
  "status": "completed",
  "created_at": "2026-03-17T14:30:00",
  "updated_at": "2026-03-17T14:30:00"
}
```

---

### 7. Seed Sample Data
**POST** `/api/data/orders/seed`

Populate database with sample order data.

**Query Parameters:**
- `user_id` (int, required): User ID

**Response (200 OK):**
```json
{
  "message": "Seeded 8 sample orders",
  "count": 8
}
```

---

## Order Status Values

- `completed` - Completed order
- `pending` - Pending order
- `cancelled` - Cancelled order

---

## Order Categories

- `Electronics` - Electronic devices
- `Furniture` - Furniture items
- `Clothing` - Clothing items
- Custom categories supported

---

## Example Requests

### Get orders from January to March 2026
```bash
curl "http://localhost:8000/api/data/orders?user_id=1&start_date=2026-01-01&end_date=2026-03-31"
```

### Get summary for Electronics category
```bash
curl "http://localhost:8000/api/data/orders/summary?user_id=1&category=Electronics"
```

### Get top 5 products
```bash
curl "http://localhost:8000/api/data/orders/top-products?user_id=1&limit=5"
```

### Seed sample data
```bash
curl -X POST "http://localhost:8000/api/data/orders/seed?user_id=1"
```

### Get category data for pie chart
```bash
curl "http://localhost:8000/api/data/orders/by-category?user_id=1&start_date=2026-01-01"
```

---

## Error Responses

### 400 Bad Request
```json
{
  "detail": "Invalid start_date format (use YYYY-MM-DD)"
}
```

---

## Date Format

All dates should be in `YYYY-MM-DD` format.

Examples:
- `2026-01-15` - January 15, 2026
- `2026-03-31` - March 31, 2026
=======
# Data API Documentation

## Base URL
`http://localhost:8000`

## Endpoints

### 1. Get Orders
**GET** `/api/data/orders`

Retrieve customer orders with optional filtering and pagination.

**Query Parameters:**
- `user_id` (int, required): User ID
- `skip` (int, optional): Records to skip (default: 0)
- `limit` (int, optional): Max records to return (default: 100, max: 1000)
- `start_date` (str, optional): Filter from date (YYYY-MM-DD)
- `end_date` (str, optional): Filter until date (YYYY-MM-DD)
- `category` (str, optional): Filter by product category
- `status` (str, optional): Filter by order status (completed, pending, cancelled)

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "customer_id": 1,
    "customer_name": "John Doe",
    "product_name": "Laptop",
    "category": "Electronics",
    "quantity": 1,
    "unit_price": 1200.00,
    "total_amount": 1200.00,
    "order_date": "2026-01-15",
    "status": "completed",
    "created_at": "2026-03-17T10:30:00",
    "updated_at": "2026-03-17T10:30:00"
  }
]
```

---

### 2. Get Orders Summary
**GET** `/api/data/orders/summary`

Get aggregated metrics for KPI cards.

**Query Parameters:**
- `user_id` (int, required): User ID
- `start_date` (str, optional): Filter from date
- `end_date` (str, optional): Filter until date
- `category` (str, optional): Filter by category

**Response (200 OK):**
```json
{
  "total_orders": 50,
  "total_revenue": 25000.00,
  "avg_order_value": 500.00,
  "categories": [
    {
      "name": "Electronics",
      "count": 15,
      "total": 12000.00
    },
    {
      "name": "Furniture",
      "count": 20,
      "total": 10000.00
    }
  ],
  "statuses": [
    {
      "status": "completed",
      "count": 45
    },
    {
      "status": "pending",
      "count": 5
    }
  ]
}
```

---

### 3. Get Orders by Category
**GET** `/api/data/orders/by-category`

Get orders grouped by category for pie/bar charts.

**Query Parameters:**
- `user_id` (int, required): User ID
- `start_date` (str, optional): Filter from date
- `end_date` (str, optional): Filter until date

**Response (200 OK):**
```json
[
  {
    "name": "Electronics",
    "count": 15,
    "total": 12000.00
  },
  {
    "name": "Furniture",
    "count": 20,
    "total": 10000.00
  },
  {
    "name": "Clothing",
    "count": 15,
    "total": 3000.00
  }
]
```

---

### 4. Get Orders by Date
**GET** `/api/data/orders/by-date`

Get orders grouped by date for time series charts.

**Query Parameters:**
- `user_id` (int, required): User ID
- `start_date` (str, optional): Filter from date
- `end_date` (str, optional): Filter until date

**Response (200 OK):**
```json
[
  {
    "date": "2026-01-15",
    "count": 5,
    "total": 3500.00
  },
  {
    "date": "2026-01-20",
    "count": 8,
    "total": 4200.00
  }
]
```

---

### 5. Get Top Products
**GET** `/api/data/orders/top-products`

Get top selling products by revenue.

**Query Parameters:**
- `user_id` (int, required): User ID
- `limit` (int, optional): Max products to return (default: 10, max: 100)
- `start_date` (str, optional): Filter from date
- `end_date` (str, optional): Filter until date

**Response (200 OK):**
```json
[
  {
    "name": "Laptop",
    "quantity": 25,
    "revenue": 30000.00
  },
  {
    "name": "Monitor",
    "quantity": 40,
    "revenue": 16000.00
  },
  {
    "name": "Keyboard",
    "quantity": 100,
    "revenue": 15000.00
  }
]
```

---

### 6. Create Sample Order
**POST** `/api/data/orders`

Create a single order (for testing/seeding).

**Query Parameters:**
- `user_id` (int, required): User ID

**Request Body:**
```json
{
  "customer_id": 1,
  "customer_name": "John Doe",
  "product_name": "Laptop",
  "category": "Electronics",
  "quantity": 1,
  "unit_price": 1200.00,
  "total_amount": 1200.00,
  "order_date": "2026-03-17",
  "status": "completed"
}
```

**Response (201 Created):**
```json
{
  "id": 100,
  "customer_id": 1,
  "customer_name": "John Doe",
  "product_name": "Laptop",
  "category": "Electronics",
  "quantity": 1,
  "unit_price": 1200.00,
  "total_amount": 1200.00,
  "order_date": "2026-03-17",
  "status": "completed",
  "created_at": "2026-03-17T14:30:00",
  "updated_at": "2026-03-17T14:30:00"
}
```

---

### 7. Seed Sample Data
**POST** `/api/data/orders/seed`

Populate database with sample order data.

**Query Parameters:**
- `user_id` (int, required): User ID

**Response (200 OK):**
```json
{
  "message": "Seeded 8 sample orders",
  "count": 8
}
```

---

## Order Status Values

- `completed` - Completed order
- `pending` - Pending order
- `cancelled` - Cancelled order

---

## Order Categories

- `Electronics` - Electronic devices
- `Furniture` - Furniture items
- `Clothing` - Clothing items
- Custom categories supported

---

## Example Requests

### Get orders from January to March 2026
```bash
curl "http://localhost:8000/api/data/orders?user_id=1&start_date=2026-01-01&end_date=2026-03-31"
```

### Get summary for Electronics category
```bash
curl "http://localhost:8000/api/data/orders/summary?user_id=1&category=Electronics"
```

### Get top 5 products
```bash
curl "http://localhost:8000/api/data/orders/top-products?user_id=1&limit=5"
```

### Seed sample data
```bash
curl -X POST "http://localhost:8000/api/data/orders/seed?user_id=1"
```

### Get category data for pie chart
```bash
curl "http://localhost:8000/api/data/orders/by-category?user_id=1&start_date=2026-01-01"
```

---

## Error Responses

### 400 Bad Request
```json
{
  "detail": "Invalid start_date format (use YYYY-MM-DD)"
}
```

---

## Date Format

All dates should be in `YYYY-MM-DD` format.

Examples:
- `2026-01-15` - January 15, 2026
- `2026-03-31` - March 31, 2026
>>>>>>> 8477372561a78192a9ac3e0382cd283fdef14b77
