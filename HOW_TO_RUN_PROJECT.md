# 🚀 How to Run the Complete Project

## Overview

This project has **3 components** that need to run simultaneously:

1. **ML Flask API** (Port 5000) - ML forecasting service
2. **Python FastAPI Backend** (Port 8000) - Inventory management
3. **Next.js Frontend** (Port 3000) - Web interface

---

## 📋 Prerequisites

### Required Software:
- ✅ Python 3.8+ (for ML API and FastAPI)
- ✅ Node.js 16+ (for Next.js frontend)
- ✅ npm or pnpm (for frontend dependencies)

### Check Versions:
```bash
python --version
node --version
npm --version
```

---

## 🎯 Quick Start (3 Terminals)

### Terminal 1: ML Flask API (Port 5000)

```bash
# Navigate to project root
cd /path/to/your/project

# Install Python dependencies
pip install -r ml_models/requirements.txt

# Start ML API
python ml_models/api.py
```

**Expected Output:**
```
✓ Profit/Demand models loaded successfully
✓ Time series model loaded successfully
============================================================
FOOTWEAR SALES PREDICTION API
============================================================
Endpoints:
  GET  /health              - Health check
  GET  /model/info          - Model information
  POST /predict/demand      - Predict quantity sold
  POST /predict/profit      - Predict net profit
  POST /predict/all         - Predict both
  GET  /forecast/next7days  - Forecast next 7 days (Time Series)

Starting server on http://localhost:5000
============================================================
 * Running on http://127.0.0.1:5000
```

**Test it:**
```bash
curl http://localhost:5000/health
```

---

### Terminal 2: Python FastAPI Backend (Port 8000)

```bash
# Navigate to backend directory
cd backend

# Install dependencies (if not already installed)
pip install fastapi uvicorn pandas numpy scikit-learn joblib

# Start FastAPI server
python main.py
# OR
uvicorn main:app --reload --port 8000
```

**Expected Output:**
```
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8000
```

**Test it:**
```bash
curl http://127.0.0.1:8000/inventory
```

---

### Terminal 3: Next.js Frontend (Port 3000)

```bash
# Navigate to project root
cd /path/to/your/project

# Install dependencies (first time only)
npm install
# OR
pnpm install

# Start development server
npm run dev
# OR
pnpm dev
```

**Expected Output:**
```
  ▲ Next.js 14.x.x
  - Local:        http://localhost:3000
  - Network:      http://192.168.x.x:3000

 ✓ Ready in 2.5s
```

**Open in browser:**
```
http://localhost:3000
```

---

## 🔍 Verify Everything is Running

### Check All Services:

```bash
# Terminal 4 (new terminal for testing)

# 1. Check ML API
curl http://localhost:5000/health

# 2. Check FastAPI
curl http://127.0.0.1:8000/inventory

# 3. Check Next.js
curl http://localhost:3000
```

**All should return responses without errors!**

---

## 📊 Access the Application

### Main Application:
```
http://localhost:3000
```

### Factory Page (with ML Forecast):
```
http://localhost:3000/factory
```

### ML API Test Pages:
- `ml_models/index.html` - Profit predictor UI
- `ml_models/test_page.html` - API tester
- `ml_models/forecast_demo.html` - Forecast demo

---

## 🛠️ Detailed Setup (First Time)

### Step 1: Clone/Setup Project
```bash
cd /path/to/your/project
```

### Step 2: Setup ML API
```bash
# Install Python dependencies
pip install -r ml_models/requirements.txt

# Verify models are trained (should exist)
ls ml_models/*.joblib
ls ml_models/*.json

# If models don't exist, train them:
python ml_models/train_models.py
python ml_models/time_series_demand.py
```

### Step 3: Setup FastAPI Backend
```bash
cd backend

# Install dependencies
pip install -r requirements.txt
# OR manually:
pip install fastapi uvicorn pandas numpy scikit-learn joblib

# Check if models exist
ls *.joblib

# If needed, train models:
python train_new_models.py
```

### Step 4: Setup Next.js Frontend
```bash
# Return to project root
cd ..

# Install dependencies
npm install
# OR
pnpm install

# Create .env.local if needed
cp .env.example .env.local
```

---

## 🎮 Running in Different Modes

### Development Mode (Current)
```bash
# Terminal 1
python ml_models/api.py

# Terminal 2
cd backend && python main.py

# Terminal 3
npm run dev
```

### Production Mode
```bash
# Terminal 1 - ML API with gunicorn
cd ml_models
gunicorn -w 4 -b 0.0.0.0:5000 api:app

# Terminal 2 - FastAPI with uvicorn
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4

# Terminal 3 - Next.js production build
npm run build
npm start
```

---

## 🔧 Troubleshooting

### Issue 1: Port Already in Use

**Error:** `Address already in use`

**Solution:**
```bash
# Find process using port
# Windows:
netstat -ano | findstr :5000
netstat -ano | findstr :8000
netstat -ano | findstr :3000

# Kill process by PID
taskkill /PID <PID> /F

# Linux/Mac:
lsof -ti:5000 | xargs kill -9
lsof -ti:8000 | xargs kill -9
lsof -ti:3000 | xargs kill -9
```

