# Custom Dashboard Builder Web Application

A comprehensive, full-stack dashboard builder with drag-and-drop functionality, multiple chart types, and responsive design.

## ✨ Features

- 🎨 **Drag & Drop Interface** - Intuitive widget arrangement
- 📊 **Multiple Chart Types** - Bar, Line, Pie, Area, Scatter charts
- 📋 **Data Table Widget** - Sortable, paginated data display
- 🎯 **KPI Cards** - Single metric displays
- 📱 **Responsive Design** - Desktop (12-col), Tablet (8-col), Mobile (4-col) grids
- 💾 **Persistent Storage** - Save and load dashboard layouts
- 📈 **Real-time Data** - Live aggregation and filtering
- 🔄 **Auto-layout Engine** - Smart widget positioning with grid validation

## 🧱 Tech Stack

- **Frontend**: Vue 3 (Composition API) + Tailwind CSS + Vite
- **Backend**: FastAPI (Python) + SQLAlchemy
- **Database**: SQLite3
- **Charts**: Chart.js with vue-chartjs
- **State Management**: Pinia
- **HTTP Client**: Axios

## 📁 Project Structure

```
halleyx/
├── backend/                      # FastAPI Application
│   ├── app/
│   │   ├── models/              # SQLAlchemy ORM models
│   │   │   ├── user.py
│   │   │   ├── dashboard.py
│   │   │   ├── widget.py
│   │   │   ├── widget_layout.py
│   │   │   ├── widget_config.py
│   │   │   └── customer_orders.py
│   │   ├── routes/              # API endpoints
│   │   │   ├── dashboards.py
│   │   │   ├── widgets.py
│   │   │   └── data.py
│   │   ├── schemas/             # Pydantic validation schemas
│   │   ├── database.py          # SQLAlchemy setup
│   │   └── layout_engine.py     # Grid layout engine
│   ├── main.py                  # FastAPI entry point
│   ├── requirements.txt
│   ├── .env
│   ├── API_DASHBOARDS.md
│   ├── API_WIDGETS.md
│   └── API_DATA.md
│
├── frontend/                     # Vue 3 Application
│   ├── src/
│   │   ├── components/          # Reusable components
│   │   │   ├── ChartWidget.vue
│   │   │   ├── KPICard.vue
│   │   │   └── TableWidget.vue
│   │   ├── pages/               # Route pages
│   │   │   ├── DashboardList.vue
│   │   │   ├── DashboardView.vue
│   │   │   └── DashboardBuilder.vue
│   │   ├── stores/              # Pinia state stores
│   │   │   ├── dashboard.js
│   │   │   └── data.js
│   │   ├── router/              # Vue Router config
│   │   │   └── index.js
│   │   ├── utils/               # Helper utilities
│   │   │   ├── api.js
│   │   │   └── helpers.js
│   │   ├── assets/
│   │   │   └── styles.css
│   │   ├── App.vue
│   │   └── main.js
│   ├── index.html
│   ├── vite.config.js
│   ├── package.json
│   ├── tailwind.config.js
│   └── postcss.config.js
│
└── README.md
```

## 🚀 Getting Started

### Backend Setup

1. **Install Dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. **Configure Environment**
   ```bash
   # Edit .env file if needed
   cat .env
   ```

3. **Run Server**
   ```bash
   python main.py
   ```

   Server will start at: `http://localhost:8000`

4. **Seed Sample Data**
   ```bash
   curl -X POST "http://localhost:8000/api/data/orders/seed?user_id=1"
   ```

**Backend Endpoints:**
- REST API: `http://localhost:8000/api`
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### Frontend Setup

1. **Install Dependencies**
   ```bash
   cd frontend
   npm install
   ```

2. **Run Development Server**
   ```bash
   npm run dev
   ```

   Frontend will start at: `http://localhost:3000`

3. **Build for Production**
   ```bash
   npm run build
   ```

## 📚 API Documentation

### Dashboard APIs

**Base URL**: `http://localhost:8000/api/dashboards`

- `GET /` - List user dashboards
- `GET /{id}` - Get specific dashboard
- `POST /` - Create new dashboard
- `PUT /{id}` - Update dashboard
- `DELETE /{id}` - Delete dashboard
- `POST /{id}/layout` - Save layout configuration

See [API_DASHBOARDS.md](backend/API_DASHBOARDS.md) for details.

### Widget APIs

**Base URL**: `http://localhost:8000/api/widgets`

- `GET /dashboard/{dashboard_id}` - Get widgets by dashboard
- `GET /{id}` - Get specific widget
- `POST /` - Create widget
- `PUT /{id}` - Update widget
- `DELETE /{id}` - Delete widget
- `POST /{id}/layout` - Update layout only
- `POST /{id}/config` - Update config only

