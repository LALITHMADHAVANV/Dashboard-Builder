<<<<<<< HEAD
# Widget CRUD API Documentation

## Base URL
`http://localhost:8000`

## Endpoints

### 1. Get Widgets by Dashboard
**GET** `/api/widgets/dashboard/{dashboard_id}`

Get all widgets for a specific dashboard with layout and config.

**Query Parameters:**
- `user_id` (int, required): User ID (for authorization)

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "dashboard_id": 1,
    "widget_type": "bar",
    "title": "Sales Chart",
    "data_source": "category",
    "created_at": "2026-03-17T10:30:00",
    "updated_at": "2026-03-17T10:30:00",
    "layout": {
      "id": 1,
      "widget_id": 1,
      "x": 0,
      "y": 0,
      "width": 6,
      "height": 4
    },
    "config": {
      "id": 1,
      "widget_id": 1,
      "config": "{\"legend\": true}"
    }
  }
]
```

---

### 2. Get Single Widget
**GET** `/api/widgets/{widget_id}`

Get a specific widget with layout and config.

**Query Parameters:**
- `user_id` (int, required): User ID (for authorization)

**Response (200 OK):**
```json
{
  "id": 1,
  "dashboard_id": 1,
  "widget_type": "bar",
  "title": "Sales Chart",
  "data_source": "category",
  "created_at": "2026-03-17T10:30:00",
  "updated_at": "2026-03-17T10:30:00",
  "layout": {...},
  "config": {...}
}
```

---

### 3. Create Widget
**POST** `/api/widgets`

Create a new widget with optional layout and config.

**Query Parameters:**
- `user_id` (int, required): User ID

**Request Body:**
```json
{
  "dashboard_id": 1,
  "widget_type": "bar",
  "title": "Sales Chart",
  "data_source": "category",
  "layout": {
    "x": 0,
    "y": 0,
    "width": 6,
    "height": 4
  },
  "config": {
    "config": "{\"legend\": true}"
  }
}
```

**Response (201 Created):**
Same as Get Single Widget response.

---

### 4. Update Widget
**PUT** `/api/widgets/{widget_id}`

Update a widget and its layout/config.

**Query Parameters:**
- `user_id` (int, required): User ID (for authorization)

**Request Body:**
```json
{
  "title": "Updated Title",
  "widget_type": "line",
  "data_source": "date",
  "layout": {
    "x": 0,
    "y": 0,
    "width": 8,
    "height": 5
  },
  "config": {
    "config": "{\"showLegend\": false}"
  }
}
```

**Response (200 OK):**
Updated widget details.

---

### 5. Delete Widget
**DELETE** `/api/widgets/{widget_id}`

Delete a widget and its layout/config.

**Query Parameters:**
- `user_id` (int, required): User ID (for authorization)

**Response (204 No Content):**
Empty response.

---

### 6. Update Widget Layout Only
**POST** `/api/widgets/{widget_id}/layout`

Update only the layout of a widget (position and size).

**Query Parameters:**
- `user_id` (int, required): User ID

**Request Body:**
```json
{
  "x": 0,
  "y": 0,
  "width": 6,
  "height": 4
}
```

**Validation:**
- Width: 1-12
- Height: 1-12

**Response (200 OK):**
Updated widget details.

---

### 7. Update Widget Config Only
**POST** `/api/widgets/{widget_id}/config`

Update only the config of a widget.

**Query Parameters:**
- `user_id` (int, required): User ID

**Request Body:**
```json
{
  "config": {
    "legend": true,
    "title": "Chart Title",
    "chartType": "bar"
  }
}
```

**Response (200 OK):**
Updated widget details.

---

## Widget Types

- `bar` - Bar Chart
- `line` - Line Chart
- `pie` - Pie Chart
- `area` - Area Chart
- `scatter` - Scatter Plot
- `table` - Data Table
- `kpi` - KPI Card

---

## Data Sources

- `category` - Orders grouped by category
- `date` - Orders grouped by date
- `revenue` - Total revenue KPI
- `orders` - Total orders KPI
- `products` - Top products

---

## Error Responses

### 400 Bad Request
```json
{
  "detail": "Please fill the field: title"
}
```

### 403 Forbidden
```json
{
  "detail": "Not authorized to access this widget"
}
```

### 404 Not Found
```json
{
  "detail": "Widget with id 999 not found"
}
```

---

## Example Requests

### Create a Bar Chart Widget
```bash
curl -X POST "http://localhost:8000/api/widgets?user_id=1" \
  -H "Content-Type: application/json" \
  -d '{
    "dashboard_id": 1,
    "widget_type": "bar",
    "title": "Monthly Sales",
    "data_source": "category",
    "layout": {
      "x": 0,
      "y": 0,
      "width": 6,
      "height": 4
    }
  }'
```

### Update Widget Position
```bash
curl -X POST "http://localhost:8000/api/widgets/1/layout?user_id=1" \
  -H "Content-Type: application/json" \
  -d '{
    "x": 6,
    "y": 0,
    "width": 6,
    "height": 4
  }'
```

### Update Widget Config
```bash
curl -X POST "http://localhost:8000/api/widgets/1/config?user_id=1" \
  -H "Content-Type: application/json" \
  -d '{
    "config": {
      "legend": true,
      "responsive": true
    }
  }'
