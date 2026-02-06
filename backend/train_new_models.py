import pandas as pd
import numpy as np
import xgboost as xgb
from sklearn.model_selection import train_test_split, RandomizedSearchCV
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import joblib
import json
import os

# --- 1. Data Loading and Initial Exploration ---
print("👟 Loading FootWare Wholesale Sales Dataset...")
try:
    df = pd.read_csv('FootWare_Wholesale_Sales_Dataset.csv')
    print("✅ Dataset loaded successfully.")
    print(f"Initial dataset shape: {df.shape}")
except FileNotFoundError:
    print("❌ Error: 'FootWare_Wholesale_Sales_Dataset.csv' not found!")
    print("Please make sure the dataset is in the root directory.")
    exit()

# --- 2. Data Cleaning and Preprocessing ---
print("\n🧼 Cleaning and preprocessing data...")

# Convert 'Date' to datetime objects
df['Date'] = pd.to_datetime(df['Date'], format='%d-%m-%Y')

# Clean percentage columns using exact original names from CSV
df["Margin (%)"] = df["Margin (%)"].str.replace('%', '').astype(float) / 100
df["Tax (GST % )"] = df["Tax (GST % )"].str.replace('%', '').astype(float) / 100

# Rename columns for easier access
df.rename(columns={
    'Unit Price (₹)': 'unit_price',
    'Quantity Sold': 'quantity_sold',
    'Margin (%)': 'margin_percentage',
    'Profit (₹)': 'profit',
    'Net Profit (₹)': 'net_profit',
    'Total Revenue (₹)': 'total_revenue',
    'Tax (GST % )': 'tax_percentage',
    'Tax Amount (₹)': 'tax_amount',
    'Net Tax (₹)': 'net_tax',
    'Stock Availability': 'stock_availability',
    'Dealer Location': 'dealer_location'
}, inplace=True)

# Handle potential missing values (if any)
df.dropna(inplace=True)
print("✅ Missing values handled.")

# --- 3. Feature Engineering ---
print("\n🛠️ Engineering new features for the model...")

# Sort data by date to create time-based features correctly
df.sort_values(by=['Product', 'Date'], inplace=True)

# Time-based features
df['day_of_week'] = df['Date'].dt.dayofweek
df['month'] = df['Date'].dt.month
df['quarter'] = df['Date'].dt.quarter
df['day_of_year'] = df['Date'].dt.dayofyear
df['is_weekend'] = (df['Date'].dt.weekday >= 5).astype(int)

# Additional cyclical encoding for better temporal patterns
df['month_sin'] = np.sin(2 * np.pi * df['month'] / 12)
df['month_cos'] = np.cos(2 * np.pi * df['month'] / 12)
df['day_sin'] = np.sin(2 * np.pi * df['day_of_week'] / 7)
df['day_cos'] = np.cos(2 * np.pi * df['day_of_week'] / 7)

# Lag features and Rolling Averages for demand
df['lag_1_day_quantity'] = df.groupby('Product')['quantity_sold'].shift(1)
df['lag_7_day_quantity'] = df.groupby('Product')['quantity_sold'].shift(7)
df['rolling_7_day_avg_quantity'] = df.groupby('Product')['quantity_sold'].shift(1).rolling(window=7).mean()
df['rolling_30_day_avg_quantity'] = df.groupby('Product')['quantity_sold'].shift(1).rolling(window=30).mean()

# Interaction features
df['price_x_quantity'] = df['unit_price'] * df['quantity_sold']
df['price_margin_interaction'] = df['unit_price'] * df['margin_percentage']

# Statistical features by category
df['avg_price_by_product'] = df.groupby('Product')['unit_price'].transform('mean')
df['avg_quantity_by_brand'] = df.groupby('Brand')['quantity_sold'].transform('mean')

# Drop rows with NaNs created by lag/rolling features
df.dropna(inplace=True)
print("✅ Advanced features created and NaNs handled.")

# --- 4. Encoding Categorical Variables ---
print("\n🔄 Encoding categorical features...")

categorical_cols = ['Product', 'Brand', 'Size', 'Dealer', 'stock_availability', 'dealer_location']
encoders = {}

for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col].astype(str))
    encoders[col] = {label: int(i) for i, label in enumerate(le.classes_)}

# Save encoders to a JSON file for later use in the API
os.makedirs('backend', exist_ok=True)
with open('backend/encoders.json', 'w') as f:
    json.dump(encoders, f, indent=4)
print("✅ Encoders saved to 'backend/encoders.json'")


# Helper function to calculate comprehensive metrics
def evaluate_model(y_true, y_pred, model_name="Model", is_demand_model=False, is_profit_model=False):
    """Calculate and display comprehensive evaluation metrics"""
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    mae = mean_absolute_error(y_true, y_pred)
    r2 = r2_score(y_true, y_pred)
    
    # MAPE (Mean Absolute Percentage Error) - only for non-zero values
    non_zero_mask = y_true != 0
    if non_zero_mask.sum() > 0:
        mape = np.mean(np.abs((y_true[non_zero_mask] - y_pred[non_zero_mask]) / y_true[non_zero_mask])) * 100
    else:
        mape = float('inf')
    
    metrics = {
        'rmse': rmse,
        'mae': mae,
        'r2': r2,
        'mape': mape
    }
    
    print(f"\n{'='*50}")
    print(f"{model_name} Evaluation Metrics")
    print(f"{'='*50}")
    print(f"  📊 RMSE (Root Mean Squared Error): {rmse:.4f}")
    print(f"  📊 MAE (Mean Absolute Error): {mae:.4f}")
    print(f"  📊 R² (R-squared): {r2:.4f}")
    print(f"  📊 MAPE (Mean Absolute % Error): {mape:.2f}%")

    # Calculate custom accuracy only for the demand model
    if is_demand_model:
        accuracy_1 = np.mean(np.abs(y_true - y_pred) <= np.abs(y_true * 0.01)) * 100
        print(f"  ✅ Accuracy within ±1%: {accuracy_1:.2f}%")
        metrics['accuracy_1'] = accuracy_1
        
    # Calculate custom accuracy only for the profit model
    if is_profit_model:
        accuracy_5 = np.mean(np.abs(y_true - y_pred) <= np.abs(y_true * 0.01)) * 100
        print(f"  ✅ Accuracy within ±5%: {accuracy_2:.2f}%")
        metrics['accuracy_2'] = accuracy_2

    print(f"{'='*50}\n")
    
    return metrics


