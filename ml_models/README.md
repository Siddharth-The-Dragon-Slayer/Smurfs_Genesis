# Footwear Sales ML Models

Complete machine learning solution for footwear wholesale sales prediction.

## 🎯 Models

1. **Demand Forecasting Model** - Predicts quantity sold
2. **Profit Prediction Model** - Predicts net profit

## 📦 Installation

```bash
pip install -r requirements.txt
```

## 🚀 Quick Start

### 1. Train Models

```bash
cd ml_models
python train_models.py
```

This will:
- Load and preprocess the dataset
- Train multiple ML algorithms
- Select the best performing models
- Save trained models and encoders

### 2. Make Predictions

```python
from predict import FootwearSalesPredictor

# Initialize predictor
predictor = FootwearSalesPredictor()

# Single prediction
input_data = {
    'Date': '2024-01-15',
    'Product': 'Sneakers',
    'Brand': 'Nike',
    'Size': 10,
    'Unit Price (₹)': 5000,
    'Margin (%)': '15%',
    'Tax (GST % )': '12%',
    'Dealer': 'Dealer_1',
    'Stock Availability': 100,
    'Dealer Location': 'Delhi'
}

results = predictor.predict_all(input_data)
print(f"Predicted Quantity: {results['demand_forecast']['predicted_quantity']:.2f}")
print(f"Predicted Profit: ₹{results['profit_forecast']['predicted_profit']:.2f}")
```

### 3. Batch Predictions

```python
# Predict for multiple records
predictor.batch_predict('input_data.csv', 'predictions_output.csv')
```

## 📊 Features Used

- **Temporal**: Year, Month, Day, Day of Week, Quarter
- **Product**: Product Type, Brand, Size
- **Pricing**: Unit Price, Margin, Tax Rate
- **Inventory**: Stock Availability
- **Location**: Dealer, Dealer Location
- **Engineered**: Size Popularity, Margin Category, Stock Level

## 🎓 Model Performance

Models are evaluated using:
- R² Score (coefficient of determination)
- RMSE (Root Mean Squared Error)
- MAE (Mean Absolute Error)

Performance metrics are saved in:
- `demand_metrics.json`
- `profit_metrics.json`

## 📁 Output Files

After training:
- `demand_model.joblib` - Trained demand forecasting model
- `profit_model.joblib` - Trained profit prediction model
- `scaler.joblib` - Feature scaler
- `encoders.json` - Categorical encoders
- `feature_columns.json` - Feature column names
- `demand_metrics.json` - Demand model metrics
- `profit_metrics.json` - Profit model metrics

## 🔧 API Integration

The models can be easily integrated into web applications:

```python
from flask import Flask, request, jsonify
from predict import FootwearSalesPredictor

app = Flask(__name__)
predictor = FootwearSalesPredictor()

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    results = predictor.predict_all(data)
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True)
```

## 📈 Model Algorithms

The system trains and compares:
- Random Forest Regressor
- Gradient Boosting Regressor
- Ridge Regression

The best performing model is automatically selected based on test R² score.

## 🛠️ Customization

### Add New Features

Edit `data_preprocessing.py` in the `create_features()` method:

```python
def create_features(self, df):
    # Add your custom features here
    df['custom_feature'] = df['col1'] * df['col2']
    return df
```

### Tune Hyperparameters

Edit `train_models.py` and add GridSearchCV:

```python
param_grid = {
    'n_estimators': [100, 200, 300],
    'max_depth': [10, 20, 30]
}
grid_search = GridSearchCV(model, param_grid, cv=5)
```

## 📝 License

MIT License
