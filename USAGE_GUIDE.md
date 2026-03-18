# 🎯 Complete Setup & Usage Guide

## ✅ Current Status

| Component | Status | URL |
|-----------|--------|-----|
| **Backend (FastAPI)** | ✅ Running | http://localhost:8000 |
| **Frontend (Vue 3)** | ✅ Running | http://localhost:3000 |
| **Database** | ✅ SQLite | `backend/dashboard_builder.db` |
| **Default User** | ✅ Created (ID: 1) | `admin@example.com` |

---

## 🚀 Quick Start

### Access the Application
Open your browser and go to: **http://localhost:3000**

### Create Your First Dashboard

1. **Click "+ New Dashboard"** button in the top right
2. **Enter Dashboard Details:**
   - Name: e.g., "Sales Dashboard"
   - Description: e.g., "Track monthly sales"
3. **Click "Create"** button
4. ✅ Dashboard appears in the list

### Add Widgets to Dashboard

1. **Click "Edit"** button on your dashboard
2. **Click "+ Add Widget"** in the configuration panel
3. **Select Widget Type:**
   - 📊 **Bar Chart** - Display data as bars
   - 📈 **Line Chart** - Show trends over time
   - 🥧 **Pie Chart** - Show proportions
   - 📋 **Table** - Display detailed data
   - 🔢 **KPI Card** - Show key metrics
4. **Widget appears** on the canvas
5. **Drag to move** | **Resize** | **Delete** with buttons
6. **Click "Save"** when done

---

## 🔌 API Endpoints

### Health Check
```bash
GET http://localhost:8000/health
Response: {"status":"healthy"}
```

### Dashboard APIs
```bash
# List dashboards
GET http://localhost:8000/api/dashboards?user_id=1

# Create dashboard
POST http://localhost:8000/api/dashboards?user_id=1
Body: {"name":"My Dashboard","description":"Test"}

# Get specific dashboard
GET http://localhost:8000/api/dashboards/{id}?user_id=1

# Update dashboard
PUT http://localhost:8000/api/dashboards/{id}?user_id=1
Body: {"name":"Updated Name","description":"Updated Description"}

# Delete dashboard
DELETE http://localhost:8000/api/dashboards/{id}?user_id=1
```

### Widget APIs
```bash
# Get widgets for a dashboard
GET http://localhost:8000/api/widgets/dashboard/{dashboard_id}?user_id=1

# Create widget
POST http://localhost:8000/api/widgets?user_id=1
Body: {
  "dashboard_id": 1,
  "widget_type": "bar",
  "title": "Sales Chart",
  "data_source": "orders"
}

# Update widget
PUT http://localhost:8000/api/widgets/{id}?user_id=1

# Delete widget
DELETE http://localhost:8000/api/widgets/{id}?user_id=1
```

### Data APIs
```bash
# Get orders
GET http://localhost:8000/api/data/orders?user_id=1

# Get orders summary
GET http://localhost:8000/api/data/orders/summary?user_id=1

# Seed sample data
POST http://localhost:8000/api/data/orders/seed?user_id=1
```

---

## 📖 Interactive API Documentation

### Swagger UI (Recommended)
Open: **http://localhost:8000/docs**
- Try all API endpoints directly
- See request/response schemas
- Test with sample data

### ReDoc
Open: **http://localhost:8000/redoc**
- Beautiful API documentation
- Read-only reference

---

## 🛠️ Terminal Commands

### Start Backend (if stopped)
```powershell
cd C:\Users\lalit\halleyx\backend
python main.py
```

### Start Frontend (if stopped)
```powershell
# Set Node.js path
$env:Path += ";C:\Program Files\nodejs"

cd C:\Users\lalit\halleyx\frontend
npm run dev
```

### Run Tests (Backend)
```powershell
cd C:\Users\lalit\halleyx\backend
pytest tests/ -v
```

### Seed Sample Data
```powershell
$body = '{"user_id":1}'
Invoke-WebRequest -Uri "http://localhost:8000/api/data/orders/seed?user_id=1" -Method POST -UseBasicParsing
```

---

## 📊 Available Widget Types

| Widget | Description | Data Source |
|--------|-------------|-------------|
| **Bar Chart** | Compare values across categories | customer_orders |
| **Line Chart** | Show trends over time | customer_orders |
| **Pie Chart** | Display proportions | customer_orders |
| **Area Chart** | Show cumulative trends | customer_orders |
| **Table** | Display raw data | customer_orders |
| **KPI Card** | Show single metric | customer_orders |

---

## 🎨 Responsive Breakpoints

