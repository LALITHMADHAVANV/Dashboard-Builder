# Complete Setup Instructions

## System Requirements

- **OS**: Windows, macOS, or Linux
- **Python**: 3.8 or higher
- **Node.js**: 16 or higher
- **Database**: SQLite (included) or PostgreSQL (optional)

## Installation Steps

### 1. Clone/Extract Project

```bash
cd halleyx
```

### 2. Backend Setup

#### Windows

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run server
python main.py
```

#### macOS/Linux

```bash
cd backend

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run server
python main.py
```

**Expected output:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### 3. Frontend Setup

#### All Systems

```bash
# Open new terminal/tab
cd frontend

# Install dependencies (first time only)
npm install

# Start development server
npm run dev
```

**Expected output:**
```
  VITE v4.x.x  ready in xxx ms

  ➜  Local:   http://localhost:3000/
```

### 4. Verify Installation

1. **Backend API**: http://localhost:8000/health
   - Should return: `{"status": "healthy"}`

2. **Frontend App**: http://localhost:3000
   - Should show Dashboard Builder UI

3. **API Docs**: http://localhost:8000/docs
   - Should show Swagger UI with all endpoints

## Database Setup

### Seed Sample Data

```bash
curl -X POST "http://localhost:8000/api/data/orders/seed?user_id=1"
```

Response:
```json
{
  "message": "Seeded 8 sample orders",
  "count": 8
}
```

### View Database

#### Using SQLite CLI

```bash
sqlite3 backend/dashboard_builder.db

# List tables
.tables

# View schema
.schema dashboards

# Query data
SELECT * FROM dashboards;

# Exit
.quit
```

## Configuration Files

### Backend Configuration

**`backend/.env`**
```env
# Database
DATABASE_URL=sqlite:///./dashboard_builder.db

# Server
HOST=0.0.0.0
PORT=8000

# Environment
ENV=development
DEBUG=true
```

### Frontend Configuration

**`frontend/.env.local`** (create if needed)
```env
VITE_API_URL=http://localhost:8000
VITE_APP_NAME="Dashboard Builder"
```

## Running Tests

### Backend Tests

```bash
cd backend

# Install test dependencies
pip install pytest pytest-asyncio

# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_all.py -v

# Run with coverage
pytest tests/ --cov=app
```

### Frontend Tests

```bash
cd frontend

# Run tests
npm run test

# Run with coverage
npm run test:coverage
```

## Development Workflow

### Making Changes

1. **Backend**: Edit files in `backend/app/`
   - Changes auto-reload with Uvicorn

2. **Frontend**: Edit files in `frontend/src/`
   - Changes auto-reload with Vite hot module replacement

### Creating Database Migrations

1. **Define Model** in `backend/app/models/`
2. **Create Migration** (SQLAlchemy)
3. **Run Migration** `python main.py` on startup

### Adding New API Endpoints

1. **Create Route** in `backend/app/routes/`
2. **Add Schema** in `backend/app/schemas/`
3. **Include Router** in `backend/main.py`
4. **Test** with curl or Swagger UI

### Adding New Vue Components

1. **Create Component** in `frontend/src/components/`
2. **Import in Page** or other components
3. **Hot reload** happens automatically

## Troubleshooting

### Backend Issues

**Port 8000 already in use**
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# macOS/Linux
lsof -i :8000
kill -9 <PID>
```

**Module not found errors**
```bash
# Reinstall dependencies
pip install -r requirements.txt --upgrade

# Verify Python version
python --version  # Should be 3.8+
```

**Database errors**
```bash
# Delete and recreate database
rm backend/dashboard_builder.db
python backend/main.py

# Verify database
sqlite3 backend/dashboard_builder.db .tables
```

### Frontend Issues

**Port 3000 already in use**
```bash
# Windows
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# macOS/Linux
lsof -i :3000
kill -9 <PID>
```

**Node modules issues**
```bash
# Clear cache and reinstall
npm cache clean --force
rm -rf node_modules package-lock.json
npm install
```

