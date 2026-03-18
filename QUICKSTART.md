# Quick Start Guide

## 5-Minute Setup

### Prerequisites

- Python 3.8+
- Node.js 16+
- Git

### Backend Setup (2 minutes)

```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Run server
python main.py
```

✅ Backend ready at: `http://localhost:8000`

### Frontend Setup (2 minutes)

```bash
cd frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

✅ Frontend ready at: `http://localhost:3000`

### Seed Sample Data (1 minute)

```bash
# In a new terminal
curl -X POST "http://localhost:8000/api/data/orders/seed?user_id=1"
```

## First Time Usage

1. **Open Frontend**: http://localhost:3000
2. **Create Dashboard**: Click "+ New Dashboard"
3. **Name It**: Enter "My First Dashboard"
4. **Edit Dashboard**: Click "Edit" button
5. **Add Widgets**: 
   - Click "📊 Bar Chart"
   - Enter widget name
   - Widget added!
6. **Save**: Click "💾 Save"

## API Testing

### Create Dashboard

```bash
curl -X POST "http://localhost:8000/api/dashboards?user_id=1" \
  -H "Content-Type: application/json" \
  -d '{"name":"Sales Dashboard","description":"Q1 Sales"}'
```

### Get Orders

```bash
curl "http://localhost:8000/api/data/orders?user_id=1"
```

### View API Docs

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Project Structure Overview

```
halleyx/
├── backend/           # FastAPI REST API
│   ├── app/
│   │   ├── models/   # Database models
│   │   ├── routes/   # API endpoints
│   │   └── schemas/  # Data validation
│   ├── main.py       # Entry point
│   └── requirements.txt
│
├── frontend/         # Vue 3 Web App
│   ├── src/
│   │   ├── pages/    # Route pages
│   │   ├── components/ # Reusable components
│   │   └── stores/   # State management
│   ├── package.json
│   └── index.html
│
└── README.md         # Full documentation
```

## Common Tasks

### Add New Widget Type

1. **Backend**: Add widget type to `WIDGET_TYPES` in schema
2. **Frontend**: Create component in `src/components/`
3. **API**: Update data endpoints

### Add New Data Source

1. **Backend**: Create new API endpoint in `app/routes/data.py`
2. **Frontend**: Add to `fetchData` in store
3. **Widget**: Update widget config

### Customize Styling

Edit `frontend/tailwind.config.js` and `frontend/src/assets/styles.css`

## Troubleshooting

### Backend won't start

```bash
# Check if port 8000 is in use
lsof -i :8000

# Check Python version
python --version

# Check dependencies
pip install -r requirements.txt --upgrade
```

### Frontend won't start

```bash
# Clear npm cache
npm cache clean --force

# Reinstall
rm -rf node_modules package-lock.json
npm install

# Start
npm run dev
```

### API errors

- Check `.env` file
- Verify database exists
- Check browser console for network errors
- Review API logs

## Environment Variables

### Backend (.env)

```env
DATABASE_URL=sqlite:///./dashboard_builder.db
ENV=development
DEBUG=true
```

### Frontend (.env)

Create `frontend/.env.local`:
```env
VITE_API_URL=http://localhost:8000
```

## Database

Default: SQLite at `dashboard_builder.db`

View data:
```bash
sqlite3 dashboard_builder.db
.schema
.tables
SELECT * FROM dashboards;
```

## Performance Tips

1. **Frontend Build**: `npm run build` for production
2. **Backend**: Use Gunicorn for production
3. **Database**: Add indexes for frequently queried columns
4. **Caching**: Enable Redis for session management

## Next Steps

- Read [README.md](README.md) for full documentation
- Check [API_DASHBOARDS.md](backend/API_DASHBOARDS.md) for API details
- Review [DEPLOYMENT.md](DEPLOYMENT.md) for production setup

## Getting Help

- **API Docs**: http://localhost:8000/docs
- **GitHub Issues**: Create an issue for bugs
- **Documentation**: See README.md and API docs

---

Enjoy building dashboards! 🎉