| Device | Grid Columns | Breakpoint |
|--------|------------|-----------|
| Mobile | 4 columns | < 640px |
| Tablet | 8 columns | 640px - 1024px |
| Desktop | 12 columns | > 1024px |

Dashboards automatically adapt to screen size!

---

## 🐛 Troubleshooting

### Dashboard Creation Not Working

**Solution 1: Check Browser Console**
1. Open http://localhost:3000
2. Press `F12` to open Developer Tools
3. Go to **Console** tab
4. Try creating a dashboard
5. Look for red error messages
6. Screenshot and note the error

**Solution 2: Verify Backend**
```powershell
# Test API is responding
Invoke-WebRequest "http://localhost:8000/health" -UseBasicParsing
# Should show: {"status":"healthy"}
```

**Solution 3: Check User Exists**
```powershell
# Get dashboards (should return [] if none exist)
Invoke-WebRequest "http://localhost:8000/api/dashboards?user_id=1" -UseBasicParsing
# If error says "User not found", backend needs restart
```

### Frontend Shows "Cannot Connect to Server"

**Solution 1: Restart Frontend**
```powershell
# Stop frontend (press Ctrl+C in the terminal)
# Then restart:
$env:Path += ";C:\Program Files\nodejs"
cd C:\Users\lalit\halleyx\frontend
npm run dev
```

**Solution 2: Check Port 3000**
```powershell
# See what's using port 3000
netstat -ano | findstr ":3000"
```

### Backend Not Starting

**Solution 1: Check Python Installation**
```powershell
python --version  # Should be 3.8+
```

**Solution 2: Install Dependencies**
```powershell
cd C:\Users\lalit\halleyx\backend
pip install -r requirements.txt
```

**Solution 3: Check Port 8000**
```powershell
# See what's using port 8000
netstat -ano | findstr ":8000"
```

---

## 📁 Project Structure

```
c:\Users\lalit\halleyx\
├── backend/                    # FastAPI backend
│   ├── main.py                # Entry point
│   ├── app/
│   │   ├── models/            # Database models
│   │   ├── routes/            # API endpoints
│   │   ├── schemas/           # Pydantic schemas
│   │   ├── database.py        # Database config
│   │   └── layout_engine.py   # Grid logic
│   ├── tests/                 # Test suite
│   ├── requirements.txt       # Python dependencies
│   └── dashboard_builder.db   # SQLite database
│
├── frontend/                  # Vue 3 frontend
│   ├── src/
│   │   ├── pages/            # Page components
│   │   ├── components/       # Reusable components
│   │   ├── stores/           # Pinia state management
│   │   ├── router/           # Vue Router config
│   │   ├── utils/            # Helper functions
│   │   └── main.js           # Entry point
│   ├── package.json          # Node dependencies
│   └── index.html            # HTML template
│
├── README.md                 # Main documentation
├── QUICKSTART.md             # 5-minute setup
├── API_*.md                  # API documentation
└── DEPLOYMENT.md             # Production guide
```

---

## 🔑 Key Features

✅ **Dashboard Management**
- Create, read, update, delete dashboards
- Automatic timestamps
- User-scoped data

✅ **Widget System**
- Add multiple widget types
- Drag & resize widgets
- Responsive grid layout
- Auto-wrap on smaller screens

✅ **Data Visualization**
- Chart.js integration
- Multiple chart types
- Real-time data updates
- Automatic data aggregation

✅ **Responsive Design**
- Mobile friendly (4-column)
- Tablet optimized (8-column)
- Desktop full-featured (12-column)
- Works on all screen sizes

✅ **API Documentation**
- Swagger UI for interactive testing
- ReDoc for beautiful reference
- Comprehensive examples
- Error message documentation

---

## 🚀 Next Steps

1. ✅ **Create a Dashboard** - Try creating your first dashboard
2. ✅ **Add Widgets** - Add different widget types
3. ✅ **Seed Data** - Add sample data with the seed endpoint
4. ✅ **Explore APIs** - Visit http://localhost:8000/docs
5. ✅ **Customize** - Modify colors, fonts, and layouts

---

## 📞 Support

### For Errors
1. Check the browser console (F12)
2. Check the backend terminal for error messages
3. Verify both servers are running
4. Try restarting the application

### For Questions
Refer to:
- [README.md](README.md) - Full documentation
- [API Documentation](http://localhost:8000/docs) - Interactive API docs
- [Source Code](backend/app/) - Inline code comments

---

## ✨ You're All Set!

Your Custom Dashboard Builder is ready to use.

**Start here:** http://localhost:3000

**Good luck! 🎉**
