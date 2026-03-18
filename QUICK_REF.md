# Quick Reference Card

## 🎯 Dashboard Builder

### Access
- **URL**: http://localhost:3000
- **Path**: Dashboard List → Click "Edit"

### Add Charts (DRAG & DROP)
1. Find chart type in **right sidebar**
2. **Click & drag** chart to canvas
3. **Drop** on canvas (turns blue)
4. **Enter title** when prompted
5. ✅ Chart added!

### Quick Add (No Drag)
- Click **"➕ Add Default Chart"** button
- Instantly adds Bar Chart

### Delete Chart
- Click **"✕"** on chart card
- Confirm deletion

### Save Dashboard
- Click **"💾 Save"** button
- Dashboard persists to database

---

## 📊 5 Chart Types

| Icon | Chart | Purpose |
|------|-------|---------|
| 📊 | Bar | Compare values |
| 📈 | Line | Show trends |
| 🥧 | Pie | Show percentages |
| 📋 | Table | Show data rows |
| 🎯 | KPI | Show metrics |

---

## 🖱️ Drag & Drop Flow

```
1. See chart in sidebar
        ↓
2. Click & hold chart
        ↓
3. Drag to canvas
        ↓
4. Canvas glows blue
        ↓
5. Release to drop
        ↓
6. Enter title
        ↓
7. Chart appears! ✅
```

---

## 🔗 All URLs

| Component | URL |
|-----------|-----|
| Dashboard App | http://localhost:3000 |
| Backend API | http://localhost:8000 |
| API Docs (Swagger) | http://localhost:8000/docs |
| API Docs (ReDoc) | http://localhost:8000/redoc |
| Health Check | http://localhost:8000/health |

---

## 🎯 Keyboard Shortcuts

- `F5` - Refresh page
- `F12` - Open Developer Tools
- `Escape` - Cancel dialog
- `Ctrl+S` - Save (browser save, not app save)

---

## 📝 Tips

✅ **Do this:**
- Give meaningful chart titles
- Mix different chart types
- Save frequently
- Use quick add for speed

❌ **Don't do this:**
- Forget to save changes
- Use generic chart names
- Add too many charts at once (confusing)
- Close browser without saving

---

## 🆘 Quick Troubleshooting

| Issue | Solution |
|-------|----------|
| Drag not working | Refresh page (F5), restart frontend |
| Chart not saving | Click Save button, check backend |
| Can't see charts | Scroll down canvas area |
| Backend not responding | Check `python main.py` running |
| Frontend won't load | Check `npm run dev` running |

---

## 📞 Emergency Help

**Backend Down?**
```powershell
cd C:\Users\lalit\halleyx\backend
python main.py
```

**Frontend Down?**
```powershell
$env:Path += ";C:\Program Files\nodejs"
cd C:\Users\lalit\halleyx\frontend
npm run dev
```

---

**Created**: March 17, 2026
**Version**: 1.0
**Status**: ✅ Ready to Use
