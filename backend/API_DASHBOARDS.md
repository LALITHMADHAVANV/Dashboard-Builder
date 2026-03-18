<<<<<<< HEAD
# Dashboard CRUD API Documentation

## Base URL
`http://localhost:8000`

## Endpoints

### 1. List Dashboards
**GET** `/api/dashboards`

Retrieve all dashboards for a specific user.

**Query Parameters:**
- `user_id` (int, required): User ID
- `skip` (int, optional): Number of records to skip (default: 0)
- `limit` (int, optional): Maximum records to return (default: 100)

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "user_id": 1,
    "name": "Sales Dashboard",
    "description": "Q1 Sales metrics",
    "layout_config": null,
    "created_at": "2026-03-17T10:30:00",
    "updated_at": "2026-03-17T10:30:00"
  }
]
```

**Error (404):**
```json
{
  "detail": "User with id 999 not found"
}
```

---

### 2. Get Single Dashboard
**GET** `/api/dashboards/{dashboard_id}`

Retrieve a specific dashboard.

**Path Parameters:**
- `dashboard_id` (int, required): Dashboard ID

**Query Parameters:**
- `user_id` (int, required): User ID (for authorization)

**Response (200 OK):**
```json
{
  "id": 1,
  "user_id": 1,
  "name": "Sales Dashboard",
  "description": "Q1 Sales metrics",
  "layout_config": null,
  "created_at": "2026-03-17T10:30:00",
  "updated_at": "2026-03-17T10:30:00"
}
```

**Error (404):**
```json
{
  "detail": "Dashboard with id 999 not found"
}
```

---

### 3. Create Dashboard
**POST** `/api/dashboards`

Create a new dashboard.

**Query Parameters:**
- `user_id` (int, required): User ID (owner)

**Request Body:**
```json
{
  "name": "New Dashboard",
  "description": "Dashboard description (optional)"
}
```

**Response (201 Created):**
```json
{
  "id": 2,
  "user_id": 1,
  "name": "New Dashboard",
  "description": "Dashboard description",
  "layout_config": null,
  "created_at": "2026-03-17T10:35:00",
  "updated_at": "2026-03-17T10:35:00"
}
```

**Validation Errors (400):**
```json
{
  "detail": "Please fill the field: name"
}
```

**User Not Found (404):**
```json
{
  "detail": "User with id 999 not found"
}
```

---

### 4. Update Dashboard
**PUT** `/api/dashboards/{dashboard_id}`

Update an existing dashboard.

**Path Parameters:**
- `dashboard_id` (int, required): Dashboard ID

**Query Parameters:**
- `user_id` (int, required): User ID (for authorization)

**Request Body:**
```json
{
  "name": "Updated Name",
  "description": "Updated description"
}
```

**Response (200 OK):**
```json
{
  "id": 1,
  "user_id": 1,
  "name": "Updated Name",
  "description": "Updated description",
  "layout_config": null,
  "created_at": "2026-03-17T10:30:00",
  "updated_at": "2026-03-17T10:40:00"
}
```

**Error (404):**
```json
{
  "detail": "Dashboard with id 999 not found"
}
```

---

### 5. Delete Dashboard
**DELETE** `/api/dashboards/{dashboard_id}`

Delete a dashboard.

**Path Parameters:**
- `dashboard_id` (int, required): Dashboard ID

**Query Parameters:**
- `user_id` (int, required): User ID (for authorization)

**Response (204 No Content):**
Empty response

**Error (404):**
```json
{
  "detail": "Dashboard with id 999 not found"
}
```

---

### 6. Save Dashboard Layout
**POST** `/api/dashboards/{dashboard_id}/layout`

Save or update the layout configuration for a dashboard.

**Path Parameters:**
- `dashboard_id` (int, required): Dashboard ID

**Query Parameters:**
- `user_id` (int, required): User ID (for authorization)

**Request Body:**
```json
{
  "layout_config": {
    "columns": 12,
    "widgets": [
      {
        "id": 1,
        "x": 0,
        "y": 0,
        "width": 6,
        "height": 4
      },
      {
        "id": 2,
        "x": 6,
        "y": 0,
        "width": 6,
        "height": 4
      }
    ]
  }
}
```

**Response (200 OK):**
```json
{
  "id": 1,
  "user_id": 1,
  "name": "Sales Dashboard",
  "description": "Q1 Sales metrics",
  "layout_config": "{\"columns\": 12, \"widgets\": [...]}",
  "created_at": "2026-03-17T10:30:00",
  "updated_at": "2026-03-17T10:45:00"
}
```

**Error (404):**
```json
{
  "detail": "Dashboard with id 999 not found"
}
```

---

## Usage Examples

### Using curl

```bash
# Create a new dashboard
curl -X POST "http://localhost:8000/api/dashboards?user_id=1" \
  -H "Content-Type: application/json" \
  -d '{"name": "Sales Dashboard", "description": "Q1 metrics"}'

