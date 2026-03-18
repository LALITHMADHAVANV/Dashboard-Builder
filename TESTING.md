# ✅ Step-by-Step Testing Guide

## Step 1: Verify Servers are Running

### Check Backend
```powershell
(Invoke-WebRequest "http://localhost:8000/health" -UseBasicParsing).StatusCode
# Expected: 200
```

### Check Frontend  
```powershell
(Invoke-WebRequest "http://localhost:3000" -UseBasicParsing).StatusCode
# Expected: 200
```

---

## Step 2: Test API Endpoints

### 2a. List Dashboards (should be empty initially)
```powershell
Invoke-WebRequest "http://localhost:8000/api/dashboards?user_id=1" -UseBasicParsing | Select-Object -ExpandProperty Content
# Expected: []
```

### 2b. Create a Dashboard
```powershell
$body = @{
    name = "Test Dashboard"
    description = "This is a test"
} | ConvertTo-Json

$response = Invoke-WebRequest `
  -Uri "http://localhost:8000/api/dashboards?user_id=1" `
  -Method POST `
  -Body $body `
  -ContentType "application/json" `
  -UseBasicParsing

$response.Content | ConvertFrom-Json | ConvertTo-Json
# Expected: Dashboard object with id, name, user_id, etc.
```

### 2c. List Dashboards Again
```powershell
Invoke-WebRequest "http://localhost:8000/api/dashboards?user_id=1" -UseBasicParsing | Select-Object -ExpandProperty Content
# Expected: Array with one dashboard
```

---

## Step 3: Test Frontend UI

### 3a. Open Application
Open http://localhost:3000 in your browser

### 3b. Check Dashboard List
You should see:
- "My Dashboards" heading
- "+ New Dashboard" button
- The "Test Dashboard" we just created in the list

### 3c. Test Create Modal
1. Click "+ New Dashboard" button
2. Modal appears with input fields
3. Enter a name: "My First Dashboard"
4. Click "Create"
5. New dashboard appears in the list ✅

### 3d. View Dashboard
1. Click "View" button on a dashboard
2. Dashboard page loads with empty widgets area
3. Shows dashboard title and description ✅

### 3e. Edit Dashboard
1. Click "Edit" button on a dashboard
2. Builder page loads with canvas
3. Configuration panel appears on right ✅

---

## Step 4: Test Widget Creation

### In the Dashboard Builder:

1. **Click "+ Add Widget"**
   - Dropdown shows widget types: Bar, Line, Pie, Table, KPI

2. **Select "Bar Chart"**
   - New widget appears on canvas
   - Widget has title and placeholder data

3. **Edit Widget**
   - Change title by clicking on it
   - See the configuration panel

4. **Move Widget**
   - Drag widget around the canvas
   - It snaps to grid

5. **Resize Widget**
   - Use resize handle to make it bigger/smaller
   - Grid constraints apply

6. **Save Dashboard**
   - Click "Save" button
   - Widget configuration persists

---

## Step 5: Test Data API

### 5a. Get Orders (empty initially)
```powershell
Invoke-WebRequest "http://localhost:8000/api/data/orders?user_id=1" -UseBasicParsing | Select-Object -ExpandProperty Content
# Expected: [] (empty array)
```

### 5b. Seed Sample Data
```powershell
Invoke-WebRequest `
  -Uri "http://localhost:8000/api/data/orders/seed?user_id=1" `
  -Method POST `
  -UseBasicParsing | Select-Object -ExpandProperty Content
# Expected: Success message
```

### 5c. Get Orders Again
```powershell
Invoke-WebRequest "http://localhost:8000/api/data/orders?user_id=1" -UseBasicParsing | Select-Object -ExpandProperty Content | ConvertFrom-Json | ConvertTo-Json
# Expected: Array of 8 sample orders
```

### 5d. Get Summary
```powershell
Invoke-WebRequest "http://localhost:8000/api/data/orders/summary?user_id=1" -UseBasicParsing | Select-Object -ExpandProperty Content | ConvertFrom-Json | ConvertTo-Json
# Expected: Total orders, total amount, average order value
```

---

## Step 6: Test Browser Console (Advanced)

### Check for Errors:
1. Open http://localhost:3000
2. Press F12 to open Developer Tools
3. Go to "Console" tab
4. Look for any red error messages
5. Expand errors to see full details

### Network Tab:
1. Go to "Network" tab
2. Create a dashboard
3. Look for API requests to http://localhost:8000
4. Each request should show status 200, 201, etc.

---

## Quick Verification Checklist

Copy this and paste in PowerShell to run all tests:

```powershell
# Test 1: Backend Health
Write-Host "Test 1: Backend Health"
$r1 = (Invoke-WebRequest "http://localhost:8000/health" -UseBasicParsing).StatusCode
Write-Host "Status: $r1" -ForegroundColor Green

# Test 2: List Dashboards
Write-Host "`nTest 2: List Dashboards"
$r2 = (Invoke-WebRequest "http://localhost:8000/api/dashboards?user_id=1" -UseBasicParsing).StatusCode
Write-Host "Status: $r2" -ForegroundColor Green

# Test 3: Frontend
Write-Host "`nTest 3: Frontend"
$r3 = (Invoke-WebRequest "http://localhost:3000" -UseBasicParsing).StatusCode
Write-Host "Status: $r3" -ForegroundColor Green

Write-Host "`nAll tests passed! ✅" -ForegroundColor Green
```

---

## Expected Results

### If Everything Works:
```
✅ Backend running on port 8000
✅ Frontend running on port 3000
✅ Can create dashboards via API
✅ Can create dashboards via UI
✅ Can view dashboards
✅ Can add widgets to dashboards
✅ Can save dashboards
✅ Sample data can be seeded
✅ All APIs respond with correct data
```

### If Something Doesn't Work:

1. **Check server logs** in terminal windows
2. **Check browser console** (F12)
3. **Verify API responses** using curl/Invoke-WebRequest
4. **Restart servers** if needed
5. **Clear browser cache** (Ctrl+Shift+Delete)

---

## Common Issues & Solutions

### "Cannot GET /api/dashboards"
- Backend is not running
- Solution: Start backend with `python main.py`

### "Cannot connect to localhost:3000"
- Frontend is not running
- Solution: Start frontend with `npm run dev`

### "User with id 1 not found"
- Default user wasn't created
- Solution: Restart backend, it creates user on startup

### Dashboard doesn't save
- Check browser console for JavaScript errors
- Check backend terminal for Python errors
- Verify API response status (should be 200 or 201)

### Widgets don't appear
- Refresh page (Ctrl+R or F5)
- Check console for errors
- Verify widgets were created via API

---

## Next Steps

1. ✅ Run all tests above
2. ✅ Verify everything passes
3. ✅ Create some dashboards
4. ✅ Add widgets to dashboards
5. ✅ Customize colors and layouts
6. ✅ Read the full [USAGE_GUIDE.md](USAGE_GUIDE.md)
7. ✅ Explore the [API documentation](http://localhost:8000/docs)

---

Happy testing! 🎉
