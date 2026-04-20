# 📚 Usage Examples

## Example 1: Basic Prediction

```python
from predict import FootwearSalesPredictor

# Initialize predictor
predictor = FootwearSalesPredictor()

# Input data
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

# Get predictions
result = predictor.predict_all(data)

print(f"Expected Sales: {result['demand_forecast']['predicted_quantity']:.0f} units")
print(f"Expected Profit: ₹{result['profit_forecast']['predicted_profit']:.2f}")
```

---

## Example 2: Compare Different Scenarios

```python
from predict import FootwearSalesPredictor

predictor = FootwearSalesPredictor()

scenarios = [
    {
        'name': 'Low Price Strategy',
        'data': {
            'Product': 'Sneakers',
            'Brand': 'Nike',
            'Size': 10,
            'Unit Price (₹)': 4500,  # Lower price
            'Margin (%)': '15%',
            'Tax (GST % )': '12%',
            'Dealer': 'Dealer_1',
            'Stock Availability': 150,
            'Dealer Location': 'Delhi'
        }
    },
    {
        'name': 'High Price Strategy',
        'data': {
            'Product': 'Sneakers',
            'Brand': 'Nike',
            'Size': 10,
            'Unit Price (₹)': 7500,  # Higher price
            'Margin (%)': '15%',
            'Tax (GST % )': '12%',
            'Dealer': 'Dealer_1',
            'Stock Availability': 150,
            'Dealer Location': 'Delhi'
        }
    }
]

print("Scenario Comparison:")
print("-" * 60)

for scenario in scenarios:
    result = predictor.predict_all(scenario['data'])
    demand = result['demand_forecast']['predicted_quantity']
    profit = result['profit_forecast']['predicted_profit']
    
    print(f"\n{scenario['name']}:")
    print(f"  Price: ₹{scenario['data']['Unit Price (₹)']}")
    print(f"  Expected Demand: {demand:.0f} units")
    print(f"  Expected Profit: ₹{profit:.2f}")
    print(f"  Profit per Unit: ₹{profit/demand:.2f}")
```

---

## Example 3: Batch Processing

```python
from predict import FootwearSalesPredictor
import pandas as pd

predictor = FootwearSalesPredictor()

# Create batch input
batch_data = pd.DataFrame([
    {
        'Product': 'Sneakers', 'Brand': 'Nike', 'Size': 10,
        'Unit Price (₹)': 6000, 'Margin (%)': '15%',
        'Tax (GST % )': '12%', 'Dealer': 'Dealer_1',
        'Stock Availability': 150, 'Dealer Location': 'Delhi'
    },
    {
        'Product': 'Boots', 'Brand': 'Adidas', 'Size': 9,
        'Unit Price (₹)': 7500, 'Margin (%)': '20%',
        'Tax (GST % )': '12%', 'Dealer': 'Dealer_3',
        'Stock Availability': 100, 'Dealer Location': 'Mumbai'
    },
    {
        'Product': 'Sandals', 'Brand': 'Bata', 'Size': 8,
        'Unit Price (₹)': 3500, 'Margin (%)': '30%',
        'Tax (GST % )': '12%', 'Dealer': 'Dealer_6',
        'Stock Availability': 200, 'Dealer Location': 'Pune'
    }
])

# Save to CSV
batch_data.to_csv('batch_input.csv', index=False)

# Process batch
results = predictor.batch_predict('batch_input.csv', 'batch_output.csv')

print("\nBatch Processing Results:")
print(results[['Product', 'Brand', 'Predicted_Quantity', 'Predicted_Profit']])
```

---

## Example 4: Seasonal Analysis

```python
from predict import FootwearSalesPredictor
from datetime import datetime, timedelta

predictor = FootwearSalesPredictor()

# Same product across different months
base_data = {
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

print("Seasonal Demand Analysis:")
print("-" * 60)

for month in range(1, 13):
    data = base_data.copy()
    data['Date'] = f'2024-{month:02d}-15'
    
    result = predictor.predict_demand(data)
    demand = result['predicted_quantity']
    
    month_name = datetime(2024, month, 15).strftime('%B')
    print(f"{month_name:12s}: {demand:.0f} units")
```

---

## Example 5: Stock Level Optimization

```python
from predict import FootwearSalesPredictor

predictor = FootwearSalesPredictor()

base_data = {
    'Product': 'Sneakers',
    'Brand': 'Nike',
    'Size': 10,
    'Unit Price (₹)': 6000,
    'Margin (%)': '15%',
    'Tax (GST % )': '12%',
    'Dealer': 'Dealer_1',
    'Dealer Location': 'Delhi'
}

print("Stock Level Impact Analysis:")
print("-" * 60)

stock_levels = [50, 100, 150, 200, 250]

for stock in stock_levels:
    data = base_data.copy()
    data['Stock Availability'] = stock
    
    result = predictor.predict_all(data)
    demand = result['demand_forecast']['predicted_quantity']
    profit = result['profit_forecast']['predicted_profit']
    
    print(f"\nStock Level: {stock} units")
    print(f"  Expected Demand: {demand:.0f} units")
    print(f"  Expected Profit: ₹{profit:.2f}")
    print(f"  Stock Utilization: {(demand/stock)*100:.1f}%")
```

---

## Example 6: Brand Comparison