---

### Issue 2: ML Models Not Found

**Error:** `FileNotFoundError: demand_model.joblib`

**Solution:**
```bash
# Train the models
cd ml_models
python train_models.py
python time_series_demand.py
```

---

### Issue 3: Module Not Found

**Error:** `ModuleNotFoundError: No module named 'flask'`

**Solution:**
```bash
# Install missing dependencies
pip install -r ml_models/requirements.txt
```

---

### Issue 4: FastAPI Backend Not Responding

**Error:** `Connection refused on port 8000`

**Solution:**
```bash
# Check if backend is running
curl http://127.0.0.1:8000/inventory

# If not, start it:
cd backend
python main.py
```

---

### Issue 5: Frontend Can't Connect to APIs

**Error:** `Network Error` in browser console

**Solution:**
1. Check both APIs are running:
   ```bash
   curl http://localhost:5000/health
   curl http://127.0.0.1:8000/inventory
   ```

2. Check CORS is enabled (should be by default)

3. Verify URLs in `src/app/factory/page.tsx`:
   - Line 87: `http://localhost:5000/forecast/next7days`
   - Line 116: `http://127.0.0.1:8000/inventory`

---

## 📝 Environment Variables

### ML API (.env - optional)
```bash
# ml_models/.env
FLASK_ENV=development
FLASK_DEBUG=1
```

### FastAPI Backend (.env)
```bash
# backend/.env
DATABASE_URL=your_database_url
API_KEY=your_api_key
```

### Next.js Frontend (.env.local)
```bash
# .env.local
NEXT_PUBLIC_ML_API_URL=http://localhost:5000
NEXT_PUBLIC_BACKEND_API_URL=http://127.0.0.1:8000
```

---

## 🎯 Testing the Complete Flow

### 1. Test ML API
```bash
curl http://localhost:5000/health
curl http://localhost:5000/forecast/next7days
```

### 2. Test FastAPI
```bash
curl http://127.0.0.1:8000/inventory
curl http://127.0.0.1:8000/dashboard/all
```

### 3. Test Frontend
1. Open `http://localhost:3000/factory`
2. Click "🤖 ML Forecast (Time Series)"
3. Should see 7-day forecast chart
4. Click "All Products"
5. Should see combined forecast
6. Click individual product
7. Should see product-specific forecast

---

## 📦 Dependencies Summary

### ML API (ml_models/requirements.txt)
```
pandas>=2.0.0
numpy>=1.24.0
scikit-learn>=1.3.0
xgboost>=2.0.0
joblib>=1.3.0
matplotlib>=3.7.0
seaborn>=0.12.0
flask>=2.3.0
flask-cors>=4.0.0
```

### FastAPI Backend
```
fastapi
uvicorn
pandas
numpy
scikit-learn
joblib
```

### Next.js Frontend (package.json)
```json
{
  "dependencies": {
    "next": "14.x.x",
    "react": "18.x.x",
    "axios": "^1.x.x",
    "chart.js": "^4.x.x",
    "react-chartjs-2": "^5.x.x"
  }
}
```

---

## 🚀 Quick Commands Reference

### Start Everything:
```bash
# Terminal 1
python ml_models/api.py

# Terminal 2
cd backend && python main.py

# Terminal 3
npm run dev
```

### Stop Everything:
```
Press Ctrl+C in each terminal
```

### Restart ML API:
```bash
# Stop with Ctrl+C, then:
python ml_models/api.py
```

### Restart FastAPI:
```bash
# Stop with Ctrl+C, then:
cd backend && python main.py
```

### Restart Frontend:
```bash
# Stop with Ctrl+C, then:
npm run dev
```

---

## ✅ Success Checklist

- [ ] Python 3.8+ installed
- [ ] Node.js 16+ installed
- [ ] ML dependencies installed (`pip install -r ml_models/requirements.txt`)
- [ ] ML models trained (`.joblib` files exist)
- [ ] Frontend dependencies installed (`npm install`)
- [ ] ML API running on port 5000
- [ ] FastAPI running on port 8000
- [ ] Next.js running on port 3000
- [ ] Can access `http://localhost:3000/factory`
- [ ] ML Forecast view shows data
- [ ] All Products view shows data

---

## 🎉 You're Ready!

Once all 3 services are running:

1. **Open browser**: `http://localhost:3000/factory`
2. **Click**: "🤖 ML Forecast (Time Series)"
3. **See**: 7-day demand forecast with ML predictions!

---

## 📞 Need Help?

### Check Logs:
- **ML API**: Check Terminal 1 output
- **FastAPI**: Check Terminal 2 output
- **Frontend**: Check Terminal 3 output and browser console (F12)

### Common Issues:
1. Port conflicts → Kill processes and restart
2. Missing models → Run training scripts
3. Module errors → Install dependencies
4. Connection errors → Check all services are running

---

**Happy Coding! 🚀**
