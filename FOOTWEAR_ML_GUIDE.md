# 🚀 Footwear Sales ML Model - Complete Guide

## 📋 Overview

This ML solution provides **demand forecasting** and **profit prediction** for footwear wholesale sales using your dataset.

### What the Models Do:
1. **Demand Forecasting Model** - Predicts how many units will be sold
2. **Profit Prediction Model** - Predicts the net profit for transactions

---

## 🎯 Quick Start (3 Steps)

### Step 1: Install Dependencies

```bash
cd ml_models
pip install -r requirements.txt
```

### Step 2: Train the Models

```bash
python train_models.py
```

This will:
- Load your `FootWare_Wholesale_Sales_Dataset.csv`
- Train multiple ML algorithms (Random Forest, Gradient Boosting, Ridge Regression)
- Select the best performing models
- Save trained models to disk

**Expected Output:**
```
TRAINING DEMAND FORECASTING MODEL
Training Random Forest...
  Train R²: 0.9234
  Test R²: 0.8756
  RMSE: 5.23
  MAE: 3.45

✓ Best Model: Random Forest
```

### Step 3: Make Predictions

```bash
python predict.py
```

Or use in your code:

```python
from predict import FootwearSalesPredictor

predictor = FootwearSalesPredictor()

# Your input data
input_data = {
    'Date': '2024-03-15',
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

# Get predictions
results = predictor.predict_all(input_data)

print(f"Predicted Sales: {results['demand_forecast']['predicted_quantity']:.0f} units")
print(f"Predicted Profit: ₹{results['profit_forecast']['predicted_profit']:.2f}")
```

---

## 🧪 Testing

Run comprehensive tests:

```bash
python test_predictions.py
```

This will:
- Test single predictions with various scenarios
- Test batch predictions
- Display model performance metrics

---

## 🌐 API Server (Optional)

Start a REST API server:

```bash
python api.py
```

The API will be available at `http://localhost:5000`

### API Endpoints:

**1. Health Check**
```bash
curl http://localhost:5000/health
```

**2. Get Model Info**
```bash
curl http://localhost:5000/model/info
```

**3. Predict Demand**
```bash
curl -X POST http://localhost:5000/predict/demand \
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

**4. Predict Profit**
```bash
curl -X POST http://localhost:5000/predict/profit \
  -H "Content-Type: application/json" \
  -d '{...same data...}'
```

**5. Predict Both**
```bash
curl -X POST http://localhost:5000/predict/all \
  -H "Content-Type: application/json" \
  -d '{...same data...}'
```

---

## 📊 Features Used by the Model

The models use these features to make predictions:

### Temporal Features:
- Year, Month, Day, Day of Week, Quarter

### Product Features:
- Product Type (Sneakers, Boots, Sandals, Flats)
- Brand (Nike, Adidas, Puma, Bata, etc.)
- Size

### Business Features:
- Unit Price
- Margin Percentage
- Tax Rate
- Stock Availability
- Dealer Information
- Location

### Engineered Features:
- Size Popularity (based on historical sales)
- Margin Category (Low/Medium/High)
- Stock Level Category

---

## 📈 Model Performance

After training, you'll see metrics like:

- **R² Score**: How well the model fits the data (0-1, higher is better)
- **RMSE**: Root Mean Squared Error (lower is better)
- **MAE**: Mean Absolute Error (lower is better)

Example:
```
Demand Model:
  R² Score: 0.87 (87% of variance explained)
  MAE: 3.45 units (average error)

Profit Model:
  R² Score: 0.92 (92% of variance explained)
  MAE: ₹245.50 (average error)
```

---

## 🔧 Integration Examples

### Python Script Integration

```python
from ml_models.predict import FootwearSalesPredictor

predictor = FootwearSalesPredictor()

# Predict for new order
new_order = {
    'Product': 'Boots',
    'Brand': 'Adidas',
    'Size': 9,
    'Unit Price (₹)': 7500,
    'Margin (%)': '20%',
    'Tax (GST % )': '12%',
    'Dealer': 'Dealer_5',
    'Stock Availability': 120,
    'Dealer Location': 'Bangalore'
}

forecast = predictor.predict_all(new_order)
print(f"Expected to sell: {forecast['demand_forecast']['predicted_quantity']:.0f} units")
print(f"Expected profit: ₹{forecast['profit_forecast']['predicted_profit']:.2f}")
```

### Batch Processing

```python
# Process multiple records at once
predictor.batch_predict(
    input_file='new_orders.csv',
    output_file='predictions.csv'
)
```

### Web Application Integration

```python
from flask import Flask, request, jsonify
from ml_models.predict import FootwearSalesPredictor

app = Flask(__name__)
predictor = FootwearSalesPredictor()

@app.route('/forecast', methods=['POST'])
def forecast():
    data = request.json
    result = predictor.predict_all(data)
    return jsonify(result)
```

---

## 📁 Generated Files

After training, these files are created:

```
ml_models/
├── demand_model.joblib          # Trained demand model
├── profit_model.joblib          # Trained profit model
├── scaler.joblib                # Feature scaler
├── encoders.json                # Categorical encoders
├── feature_columns.json         # Feature names
├── demand_metrics.json          # Demand model performance
└── profit_metrics.json          # Profit model performance
```

---

## 🎓 Understanding the Predictions

### Demand Forecast
Tells you how many units are likely to be sold based on:
- Historical sales patterns
- Product popularity
- Pricing
- Stock availability
- Seasonal trends

**Use Case**: Inventory planning, order quantities

### Profit Forecast
Predicts the net profit you'll make based on:
- Product margins
- Pricing strategy
- Expected demand
- Tax implications

**Use Case**: Financial planning, pricing optimization

---

## 🔄 Retraining the Model

As you collect more data, retrain the model:

1. Add new data to `FootWare_Wholesale_Sales_Dataset.csv`
2. Run: `python train_models.py`
3. Models will be updated automatically

**Recommendation**: Retrain monthly or when you have 500+ new records

---

## 💡 Tips for Best Results

1. **Data Quality**: Ensure your input data matches the training data format
2. **Valid Values**: Use brands, products, and locations that exist in training data
3. **Realistic Inputs**: Use reasonable prices and stock levels
4. **Regular Updates**: Retrain models with fresh data periodically

---

## 🐛 Troubleshooting

### Error: "Models not found"
**Solution**: Run `python train_models.py` first

### Error: "Unknown category"
**Solution**: The input contains a brand/product/location not in training data. Use values from the original dataset.

### Low Accuracy
**Solution**: 
- Check if you have enough training data (3000+ records is good)
- Ensure data quality (no missing values)
- Consider retraining with more recent data

---

## 📞 Support

For issues or questions:
1. Check the error message carefully
2. Verify input data format matches examples
3. Ensure all dependencies are installed
4. Check that models are trained before prediction

---

## 🎉 Success Checklist

- [ ] Dependencies installed
- [ ] Models trained successfully
- [ ] Test predictions working
- [ ] API server running (optional)
- [ ] Integrated into your application

---

**You're all set! Your ML models are ready to predict footwear sales and profits.** 🚀
