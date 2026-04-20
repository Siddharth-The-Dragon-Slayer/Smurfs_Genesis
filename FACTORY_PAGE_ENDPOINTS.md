# 🔗 Factory Page - Connected Endpoints

## Overview

The factory page (`src/app/factory/page.tsx`) connects to **TWO different backend services**:

1. **Python FastAPI Backend** (Port 8000) - Original inventory system
2. **ML Flask API** (Port 5000) - New ML forecasting system

---

## 📊 Endpoint Mapping

### 1. ML Flask API (Port 5000) - NEW! 🤖

#### `/forecast/next7days` - GET
**Connected to**: "ML Forecast (Time Series)" view

**Purpose**: Get 7-day demand forecast using time series model

**Code Location**: Line 87 in `page.tsx`
```typescript
const response = await axios.get(`http://localhost:5000/forecast/next7days?start_date=${today}`);
```

**When Called**: 
- When user clicks "🤖 ML Forecast (Time Series)" in sidebar
- On page load (initial fetch)

**Response Used For**:
- Display 7-day forecast chart
- Show total 7-day demand
- Show average daily demand
- Show peak day demand
- Display model accuracy metrics

---

### 2. Python FastAPI Backend (Port 8000) - EXISTING

#### `/inventory` - GET
**Connected to**: All views (inventory sidebar)

**Purpose**: Get current inventory levels for all products

**Code Locations**: 
- Line 116 in `page.tsx` (initial fetch)
- Line 261 in `page.tsx` (after actions)

```typescript
const response = await axios.get('http://127.0.0.1:8000/inventory');
```

**When Called**:
- On page load
- After any action (sell, produce, stock-up)

**Response Used For**:
- Populate sidebar with product list
- Show current stock levels
- Update stock after actions

---

#### `/dashboard/all` - GET
**Connected to**: "All Products" view

**Purpose**: Get combined forecast for all finished goods

**Code Location**: Line 158 in `page.tsx`
```typescript
const response = await axios.get(`http://127.0.0.1:8000/dashboard/all`);
```

**When Called**:
- When user clicks "All Products" in sidebar

**Response Used For**:
- Show combined 7-day forecast for all products
- Display total stock across all products
- Show total predicted demand

---

#### `/dashboard?item_name={name}` - GET
**Connected to**: Individual product views

**Purpose**: Get forecast for specific product

**Code Location**: Line 210 in `page.tsx`
```typescript
const response = await axios.get(`http://127.0.0.1:8000/dashboard?item_name=${item.name}`);
```

**When Called**:
- When user clicks on any specific product in sidebar

**Response Used For**:
- Show 7-day forecast for that product
- Display current stock
- Show predicted demand
- Generate risk alerts

---

#### `/sell` - POST
**Connected to**: "Sell" action button

**Purpose**: Record a sale and reduce inventory

**Code Location**: Line 242-260 in `page.tsx`
```typescript
await axios.post('http://127.0.0.1:8000/sell', { 
  shoe_name: itemName, 
  qty: 10 
});
```

**When Called**:
- When user clicks "Sell 10" button

**Effect**:
- Reduces inventory by 10 units
- Refreshes inventory display

---

#### `/produce` - POST
**Connected to**: "Produce" action button

**Purpose**: Record production and increase inventory

**Code Location**: Line 242-260 in `page.tsx`
```typescript
await axios.post('http://127.0.0.1:8000/produce', { 
  shoe_name: itemName, 
  qty: 20 
});
```

**When Called**:
- When user clicks "Produce 20" button

**Effect**:
- Increases inventory by 20 units
- Refreshes inventory display

---

#### `/stock-up` - POST
**Connected to**: "Buy from Vendor" action button

**Purpose**: Purchase raw materials from vendor

**Code Location**: Line 242-260 in `page.tsx`
```typescript
await axios.post('http://127.0.0.1:8000/stock-up', { 
  item_name: itemName, 
  qty: 100 
});
```

**When Called**:
- When user clicks "Buy from Vendor +100" button (for raw materials)

**Effect**:
- Increases raw material inventory by 100 units
- Refreshes inventory display

---

## 🎯 View-to-Endpoint Mapping

### "🤖 ML Forecast (Time Series)" View
**Endpoints Used**:
1. `http://localhost:5000/forecast/next7days` - ML forecast
2. `http://127.0.0.1:8000/inventory` - Current stock

**Data Displayed**:
- 7-day ML forecast chart
- Total 7-day demand
- Average daily demand
- Peak day demand
- Model accuracy (R² = 60%)

---

### "All Products" View
**Endpoints Used**:
1. `http://127.0.0.1:8000/dashboard/all` - Combined forecast
2. `http://127.0.0.1:8000/inventory` - Current stock

**Data Displayed**:
- Combined 7-day forecast chart
- Total stock across all products
- Total predicted demand

---

