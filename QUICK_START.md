# ⚡ Quick Start Guide

## 🚀 One-Click Start (Windows)

```bash
# Double-click this file:
start_all.bat
```

## 🚀 One-Click Start (Mac/Linux)

```bash
# Make executable (first time only):
chmod +x start_all.sh

# Run:
./start_all.sh
```

---

## 📋 Manual Start (3 Commands)

### Windows:
```bash
# Terminal 1
python ml_models/api.py

# Terminal 2
cd backend && python main.py

# Terminal 3
npm run dev
```

### Mac/Linux:
```bash
# Terminal 1
python3 ml_models/api.py

# Terminal 2
cd backend && python3 main.py

# Terminal 3
npm run dev
```

---

## 🌐 Access Points

| Service | URL | Purpose |
|---------|-----|---------|
| **Factory Page** | http://localhost:3000/factory | Main application |
| **ML API** | http://localhost:5000 | ML forecasting |
| **FastAPI** | http://127.0.0.1:8000 | Inventory backend |
| **Frontend** | http://localhost:3000 | Next.js app |

---

## ✅ Quick Test

```bash
# Test ML API
curl http://localhost:5000/health

# Test FastAPI
curl http://127.0.0.1:8000/inventory

# Test Frontend
# Open: http://localhost:3000/factory
```

---

## 🛑 Stop All Services

**Windows:** Close all terminal windows

**Mac/Linux:** Press `Ctrl+C` in each terminal

---

## 🔧 First Time Setup

```bash
# 1. Install Python dependencies
pip install -r ml_models/requirements.txt

# 2. Install Node dependencies
npm install

# 3. Train ML models (if not already done)
python ml_models/train_models.py
python ml_models/time_series_demand.py

# 4. Start everything
# Use start_all.bat (Windows) or start_all.sh (Mac/Linux)
```

---

## 📊 What You'll See

1. **ML Forecast View** (Default)
   - 7-day demand forecast
   - Based on time series model
   - 60% accuracy (R² = 0.60)

2. **All Products View**
   - Combined forecast for all products
   - Total stock and demand

3. **Individual Product Views**
   - Product-specific forecasts
   - Action buttons (Sell/Produce)

---

## 🎯 Key Features

- 🤖 **ML Time Series Forecasting** - Predicts next 7 days
- 📊 **Interactive Charts** - Visualize demand trends
- 🔄 **Real-time Updates** - Instant inventory changes
- 📈 **Multiple Views** - ML, All Products, Individual items
- ⚡ **Fast Performance** - Cached predictions

---

## 💡 Pro Tips

1. **Start ML API first** - It takes longest to load
2. **Check health endpoints** - Verify services are running
3. **Use ML Forecast view** - Most accurate predictions
4. **Clear cache** - Refresh page if data seems stale

---

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| Port in use | Kill process: `taskkill /F /IM python.exe` (Windows) |
| Models not found | Run: `python ml_models/train_models.py` |
| Module error | Run: `pip install -r ml_models/requirements.txt` |
| Can't connect | Check all 3 services are running |

---

## 📞 Need Help?

See detailed guide: **HOW_TO_RUN_PROJECT.md**

---

**Ready in 3 steps:**
1. Run `start_all.bat` (Windows) or `./start_all.sh` (Mac/Linux)
2. Wait 10 seconds
3. Open http://localhost:3000/factory

**That's it! 🎉**
