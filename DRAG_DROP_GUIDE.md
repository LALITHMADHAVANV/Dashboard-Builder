# 🎯 Drag & Drop Dashboard Builder Guide

## ✅ What's New

The dashboard builder now features **proper drag-and-drop** functionality for adding charts!

---

## 🚀 How to Use the Builder

### Step 1: Create a Dashboard
1. Go to http://localhost:3000
2. Click **"+ New Dashboard"**
3. Fill in name and description
4. Click **"Create"**

### Step 2: Open the Builder
1. Find your dashboard in the list
2. Click the **"Edit"** button

### Step 3: Add Charts (Drag & Drop Method)

#### Method 1: Drag Charts from Sidebar ⭐ (RECOMMENDED)
1. **Look at the right sidebar** - You'll see 5 chart types:
   - 📊 Bar Chart
   - 📈 Line Chart
   - 🥧 Pie Chart
   - 📋 Table
   - 🎯 KPI Card

2. **Drag any chart to the canvas**:
   - Click and hold on a chart type
   - Drag it to the blue canvas area
   - Release to drop
   - Enter a title when prompted
   - Chart appears on canvas ✅

3. **The canvas changes color** when you hover:
   - Canvas turns **light blue** = ready to drop
   - Drop your chart when you see this

#### Method 2: Quick Add (One-Click)
- Click **"➕ Add Default Chart"** button
- Instantly adds a Bar Chart named "Chart 1"
- Rename it later if needed

### Step 4: Manage Charts

**Delete a Chart:**
- Click the **"✕"** button on any chart
- Confirm deletion

**See Your Charts:**
- All charts appear as cards on the canvas
- Shows chart name and type
- Organized in a clean list

### Step 5: Save Your Dashboard
- Click the **"💾 Save"** button at the top
- Dashboard is saved with all changes ✅

---

## 📊 Available Chart Types

| Chart Type | Icon | Use Case |
|-----------|------|----------|
| **Bar Chart** | 📊 | Compare values across categories |
| **Line Chart** | 📈 | Show trends over time |
| **Pie Chart** | 🥧 | Display proportions/percentages |
| **Table** | 📋 | Show detailed data in rows/columns |
| **KPI Card** | 🎯 | Display key metrics prominently |

---

## 💡 Tips & Tricks

### Pro Tips:
1. **Drag multiple charts** - Build complex dashboards by dragging multiple chart types
2. **Use meaningful titles** - Make your dashboard easier to understand
3. **Mix chart types** - Combine different visualizations for better insights
4. **Save frequently** - Use the Save button after making changes

### Keyboard Shortcuts:
- None yet, but coming soon! 🚀

---

## 🎨 Visual Feedback

### Drag Indicator:
- When dragging a chart type, it shows a **selection highlight**
- The sidebar item shows it's being dragged

### Drop Zone:
- Canvas **glows with blue border** when you hover with a chart
- Dark background indicates the drop zone
- Release to place your chart

### Success:
- Chart appears immediately on canvas
- Chart card shows:
  - 📌 Chart name/title
  - 🏷️ Chart type
  - ✕ Delete button

---

## ❓ FAQ

### Q: What if I drop a chart but don't want to name it?
**A:** Press Escape or leave the prompt empty, chart won't be created.

### Q: Can I rearrange charts?
**A:** Currently charts appear in creation order. Future versions will support repositioning.

### Q: What if the drag-and-drop doesn't work?
**A:** Use the "➕ Add Default Chart" button instead, or check browser console (F12).

### Q: How many charts can I add?
**A:** As many as you want! Add 5, 10, 20+ charts to your dashboard.

### Q: Do charts have sample data?
**A:** Yes! When you create a chart, it gets sample order data from the backend.

### Q: Can I edit chart titles?
**A:** Currently, use the delete and recreate workflow. Direct editing coming soon!

---

## 🔄 Workflow Example

Here's a complete example:

1. **Create Dashboard**: "Sales Dashboard"
2. **Open Builder**
3. **Drag Bar Chart** → Title: "Monthly Sales"
4. **Drag Line Chart** → Title: "Revenue Trend"
5. **Drag Table** → Title: "Top Products"
6. **Drag KPI Card** → Title: "Total Revenue"
7. **Click Save**
8. **View Dashboard** to see your creation

---

## 🐛 Known Limitations

- ✅ Drag & drop works on desktop/laptop
- ⚠️ May not work well on touch devices (coming soon)
- ⚠️ Charts can't be rearranged yet (planned for v2)
- ⚠️ No custom sizing yet (v2 feature)
- ⚠️ No data filtering yet (coming soon)

---

## 🚀 Coming Soon

- ✨ Touch support for mobile/tablet
- ✨ Chart repositioning on canvas
- ✨ Custom chart sizing
- ✨ Data filtering & configuration
- ✨ Save chart presets
- ✨ Real-time preview

---

## 📞 Need Help?

### Chart Won't Add?
1. Check browser console (F12 > Console)
2. Make sure title is entered
3. Try the Quick Add button
4. Refresh page and try again

### Sidebar Charts Not Dragging?
1. Refresh your browser (F5)
2. Make sure you're in Edit mode
3. Check that backend is running (http://localhost:8000/health)

### Save Not Working?
1. Check backend is running
2. Look for error message in browser
3. Verify dashboard name is not empty

---

## ✅ Ready to Build!

Your new drag-and-drop dashboard builder is ready to use!

**Start here:** http://localhost:3000

Have fun creating amazing dashboards! 🎉