# Get all dashboards
curl "http://localhost:8000/api/dashboards?user_id=1"

# Get specific dashboard
curl "http://localhost:8000/api/dashboards/1?user_id=1"

# Update dashboard
curl -X PUT "http://localhost:8000/api/dashboards/1?user_id=1" \
  -H "Content-Type: application/json" \
  -d '{"name": "Updated Name"}'

# Delete dashboard
curl -X DELETE "http://localhost:8000/api/dashboards/1?user_id=1"

# Save layout
curl -X POST "http://localhost:8000/api/dashboards/1/layout?user_id=1" \
  -H "Content-Type: application/json" \
  -d '{"layout_config": {"columns": 12, "widgets": [...]}}'
```

### Using Python (requests)

```python
import requests

BASE_URL = "http://localhost:8000"
user_id = 1

# Create dashboard
response = requests.post(
    f"{BASE_URL}/api/dashboards?user_id={user_id}",
    json={"name": "Sales Dashboard", "description": "Q1 metrics"}
)
dashboard = response.json()
dashboard_id = dashboard["id"]

# Get dashboards
response = requests.get(f"{BASE_URL}/api/dashboards?user_id={user_id}")
dashboards = response.json()

# Get specific dashboard
response = requests.get(
    f"{BASE_URL}/api/dashboards/{dashboard_id}?user_id={user_id}"
)
dashboard = response.json()

# Update dashboard
response = requests.put(
    f"{BASE_URL}/api/dashboards/{dashboard_id}?user_id={user_id}",
    json={"name": "Updated Name"}
)

# Delete dashboard
response = requests.delete(
    f"{BASE_URL}/api/dashboards/{dashboard_id}?user_id={user_id}"
)
```

---

## Validation Rules

- **name**: Required, min 1 char, max 255 chars
- **description**: Optional, max 255 chars
- **user_id**: Must be valid user in database
- **dashboard_id**: Must exist and belong to user

---

## Status Codes

- **200**: Success
- **201**: Created
- **204**: No Content (delete success)
- **400**: Bad Request (validation error)
- **404**: Not Found
- **500**: Internal Server Error

---

## API Documentation

Interactive API documentation available at:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
=======
# Dashboard CRUD API Documentation

## Base URL
`http://localhost:8000`

## Endpoints

### 1. List Dashboards
**GET** `/api/dashboards`

Retrieve all dashboards for a specific user.