### Individual Product View (e.g., "Nike Air Max")
**Endpoints Used**:
1. `http://127.0.0.1:8000/dashboard?item_name=Nike Air Max` - Product forecast
2. `http://127.0.0.1:8000/inventory` - Current stock

**Data Displayed**:
- Product-specific 7-day forecast
- Current stock for that product
- Predicted demand for that product
- Risk alerts (if stock < demand)

**Actions Available**:
- Sell 10 → `/sell` POST
- Produce 20 → `/produce` POST

---

### Raw Material View (e.g., "Leather")
**Endpoints Used**:
1. `http://127.0.0.1:8000/dashboard?item_name=Leather` - Material forecast
2. `http://127.0.0.1:8000/inventory` - Current stock

**Data Displayed**:
- Material-specific 7-day forecast
- Current stock for that material
- Predicted usage

**Actions Available**:
- Buy from Vendor +100 → `/stock-up` POST

---

## 🔄 Data Flow

### Initial Page Load:
```
1. Fetch Inventory (Port 8000)
   ↓
2. Fetch ML Forecast (Port 5000)
   ↓
3. Display "ML Forecast" view by default
```

### User Clicks "ML Forecast":
```
1. Fetch ML Forecast (Port 5000)
   ↓
2. Display 7-day chart with ML predictions
```

### User Clicks "All Products":
```
1. Fetch Combined Dashboard (Port 8000)
   ↓
2. Display combined forecast chart
```

### User Clicks Specific Product:
```
1. Fetch Product Dashboard (Port 8000)
   ↓
2. Display product-specific forecast
   ↓
3. Show action buttons (Sell/Produce)
```

### User Clicks Action Button:
```
1. POST to action endpoint (Port 8000)
   ↓
2. Refresh Inventory (Port 8000)
   ↓
3. Update display with new stock levels
```

---

## 📡 Backend Services Summary

### Service 1: Python FastAPI (Port 8000)
**Purpose**: Original inventory management system

**Endpoints**:
- GET `/inventory` - List all items
- GET `/dashboard/all` - Combined forecast
- GET `/dashboard?item_name={name}` - Product forecast
- POST `/sell` - Record sale
- POST `/produce` - Record production
- POST `/stock-up` - Purchase materials

**Status**: ✅ Running (assumed)

---

### Service 2: ML Flask API (Port 5000)
**Purpose**: ML-powered demand forecasting

**Endpoints**:
- GET `/health` - Health check
- GET `/model/info` - Model information
- GET `/forecast/next7days` - 7-day forecast (USED)
- POST `/predict/profit` - Profit prediction
- POST `/predict/demand` - Demand prediction
- POST `/predict/all` - Both predictions

**Status**: ✅ Running (confirmed)

---

## 🎨 UI Elements to Endpoint Mapping

| UI Element | Endpoint | Port | Method |
|------------|----------|------|--------|
| Sidebar product list | `/inventory` | 8000 | GET |
| "ML Forecast" view | `/forecast/next7days` | 5000 | GET |
| "All Products" view | `/dashboard/all` | 8000 | GET |
| Individual product view | `/dashboard?item_name=X` | 8000 | GET |
| "Sell 10" button | `/sell` | 8000 | POST |
| "Produce 20" button | `/produce` | 8000 | POST |
| "Buy from Vendor" button | `/stock-up` | 8000 | POST |

---

## 🔧 Configuration

### ML API Base URL:
```typescript
http://localhost:5000
```

### FastAPI Base URL:
```typescript
http://127.0.0.1:8000
```

### To Change:
Update the URLs in `src/app/factory/page.tsx`:
- Line 87: ML forecast URL
- Lines 116, 158, 210, 242, 261: FastAPI URLs

---

## ✅ Current Status

**Connected Endpoints**: 7 total
- **1 ML endpoint** (Port 5000): `/forecast/next7days`
- **6 FastAPI endpoints** (Port 8000):
  - `/inventory` (GET)
  - `/dashboard/all` (GET)
  - `/dashboard?item_name=X` (GET)
  - `/sell` (POST)
  - `/produce` (POST)
  - `/stock-up` (POST)

**Both services must be running** for full functionality:
- ML API (Port 5000): For ML Forecast view
- FastAPI (Port 8000): For all other views and actions

---

## 🚀 Quick Test

### Test ML Endpoint:
```bash
curl http://localhost:5000/forecast/next7days
```

### Test FastAPI Endpoints:
```bash
# Get inventory
curl http://127.0.0.1:8000/inventory

# Get all products dashboard
curl http://127.0.0.1:8000/dashboard/all

# Get specific product
curl "http://127.0.0.1:8000/dashboard?item_name=Nike%20Air%20Max"
```

---

**Summary**: The factory page now uses **1 ML endpoint** for the new ML Forecast view, while continuing to use **6 FastAPI endpoints** for inventory management and product-specific forecasts.
