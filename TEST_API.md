# Quick API Test

## Backend Status
✅ Running on http://localhost:8000

## Test Commands

### 1. List Dashboards
```
curl -X GET "http://localhost:8000/api/dashboards?user_id=1"
```

### 2. Create Dashboard
```
curl -X POST "http://localhost:8000/api/dashboards?user_id=1" \
  -H "Content-Type: application/json" \
  -d '{"name":"My Dashboard","description":"Test"}'
```

### 3. View Swagger API Docs
Visit: http://localhost:8000/docs

## Frontend Status
✅ Running on http://localhost:3000

## How to Create a Dashboard

1. Open http://localhost:3000 in your browser
2. Click "+ New Dashboard" button
3. Enter dashboard name (e.g., "My First Dashboard")
4. Enter description (optional)
5. Click "Create" button
6. Wait for the modal to close
7. You should see the new dashboard in the list

## If Dashboard Creation Fails

Check the browser console (F12 > Console):
1. Open http://localhost:3000
2. Press F12 to open Developer Tools
3. Click the "Console" tab
4. Try to create a dashboard
5. Look for any error messages
6. Screenshot and share the errors

## API Endpoints Available

- `GET /api/dashboards?user_id=1` - List all dashboards
- `POST /api/dashboards?user_id=1` - Create dashboard
- `GET /api/dashboards/{id}?user_id=1` - Get dashboard
- `PUT /api/dashboards/{id}?user_id=1` - Update dashboard
- `DELETE /api/dashboards/{id}?user_id=1` - Delete dashboard
- `GET /api/health` - Health check
- `GET /docs` - Swagger API docs
- `GET /redoc` - ReDoc API docs

## Troubleshooting

### Dashboard doesn't create:
1. Check browser console for errors (F12)
2. Check backend terminal for request logs
3. Verify user_id=1 is being sent

### Frontend doesn't load:
1. Verify frontend is running: `npm run dev` in frontend folder
2. Check for build errors in terminal
3. Try http://localhost:3000 in different browser

### API not responding:
1. Verify backend is running: `python main.py` in backend folder
2. Check http://localhost:8000/health
3. Restart backend if needed
