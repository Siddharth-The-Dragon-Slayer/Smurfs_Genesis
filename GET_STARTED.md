# 🚀 Get Started with Footwear Sales ML Models

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Your dataset: `FootWare_Wholesale_Sales_Dataset.csv`

---

## ⚡ Installation (5 Minutes)

### Step 1: Navigate to ML Models Directory

```bash
cd ml_models
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- pandas (data processing)
- scikit-learn (ML algorithms)
- flask (API server)
- matplotlib (visualizations)
- And more...

### Step 3: Verify Installation

```bash
python setup_check.py
```

You should see:
```
✓ Python Version: PASS
✓ Dependencies: PASS
✓ Dataset: PASS
```

---

## 🎓 Training Your Models (2 Minutes)

### Train the Models

```bash
python train_models.py
```

**What happens:**
1. Loads your 3,055 sales records
2. Cleans and prepares the data
3. Trains 3 different ML algorithms
4. Selects the best performing models
5. Saves models to disk

**Expected output:**
```
TRAINING DEMAND FORECASTING MODEL
Training Random Forest...
  Train R²: 0.9234
  Test R²: 0.8756
  ✓ Best Model: Random Forest

TRAINING PROFIT PREDICTION MODEL
Training Gradient Boosting...
  Train R²: 0.9456
  Test R²: 0.9123
  ✓ Best Model: Gradient Boosting

TRAINING COMPLETE!
```

---

## 🎯 Making Predictions (3 Ways)

### Method 1: Interactive CLI (Easiest)

```bash
python cli.py
```

Then select option 1 and enter your data:
```
Product: Sneakers
Brand: Nike
Size: 10
Price: 6000
...
```

**Output:**
```
Expected Sales: 28 units
Expected Profit: ₹24,350.50
```

### Method 2: Quick Test

```bash
python cli.py quick
```

Uses sample data for instant prediction.

### Method 3: Python Code

```python
from predict import FootwearSalesPredictor

predictor = FootwearSalesPredictor()

data = {
    'Product': 'Sneakers',
    'Brand': 'Nike',
    'Size': 10,
    'Unit Price (₹)': 6000,
    'Margin (%)': '15%',
    'Tax (GST % )': '12%',
    'Dealer': 'Dealer_1',
    'Stock Availability': 150,
    'Dealer Location': 'Delhi'
}

result = predictor.predict_all(data)
print(f"Sales: {result['demand_forecast']['predicted_quantity']:.0f} units")
print(f"Profit: ₹{result['profit_forecast']['predicted_profit']:.2f}")
```

---

## 📊 Visualize Performance

```bash
python visualize_results.py
```

Creates 4 charts:
- Model performance comparison
- Feature importance
- Predictions vs actual values
- Error distribution

---

## 🧪 Run Tests

```bash
python test_predictions.py
```

Tests:
- Single predictions
- Batch predictions
- Model metrics

---

## 🌐 Start API Server (Optional)

```bash
python api.py
```

Server starts at `http://localhost:5000`

**Test it:**
```bash
curl http://localhost:5000/health
```

**Make prediction:**
```bash
curl -X POST http://localhost:5000/predict/all \
  -H "Content-Type: application/json" \
  -d '{
    "Product": "Sneakers",
    "Brand": "Nike",
    "Size": 10,
    "Unit Price (₹)": 6000,
    "Margin (%)": "15%",
    "Tax (GST % )": "12%",
    "Dealer": "Dealer_1",
    "Stock Availability": 150,
    "Dealer Location": "Delhi"
  }'
```

---

## 📚 Next Steps

### 1. Explore Examples

Check out `USAGE_EXAMPLES.md` for 10+ practical examples:
- Scenario comparison
- Batch processing
- Seasonal analysis
- Location analysis
- And more...

### 2. Integrate into Your App

```python
# Import predictor
from ml_models.predict import FootwearSalesPredictor

# Initialize once
predictor = FootwearSalesPredictor()

# Use anywhere
def get_forecast(product_data):
    return predictor.predict_all(product_data)
```

### 3. Set Up Automated Retraining

Create a monthly cron job:
```bash
# Retrain models on the 1st of each month
0 0 1 * * cd /path/to/ml_models && python train_models.py
```

---

## 🎯 Common Use Cases

### Inventory Planning
```bash
python cli.py interactive
# Enter product details
# Get demand forecast
# Order stock accordingly
```

### Pricing Strategy
```bash
python cli.py compare
# Compare different price points
# See profit impact
# Choose optimal price
```

### Financial Forecasting
```python
# Predict profit for all products
predictor.batch_predict('products.csv', 'forecasts.csv')
# Sum predicted profits
# Plan budget
```

---

## 🐛 Troubleshooting

### Issue: "Models not found"
**Solution:**
```bash
python train_models.py
```

### Issue: "Unknown category: BrandX"
**Solution:** The brand doesn't exist in training data. Use brands from the original dataset or add new data and retrain.

### Issue: "Import error: No module named 'sklearn'"
**Solution:**
```bash
pip install -r requirements.txt
```

### Issue: "Port 5000 already in use"
**Solution:** Change port in `api.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

---

## ✅ Quick Checklist

- [ ] Python 3.8+ installed
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Setup verified (`python setup_check.py`)
- [ ] Models trained (`python train_models.py`)
- [ ] Predictions working (`python cli.py quick`)
- [ ] Tests passing (`python test_predictions.py`)

---

## 📖 Documentation

| File | Description |
|------|-------------|
| `GET_STARTED.md` | This file - quick start guide |
| `FOOTWEAR_ML_GUIDE.md` | Complete user guide |
| `ML_PROJECT_SUMMARY.md` | Project overview |
| `ml_models/README.md` | Technical documentation |
| `ml_models/USAGE_EXAMPLES.md` | 10+ code examples |
| `ml_models/WORKFLOW.md` | Visual workflow diagrams |

---

## 🎉 You're Ready!

Your ML models are trained and ready to predict footwear sales and profits!

**Quick commands:**
```bash
# Interactive prediction
python cli.py

# Quick test
python cli.py quick

# Compare scenarios
python cli.py compare

# Start API
python api.py

# Run tests
python test_predictions.py

# Generate charts
python visualize_results.py
```

---

## 💡 Pro Tips

1. **Retrain monthly** with new data for better accuracy
2. **Use batch processing** for multiple predictions
3. **Monitor model metrics** to track performance
4. **Compare scenarios** before making business decisions
5. **Use the API** for web application integration

---

## 📞 Need Help?

1. Check `FOOTWEAR_ML_GUIDE.md` for detailed explanations
2. Review `USAGE_EXAMPLES.md` for code examples
3. Run `python setup_check.py` to diagnose issues
4. Check error messages carefully - they're descriptive

---

**Happy Predicting! 🚀**

Your ML models are learning from 3,055 sales records to help you make better business decisions!