See [API_WIDGETS.md](backend/API_WIDGETS.md) for details.

### Data APIs

**Base URL**: `http://localhost:8000/api/data`

- `GET /orders` - Get orders with filtering
- `GET /orders/summary` - Get aggregated metrics
- `GET /orders/by-category` - Orders by category
- `GET /orders/by-date` - Orders by date
- `GET /orders/top-products` - Top products
- `POST /orders` - Create order
- `POST /orders/seed` - Seed sample data

See [API_DATA.md](backend/API_DATA.md) for details.

## 🗂️ Database Schema

### Users Table
```sql
id, username, email, password_hash, created_at, updated_at
```

### Dashboards Table
```sql
id, user_id (FK), name, description, layout_config (JSON), created_at, updated_at
```

### Widgets Table
```sql
id, dashboard_id (FK), widget_type, title, data_source, created_at, updated_at
```

### Widget Layout Table
```sql
id, widget_id (FK), x, y, width, height, created_at, updated_at
```

### Widget Config Table
```sql
id, widget_id (FK), config (JSON), created_at, updated_at
```

### Customer Orders Table
```sql
id, customer_id, customer_name, product_name, category, quantity, 
unit_price, total_amount, order_date, status, created_at, updated_at
```

## 📊 Widget Types

| Type | Description | Data Source |
|------|-------------|------------|
| `bar` | Bar Chart | Category or Date |
| `line` | Line Chart | Date |
| `pie` | Pie Chart | Category |
| `area` | Area Chart | Date |
| `scatter` | Scatter Plot | Custom |
| `table` | Data Table | Orders |
| `kpi` | KPI Card | Revenue, Orders, etc. |

## 📱 Responsive Grid

| Breakpoint | Width | Columns |
|-----------|-------|---------|
| Mobile | < 768px | 4 |
| Tablet | 768px - 1024px | 8 |
| Desktop | ≥ 1024px | 12 |

Widgets auto-reflow and stack based on breakpoint.

## 🎯 Layout Engine Features

- ✅ Grid validation (4/8/12 columns)
- ✅ Overlap detection
- ✅ Auto-wrap algorithm
- ✅ Responsive scaling
- ✅ Position validation
- ✅ Height calculation

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest tests/ -v
```

### Frontend Tests
```bash
cd frontend
npm run test
```

## 📋 Validation Rules

### Dashboard
- `name`: Required, max 255 chars
- `description`: Optional, max 255 chars

### Widget
- `title`: Required, max 255 chars
- `widget_type`: Required (bar, line, pie, area, scatter, table, kpi)
- `x`, `y`: Grid position (0-based)
- `width`: 1-12 (grid units)
- `height`: 1-12 (grid units)

### Order
- `customer_name`: Required
- `product_name`: Required
- `quantity`: ≥ 1
- `unit_price`: > 0
- `order_date`: Valid date

## 🔐 Security

- ✅ User-scoped data access
- ✅ Authorization checks
- ✅ CORS configured
- ✅ Input validation
- ✅ Error handling

**TODO for Production:**
- Add authentication (JWT)
- Use environment variables for secrets
- Restrict CORS origins
- Add rate limiting
- Database encryption

## 🚀 Deployment

### Backend (Production)
```bash
cd backend
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 main:app
```

### Frontend (Production)
```bash
cd frontend
npm run build
# Serve dist/ folder with nginx or similar
```

## 📈 Development Progress

- ✅ STEP 1: FastAPI project setup
- ✅ STEP 2: Database models
- ✅ STEP 3: Dashboard CRUD APIs
- ✅ STEP 4: Widget CRUD APIs
- ✅ STEP 5: Layout engine
- ✅ STEP 6: Data APIs (customer orders)
- ✅ STEP 7: Vue 3 project setup
- ✅ STEP 8: Dashboard UI pages
- ✅ STEP 9: Drag & drop builder
- ✅ STEP 10: Widget components
- ✅ STEP 11: Configuration panel
- ✅ STEP 12: Responsive behavior
- ✅ STEP 13: Frontend-backend integration
- ✅ STEP 14: Save & load dashboard
- ⏳ STEP 15: Testing & optimization

## 🤝 Contributing

1. Create a feature branch
2. Commit changes
3. Push to branch
4. Open pull request

## 📝 License

MIT License

## 🆘 Support

For issues or questions, please check the API documentation or create an issue in the repository.

---

**Last Updated**: March 17, 2026
**Version**: 1.0.0
