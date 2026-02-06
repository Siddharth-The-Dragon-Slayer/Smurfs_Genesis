# 🚀 How to Use the API

## ⚠️ Important: POST vs GET

The prediction endpoints require **POST requests** with JSON data, not GET requests.

### ❌ Wrong (405 Error):
```bash
GET http://localhost:5000/predict/profit
```

### ✅ Correct:
```bash
POST http://localhost:5000/predict/profit
Content-Type: application/json
Body: { ... data ... }
```

---

## 🎯 Quick Start

### Option 1: Use the Test Page (Easiest)
1. Open `ml_models/test_page.html` in your browser
2. Click the buttons to test each endpoint
3. Edit the JSON data and test again

### Option 2: Use curl
```bash
# Profit prediction
curl -X POST http://localhost:5000/predict/profit \
  -H "Content-Type: application/json" \
  -d '{
    "Product": "Sneakers",
    "Brand": "Nike",
    "Size": 10,
    "Quantity Sold": 30,
    "Unit Price (₹)": 6000,
    "Margin (%)": "15%",
    "Tax (GST % )": "12%",
    "Dealer": "Dealer_1",
    "Stock Availability": 150,
    "Dealer Location": "Delhi"
  }'
```

### Option 3: Use Python
```python
import requests

data = {
    "Product": "Sneakers",
    "Brand": "Nike",
    "Size": 10,
    "Quantity Sold": 30,
    "Unit Price (₹)": 6000,
    "Margin (%)": "15%",
    "Tax (GST % )": "12%",
    "Dealer": "Dealer_1",
    "Stock Availability": 150,
    "Dealer Location": "Delhi"
}

response = requests.post('http://localhost:5000/predict/profit', json=data)
print(response.json())
```

---

## 📋 All Endpoints

### 1. GET /health
Check if API is running
```bash
curl http://localhost:5000/health
```

### 2. GET /model/info
Get model information
```bash
curl http://localhost:5000/model/info
```

### 3. POST /predict/profit ⭐ (RECOMMENDED)
Predict net profit (99.96% accuracy)
```bash
curl -X POST http://localhost:5000/predict/profit \
  -H "Content-Type: application/json" \
  -d @test_api_request.json
```

### 4. POST /predict/demand
Predict quantity sold (limited accuracy)
```bash
curl -X POST http://localhost:5000/predict/demand \
  -H "Content-Type: application/json" \
  -d @test_api_request.json
```

### 5. POST /predict/all
Predict both demand and profit
```bash
curl -X POST http://localhost:5000/predict/all \
  -H "Content-Type: application/json" \
  -d @test_api_request.json
```

---

## 📊 Response Format

### Success Response:
```json
{
  "success": true,
  "prediction": {
    "predicted_profit": 26963.69,
    "model_r2_score": 0.9996,
    "model_mae": 144.97,
    "model_mape": 0.60
  }
}
```

### Error Response:
```json
{
  "success": false,
  "error": "Error message here",
  "traceback": "..."
}
```

---

## 🎮 Interactive Testing

**Open in Browser:**
- `ml_models/test_page.html` - API tester with all endpoints
- `ml_models/index.html` - Beautiful UI for profit predictions

---

## 💡 Common Mistakes

### ❌ Using GET instead of POST
```bash
# This gives 405 error
curl http://localhost:5000/predict/profit
```

### ✅ Use POST with data
```bash
curl -X POST http://localhost:5000/predict/profit \
  -H "Content-Type: application/json" \
  -d '{"Product": "Sneakers", ...}'
```

### ❌ Missing Content-Type header
```bash
curl -X POST http://localhost:5000/predict/profit \
  -d '{"Product": "Sneakers"}'
```

### ✅ Include Content-Type
```bash
curl -X POST http://localhost:5000/predict/profit \
  -H "Content-Type: application/json" \
  -d '{"Product": "Sneakers", ...}'
```

---

## 🔧 Testing Tools

### Browser-based:
- `ml_models/test_page.html` - Full API tester
- `ml_models/index.html` - Profit predictor UI

### Command-line:
- curl (shown above)
- Postman
- HTTPie: `http POST localhost:5000/predict/profit < test_api_request.json`

### Python:
```python
import requests

# Test health
response = requests.get('http://localhost:5000/health')
print(response.json())

# Test prediction
data = {...}
response = requests.post('http://localhost:5000/predict/profit', json=data)
print(response.json())
```

---

## 📝 Required Fields

All prediction endpoints require:
- `Product`: Sneakers, Boots, Sandals, Flats, Heels
- `Brand`: Nike, Adidas, Puma, Bata, Paragon, etc.
- `Size`: 6-12
- `Unit Price (₹)`: Number
- `Margin (%)`: "15%", "20%", "25%", "30%", "40%"
- `Tax (GST % )`: "12%"
- `Dealer`: Dealer_1 to Dealer_7
- `Stock Availability`: Number
- `Dealer Location`: Delhi, Mumbai, Pune, Haryana, Bangalore

**For profit prediction, also include:**
- `Quantity Sold`: Number (10-50)

---

## 🎯 Best Practices

1. **Use profit prediction** - It's 99.96% accurate
2. **Test with test_page.html** - Easiest way to test
3. **Check response.success** - Always check before using data
4. **Handle errors gracefully** - API returns detailed error messages
5. **Use POST for predictions** - GET only works for /health and /model/info

---

## 🚨 Troubleshooting

### 405 Method Not Allowed
- **Cause**: Using GET on POST endpoint
- **Fix**: Use POST with `-X POST`

### 400 Bad Request
- **Cause**: Invalid JSON or missing fields
- **Fix**: Check JSON format and required fields

### Connection Refused
- **Cause**: API not running
- **Fix**: Start API with `python ml_models/api.py`

---

**Quick Test:** Open `ml_models/test_page.html` in your browser! 🎯