**Build errors**
```bash
# Clear dist folder
rm -rf dist

# Rebuild
npm run build
```

### API Connection Issues

1. **Check CORS**: Ensure backend allows frontend origin
2. **Check URL**: Verify API endpoint in `frontend/src/utils/api.js`
3. **Check Backend**: Ensure backend is running on 8000
4. **Check Network**: Browser DevTools → Network tab

## Project File Structure (Reference)

```
halleyx/
├── backend/
│   ├── app/
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── user.py
│   │   │   ├── dashboard.py
│   │   │   ├── widget.py
│   │   │   ├── widget_layout.py
│   │   │   ├── widget_config.py
│   │   │   └── customer_orders.py
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   ├── dashboards.py
│   │   │   ├── widgets.py
│   │   │   └── data.py
│   │   ├── schemas/
│   │   │   ├── __init__.py
│   │   │   └── schemas.py
│   │   ├── __init__.py
│   │   ├── database.py
│   │   └── layout_engine.py
│   ├── tests/
│   │   ├── __init__.py
│   │   ├── test_dashboards.py
│   │   └── test_all.py
│   ├── main.py
│   ├── requirements.txt
│   ├── .env
│   ├── .gitignore
│   ├── API_DASHBOARDS.md
│   ├── API_WIDGETS.md
│   └── API_DATA.md
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── ChartWidget.vue
│   │   │   ├── KPICard.vue
│   │   │   └── TableWidget.vue
│   │   ├── pages/
│   │   │   ├── DashboardList.vue
│   │   │   ├── DashboardView.vue
│   │   │   └── DashboardBuilder.vue
│   │   ├── stores/
│   │   │   ├── dashboard.js
│   │   │   └── data.js
│   │   ├── router/
│   │   │   └── index.js
│   │   ├── utils/
│   │   │   ├── api.js
│   │   │   └── helpers.js
│   │   ├── assets/
│   │   │   └── styles.css
│   │   ├── App.vue
│   │   └── main.js
│   ├── index.html
│   ├── vite.config.js
│   ├── tailwind.config.js
│   ├── postcss.config.js
│   ├── package.json
│   └── .gitignore
│
├── README.md
├── QUICKSTART.md
├── SETUP.md (this file)
└── DEPLOYMENT.md
```

## IDE Setup (Recommended)

### VS Code

1. **Install Extensions**
   - Python (Microsoft)
   - Pylance (Microsoft)
   - Vue - Official (Vue)
   - Tailwind CSS IntelliSense (Bradlly Schofield)
   - Vite (Anthony Fu)

2. **Python Debug Configuration** (`.vscode/launch.json`)
   ```json
   {
     "version": "0.2.0",
     "configurations": [
       {
         "name": "Python: FastAPI",
         "type": "python",
         "request": "launch",
         "module": "uvicorn",
         "args": ["main:app", "--reload"],
         "jinja": true,
         "cwd": "${workspaceFolder}/backend"
       }
     ]
   }
   ```

### PyCharm

1. Configure Python interpreter
2. Mark `backend` as Source Root
3. Run `main.py` with Python configuration

## Performance Tips

1. **Backend**: Use production server (Gunicorn) instead of Uvicorn
2. **Frontend**: Build with `npm run build` for production
3. **Database**: Add indexes for frequently queried columns
4. **Caching**: Enable browser caching for static assets

## Next Steps

1. ✅ Complete setup
2. 📖 Read [README.md](README.md) for full documentation
3. 🚀 Deploy to production using [DEPLOYMENT.md](DEPLOYMENT.md)
4. 📚 Review API documentation:
   - [API_DASHBOARDS.md](backend/API_DASHBOARDS.md)
   - [API_WIDGETS.md](backend/API_WIDGETS.md)
   - [API_DATA.md](backend/API_DATA.md)

## Support

- **Docs**: See README.md and API documentation
- **Issues**: Create GitHub issue with details
- **Debug**: Check browser console and backend logs

---

Happy building! 🎉