**Query Parameters:**
- `user_id` (int, required): User ID
- `skip` (int, optional): Number of records to skip (default: 0)
- `limit` (int, optional): Maximum records to return (default: 100)

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "user_id": 1,
    "name": "Sales Dashboard",
    "description": "Q1 Sales metrics",
    "layout_config": null,
    "created_at": "2026-03-17T10:30:00",
    "updated_at": "2026-03-17T10:30:00"
  }
]
```

**Error (404):**
```json
{
  "detail": "User with id 999 not found"
}
```

---

### 2. Get Single Dashboard
**GET** `/api/dashboards/{dashboard_id}`

Retrieve a specific dashboard.

**Path Parameters:**
- `dashboard_id` (int, required): Dashboard ID

**Query Parameters:**
- `user_id` (int, required): User ID (for authorization)

**Response (200 OK):**
```json
{
  "id": 1,
  "user_id": 1,
  "name": "Sales Dashboard",
  "description": "Q1 Sales metrics",
  "layout_config": null,
  "created_at": "2026-03-17T10:30:00",
  "updated_at": "2026-03-17T10:30:00"
}
```

**Error (404):**
```json
{
  "detail": "Dashboard with id 999 not found"
}
```

---

### 3. Create Dashboard
**POST** `/api/dashboards`

Create a new dashboard.

**Query Parameters:**
- `user_id` (int, required): User ID (owner)

**Request Body:**
```json
{
  "name": "New Dashboard",
  "description": "Dashboard description (optional)"
}
```

**Response (201 Created):**
```json
{
  "id": 2,
  "user_id": 1,
  "name": "New Dashboard",
  "description": "Dashboard description",
  "layout_config": null,
  "created_at": "2026-03-17T10:35:00",
  "updated_at": "2026-03-17T10:35:00"
}
```

**Validation Errors (400):**
```json
{
  "detail": "Please fill the field: name"
}
```

**User Not Found (404):**
```json
{
  "detail": "User with id 999 not found"
}
```

---

### 4. Update Dashboard
**PUT** `/api/dashboards/{dashboard_id}`

Update an existing dashboard.

**Path Parameters:**
- `dashboard_id` (int, required): Dashboard ID

**Query Parameters:**
- `user_id` (int, required): User ID (for authorization)

**Request Body:**
```json
{
  "name": "Updated Name",
  "description": "Updated description"
}
```

**Response (200 OK):**
```json
{
  "id": 1,
  "user_id": 1,
  "name": "Updated Name",
  "description": "Updated description",
  "layout_config": null,
  "created_at": "2026-03-17T10:30:00",
  "updated_at": "2026-03-17T10:40:00"
}
```

**Error (404):**
```json
{
  "detail": "Dashboard with id 999 not found"
}
```

---

### 5. Delete Dashboard
**DELETE** `/api/dashboards/{dashboard_id}`

Delete a dashboard.

**Path Parameters:**
- `dashboard_id` (int, required): Dashboard ID

**Query Parameters:**
- `user_id` (int, required): User ID (for authorization)

**Response (204 No Content):**
Empty response

**Error (404):**
```json
{
  "detail": "Dashboard with id 999 not found"
}
```

---

### 6. Save Dashboard Layout
**POST** `/api/dashboards/{dashboard_id}/layout`

Save or update the layout configuration for a dashboard.

**Path Parameters:**
- `dashboard_id` (int, required): Dashboard ID

**Query Parameters:**
- `user_id` (int, required): User ID (for authorization)

**Request Body:**
```json
{
  "layout_config": {
    "columns": 12,
    "widgets": [
      {
        "id": 1,
        "x": 0,
        "y": 0,
        "width": 6,
        "height": 4
      },
      {
        "id": 2,
        "x": 6,
        "y": 0,
        "width": 6,
        "height": 4
      }
    ]
  }
}
```

**Response (200 OK):**
```json
{
  "id": 1,
  "user_id": 1,
  "name": "Sales Dashboard",
  "description": "Q1 Sales metrics",
  "layout_config": "{\"columns\": 12, \"widgets\": [...]}",
  "created_at": "2026-03-17T10:30:00",
  "updated_at": "2026-03-17T10:45:00"
}
```

**Error (404):**
```json
{
  "detail": "Dashboard with id 999 not found"
}
```

---

## Usage Examples

### Using curl

```bash
# Create a new dashboard
curl -X POST "http://localhost:8000/api/dashboards?user_id=1" \
  -H "Content-Type: application/json" \
  -d '{"name": "Sales Dashboard", "description": "Q1 metrics"}'

# Get all dashboards
curl "http://localhost:8000/api/dashboards?user_id=1"

# Get specific dashboard
curl "http://localhost:8000/api/dashboards/1?user_id=1"

# Update dashboard
curl -X PUT "http://localhost:8000/api/dashboards/1?user_id=1" \
  -H "Content-Type: application/json" \
  -d '{"name": "Updated Name"}'

# Delete dashboard
curl -X DELETE "http://localhost:8000/api/dashboards/1?user_id=1"

# Save layout
curl -X POST "http://localhost:8000/api/dashboards/1/layout?user_id=1" \
  -H "Content-Type: application/json" \
  -d '{"layout_config": {"columns": 12, "widgets": [...]}}'
```

### Using Python (requests)

```python
import requests

BASE_URL = "http://localhost:8000"
user_id = 1

# Create dashboard
response = requests.post(
    f"{BASE_URL}/api/dashboards?user_id={user_id}",
    json={"name": "Sales Dashboard", "description": "Q1 metrics"}
)
dashboard = response.json()
dashboard_id = dashboard["id"]

# Get dashboards
response = requests.get(f"{BASE_URL}/api/dashboards?user_id={user_id}")
dashboards = response.json()

# Get specific dashboard
response = requests.get(
    f"{BASE_URL}/api/dashboards/{dashboard_id}?user_id={user_id}"
)
dashboard = response.json()

# Update dashboard
response = requests.put(
    f"{BASE_URL}/api/dashboards/{dashboard_id}?user_id={user_id}",
    json={"name": "Updated Name"}
)

# Delete dashboard
response = requests.delete(
    f"{BASE_URL}/api/dashboards/{dashboard_id}?user_id={user_id}"
)
```

---

## Validation Rules

- **name**: Required, min 1 char, max 255 chars
- **description**: Optional, max 255 chars
- **user_id**: Must be valid user in database
- **dashboard_id**: Must exist and belong to user

---

## Status Codes

- **200**: Success
- **201**: Created
- **204**: No Content (delete success)
- **400**: Bad Request (validation error)
- **404**: Not Found
- **500**: Internal Server Error

---

## API Documentation

Interactive API documentation available at:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
>>>>>>> 8477372561a78192a9ac3e0382cd283fdef14b77