```python
from predict import FootwearSalesPredictor

predictor = FootwearSalesPredictor()

brands = ['Nike', 'Adidas', 'Puma', 'Bata', 'Sketchers']

base_data = {
    'Product': 'Sneakers',
    'Size': 10,
    'Unit Price (₹)': 6000,
    'Margin (%)': '15%',
    'Tax (GST % )': '12%',
    'Dealer': 'Dealer_1',
    'Stock Availability': 150,
    'Dealer Location': 'Delhi'
}

print("Brand Performance Comparison:")
print("-" * 60)

results = []
for brand in brands:
    data = base_data.copy()
    data['Brand'] = brand
    
    try:
        result = predictor.predict_all(data)
        demand = result['demand_forecast']['predicted_quantity']
        profit = result['profit_forecast']['predicted_profit']
        
        results.append({
            'Brand': brand,
            'Demand': demand,
            'Profit': profit
        })
    except:
        print(f"⚠ {brand} not in training data")

# Sort by profit
results.sort(key=lambda x: x['Profit'], reverse=True)

print("\nRanked by Expected Profit:")
for i, r in enumerate(results, 1):
    print(f"{i}. {r['Brand']:12s} - Demand: {r['Demand']:5.0f} units, Profit: ₹{r['Profit']:10.2f}")
```

---

## Example 7: Location Analysis

```python
from predict import FootwearSalesPredictor

predictor = FootwearSalesPredictor()

locations = ['Delhi', 'Mumbai', 'Pune', 'Bangalore', 'Haryana']

base_data = {
    'Product': 'Sneakers',
    'Brand': 'Nike',
    'Size': 10,
    'Unit Price (₹)': 6000,
    'Margin (%)': '15%',
    'Tax (GST % )': '12%',
    'Dealer': 'Dealer_1',
    'Stock Availability': 150
}

print("Location Performance Analysis:")
print("-" * 60)

for location in locations:
    data = base_data.copy()
    data['Dealer Location'] = location
    
    try:
        result = predictor.predict_all(data)
        demand = result['demand_forecast']['predicted_quantity']
        profit = result['profit_forecast']['predicted_profit']
        
        print(f"\n{location}:")
        print(f"  Expected Demand: {demand:.0f} units")
        print(f"  Expected Profit: ₹{profit:.2f}")
    except Exception as e:
        print(f"\n{location}: ⚠ Error - {e}")
```

---

## Example 8: API Integration

```python
import requests
import json

# Start the API server first: python api.py

API_URL = "http://localhost:5000"

# Test data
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

# Make prediction
response = requests.post(f"{API_URL}/predict/all", json=data)

if response.status_code == 200:
    result = response.json()
    
    if result['success']:
        predictions = result['predictions']
        
        print("API Prediction Results:")
        print("-" * 60)
        print(f"Demand: {predictions['demand_forecast']['predicted_quantity']:.0f} units")
        print(f"Profit: ₹{predictions['profit_forecast']['predicted_profit']:.2f}")
    else:
        print(f"Error: {result['error']}")
else:
    print(f"HTTP Error: {response.status_code}")
```

---

## Example 9: Real-time Dashboard Data

```python
from predict import FootwearSalesPredictor
import pandas as pd
from datetime import datetime

predictor = FootwearSalesPredictor()

# Simulate real-time inventory
inventory = [
    {'Product': 'Sneakers', 'Brand': 'Nike', 'Stock': 150, 'Price': 6000},
    {'Product': 'Boots', 'Brand': 'Adidas', 'Stock': 100, 'Price': 7500},
    {'Product': 'Sandals', 'Brand': 'Bata', 'Stock': 200, 'Price': 3500},
    {'Product': 'Flats', 'Brand': 'Paragon', 'Stock': 180, 'Price': 2000}
]

print("Real-time Inventory Forecast:")
print("=" * 80)

total_expected_demand = 0
total_expected_profit = 0

for item in inventory:
    data = {
        'Product': item['Product'],
        'Brand': item['Brand'],
        'Size': 9,
        'Unit Price (₹)': item['Price'],
        'Margin (%)': '20%',
        'Tax (GST % )': '12%',
        'Dealer': 'Dealer_1',
        'Stock Availability': item['Stock'],
        'Dealer Location': 'Delhi'
    }
    
    result = predictor.predict_all(data)
    demand = result['demand_forecast']['predicted_quantity']
    profit = result['profit_forecast']['predicted_profit']
    
    total_expected_demand += demand
    total_expected_profit += profit
    
    print(f"\n{item['Product']} - {item['Brand']}")
    print(f"  Current Stock: {item['Stock']} units")
    print(f"  Expected Demand: {demand:.0f} units")
    print(f"  Expected Profit: ₹{profit:.2f}")
    print(f"  Stock Status: {'✓ Sufficient' if item['Stock'] >= demand else '⚠ Low Stock'}")

print("\n" + "=" * 80)
print(f"TOTAL Expected Demand: {total_expected_demand:.0f} units")
print(f"TOTAL Expected Profit: ₹{total_expected_profit:.2f}")
```

---

## Example 10: What-If Analysis

```python
from predict import FootwearSalesPredictor

predictor = FootwearSalesPredictor()

print("What-If Analysis: Price vs Margin Impact")
print("=" * 80)

base_data = {
    'Product': 'Sneakers',
    'Brand': 'Nike',
    'Size': 10,
    'Tax (GST % )': '12%',
    'Dealer': 'Dealer_1',
    'Stock Availability': 150,
    'Dealer Location': 'Delhi'
}

prices = [4000, 5000, 6000, 7000, 8000]
margins = ['10%', '15%', '20%', '25%']

print(f"\n{'Price':>8s}", end='')
for margin in margins:
    print(f"{margin:>15s}", end='')
print()
print("-" * 80)

for price in prices:
    print(f"₹{price:>7d}", end='')
    
    for margin in margins:
        data = base_data.copy()
        data['Unit Price (₹)'] = price
        data['Margin (%)'] = margin
        
        result = predictor.predict_profit(data)
        profit = result['predicted_profit']
        
        print(f"₹{profit:>13.2f}", end='')
    
    print()
```

---

These examples cover most common use cases. Modify them based on your specific needs!