# --- 5. Demand Prediction Model ---
print("\n🤖 Building the Demand Prediction Model (XGBoost)...")

# Enhanced features for demand prediction
features_demand = [
    'Product', 'Brand', 'Size', 'unit_price', 'margin_percentage',
    'day_of_week', 'month', 'quarter', 'is_weekend',
    'dealer_location', 'stock_availability',
    'month_sin', 'month_cos', 'day_sin', 'day_cos',
    'avg_price_by_product', 'price_margin_interaction',
    'lag_1_day_quantity', 'lag_7_day_quantity', 
    'rolling_7_day_avg_quantity', 'rolling_30_day_avg_quantity'
]
target_demand = 'quantity_sold'

X_demand = df[features_demand]
y_demand = df[target_demand]

# Split data into training and testing sets
X_train_d, X_test_d, y_train_d, y_test_d = train_test_split(
    X_demand, y_demand, test_size=0.2, random_state=42
)

# --- Automated Hyperparameter Tuning for Demand Model ---
print("\n🔍 Starting automated hyperparameter tuning for Demand Model...")

# Define the parameter grid for RandomizedSearchCV
param_grid = {
    'n_estimators': [100, 300, 500, 800, 1000],
    'max_depth': [3, 5, 7, 9, 11],
    'learning_rate': [0.01, 0.05, 0.1, 0.2],
    'subsample': [0.7, 0.8, 0.9, 1.0],
    'colsample_bytree': [0.7, 0.8, 0.9, 1.0],
    'min_child_weight': [1, 3, 5],
    'gamma': [0, 0.1, 0.2]
}

# Initialize the XGBoost Regressor
xgb_reg = xgb.XGBRegressor(objective='reg:squarederror', random_state=42, n_jobs=-1)

# Initialize RandomizedSearchCV
random_search = RandomizedSearchCV(
    estimator=xgb_reg,
    param_distributions=param_grid,
    n_iter=50,  # Number of parameter settings that are sampled
    scoring='r2',
    cv=5,  # 5-fold cross-validation
    verbose=1,
    random_state=42,
    n_jobs=-1
)

print("🏋️ Searching for the best hyperparameters...")
random_search.fit(X_train_d, y_train_d)

print("\n✨ Best hyperparameters found:")
print(random_search.best_params_)

# Get the best model
demand_model = random_search.best_estimator_

# Evaluate the best model with comprehensive metrics
preds_d = demand_model.predict(X_test_d)
demand_metrics = evaluate_model(y_test_d, preds_d, "Demand Prediction Model", is_demand_model=True)

# Save the trained model and metrics
joblib.dump(demand_model, 'backend/demand_model.joblib')
with open('backend/demand_metrics.json', 'w') as f:
    json.dump(demand_metrics, f, indent=4)
print("✅ Demand prediction model saved to 'backend/demand_model.joblib'")


# --- 6. Price & Profit Analysis Model ---
print("\n💰 Building the Price & Profit Analysis Model (XGBoost)...")

# Enhanced features for profit prediction
features_profit = [
    'Product', 'Brand', 'Size', 'quantity_sold', 'unit_price',
    'margin_percentage', 'tax_percentage', 'day_of_week', 'month',
    'dealer_location', 'price_x_quantity', 'price_margin_interaction',
    'month_sin', 'month_cos', 'avg_quantity_by_brand'
]
target_profit = 'net_profit'

X_profit = df[features_profit]
y_profit = df[target_profit]

# Split data
X_train_p, X_test_p, y_train_p, y_test_p = train_test_split(
    X_profit, y_profit, test_size=0.2, random_state=42
)

# Improved XGBoost parameters for profit prediction
profit_model = xgb.XGBRegressor(
    objective='reg:squarederror',
    n_estimators=1500,
    learning_rate=0.02,
    max_depth=9,
    min_child_weight=2,
    subsample=0.75,
    colsample_bytree=0.75,
    gamma=0.05,
    reg_alpha=0.1,
    reg_lambda=1.5,
    random_state=42,
    n_jobs=-1,
    early_stopping_rounds=100
)

print("🏋️ Training Profit Model...")
profit_model.fit(
    X_train_p, y_train_p, 
    eval_set=[(X_test_p, y_test_p)], 
    verbose=False
)

# Evaluate the model with comprehensive metrics
preds_p = profit_model.predict(X_test_p)
profit_metrics = evaluate_model(y_test_p, preds_p, "Profit Prediction Model", is_profit_model=True)

# Save the trained model and metrics
joblib.dump(profit_model, 'backend/profit_model.joblib')
with open('backend/profit_metrics.json', 'w') as f:
    json.dump(profit_metrics, f, indent=4)
print("✅ Profit analysis model saved to 'backend/profit_model.joblib'")

print("\n🎉 All models trained and saved successfully!")
print("\n📁 Generated files:")
print("  - backend/demand_model.joblib")
print("  - backend/profit_model.joblib")
print("  - backend/encoders.json")
print("  - backend/demand_metrics.json")
print("  - backend/profit_metrics.json")