```
=======
# Widget CRUD API Documentation

## Base URL
`http://localhost:8000`

## Endpoints

### 1. Get Widgets by Dashboard
**GET** `/api/widgets/dashboard/{dashboard_id}`

Get all widgets for a specific dashboard with layout and config.

**Query Parameters:**
- `user_id` (int, required): User ID (for authorization)

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "dashboard_id": 1,
    "widget_type": "bar",
    "title": "Sales Chart",
    "data_source": "category",
    "created_at": "2026-03-17T10:30:00",
    "updated_at": "2026-03-17T10:30:00",
    "layout": {
      "id": 1,
      "widget_id": 1,
      "x": 0,
      "y": 0,
      "width": 6,
      "height": 4
    },
    "config": {
      "id": 1,
      "widget_id": 1,
      "config": "{\"legend\": true}"
    }
  }
]
```

---

### 2. Get Single Widget
**GET** `/api/widgets/{widget_id}`

Get a specific widget with layout and config.

**Query Parameters:**
- `user_id` (int, required): User ID (for authorization)

**Response (200 OK):**
```json
{
  "id": 1,
  "dashboard_id": 1,
  "widget_type": "bar",
  "title": "Sales Chart",
  "data_source": "category",
  "created_at": "2026-03-17T10:30:00",
  "updated_at": "2026-03-17T10:30:00",
  "layout": {...},
  "config": {...}
}
```

---

### 3. Create Widget
**POST** `/api/widgets`

Create a new widget with optional layout and config.

**Query Parameters:**
- `user_id` (int, required): User ID

**Request Body:**
```json
{
  "dashboard_id": 1,
  "widget_type": "bar",
  "title": "Sales Chart",
  "data_source": "category",
  "layout": {
    "x": 0,
    "y": 0,
    "width": 6,
    "height": 4
  },
  "config": {
    "config": "{\"legend\": true}"
  }
}
```

**Response (201 Created):**
Same as Get Single Widget response.

---

### 4. Update Widget
**PUT** `/api/widgets/{widget_id}`

Update a widget and its layout/config.

**Query Parameters:**
- `user_id` (int, required): User ID (for authorization)

**Request Body:**
```json
{
  "title": "Updated Title",
  "widget_type": "line",
  "data_source": "date",
  "layout": {
    "x": 0,
    "y": 0,
    "width": 8,
    "height": 5
  },
  "config": {
    "config": "{\"showLegend\": false}"
  }
}
```

**Response (200 OK):**
Updated widget details.

---

### 5. Delete Widget
**DELETE** `/api/widgets/{widget_id}`

Delete a widget and its layout/config.

**Query Parameters:**
- `user_id` (int, required): User ID (for authorization)

**Response (204 No Content):**
Empty response.

---

### 6. Update Widget Layout Only
**POST** `/api/widgets/{widget_id}/layout`

Update only the layout of a widget (position and size).

**Query Parameters:**
- `user_id` (int, required): User ID

**Request Body:**
```json
{
  "x": 0,
  "y": 0,
  "width": 6,
  "height": 4
}
```

**Validation:**
- Width: 1-12
- Height: 1-12

**Response (200 OK):**
Updated widget details.

---

### 7. Update Widget Config Only
**POST** `/api/widgets/{widget_id}/config`

Update only the config of a widget.

**Query Parameters:**
- `user_id` (int, required): User ID

**Request Body:**
```json
{
  "config": {
    "legend": true,
    "title": "Chart Title",
    "chartType": "bar"
  }
}
```

**Response (200 OK):**
Updated widget details.

---

## Widget Types

- `bar` - Bar Chart
- `line` - Line Chart
- `pie` - Pie Chart
- `area` - Area Chart
- `scatter` - Scatter Plot
- `table` - Data Table
- `kpi` - KPI Card

---

## Data Sources

- `category` - Orders grouped by category
- `date` - Orders grouped by date
- `revenue` - Total revenue KPI
- `orders` - Total orders KPI
- `products` - Top products

---

## Error Responses

### 400 Bad Request
```json
{
  "detail": "Please fill the field: title"
}
```

### 403 Forbidden
```json
{
  "detail": "Not authorized to access this widget"
}
```

### 404 Not Found
```json
{
  "detail": "Widget with id 999 not found"
}
```

---

## Example Requests

### Create a Bar Chart Widget
```bash
curl -X POST "http://localhost:8000/api/widgets?user_id=1" \
  -H "Content-Type: application/json" \
  -d '{
    "dashboard_id": 1,
    "widget_type": "bar",
    "title": "Monthly Sales",
    "data_source": "category",
    "layout": {
      "x": 0,
      "y": 0,
      "width": 6,
      "height": 4
    }
  }'
```

### Update Widget Position
```bash
curl -X POST "http://localhost:8000/api/widgets/1/layout?user_id=1" \
  -H "Content-Type: application/json" \
  -d '{
    "x": 6,
    "y": 0,
    "width": 6,
    "height": 4
  }'
```

### Update Widget Config
```bash
curl -X POST "http://localhost:8000/api/widgets/1/config?user_id=1" \
  -H "Content-Type: application/json" \
  -d '{
    "config": {
      "legend": true,
      "responsive": true
    }
  }'
```
>>>>>>> 8477372561a78192a9ac3e0382cd283fdef14b77
