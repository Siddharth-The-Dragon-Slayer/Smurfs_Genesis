"""
Time Series Demand Forecasting Model
Uses last 7 days to predict next 7 days
"""
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from xgboost import XGBRegressor
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import joblib
import json
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')


class TimeSeriesDemandForecaster:
    """Time series forecasting for demand prediction"""
    
    def __init__(self):
        self.model = None
        self.scaler_X = StandardScaler()
        self.scaler_y = StandardScaler()
        self.feature_names = []
        
    def load_data(self, filepath='FootWare_Wholesale_Sales_Dataset.csv'):
        """Load and prepare time series data"""
        print("\n" + "="*70)
        print("LOADING TIME SERIES DATA")
        print("="*70)
        
        df = pd.read_csv(filepath)
        
        # Clean column names
        df.columns = df.columns.str.strip()
        
        # Parse date
        df['Date'] = pd.to_datetime(df['Date'], format='%d-%m-%Y')
        
        # Sort by date
        df = df.sort_values('Date')
        
        print(f"\nData Range:")
        print(f"  Start: {df['Date'].min()}")
        print(f"  End: {df['Date'].max()}")
        print(f"  Total Days: {(df['Date'].max() - df['Date'].min()).days}")
        print(f"  Total Records: {len(df)}")
        
        return df
    
    def create_daily_aggregates(self, df):
        """Aggregate data by day"""
        print("\n" + "="*70)
        print("CREATING DAILY AGGREGATES")
        print("="*70)
        
        # Group by date and aggregate
        daily = df.groupby('Date').agg({
            'Quantity Sold': ['sum', 'mean', 'std', 'count'],
            'Unit Price (₹)': 'mean',
            'Net Profit (₹)': 'sum',
            'Stock Availability': 'mean'
        }).reset_index()
        
        # Flatten column names
        daily.columns = ['Date', 'Total_Quantity', 'Avg_Quantity', 'Std_Quantity', 
                        'Num_Transactions', 'Avg_Price', 'Total_Profit', 'Avg_Stock']
        
        # Fill missing std with 0
        daily['Std_Quantity'] = daily['Std_Quantity'].fillna(0)
        
        # Add time features
        daily['DayOfWeek'] = daily['Date'].dt.dayofweek
        daily['Month'] = daily['Date'].dt.month
        daily['Quarter'] = daily['Date'].dt.quarter
        daily['DayOfMonth'] = daily['Date'].dt.day
        daily['WeekOfYear'] = daily['Date'].dt.isocalendar().week
        
        # Add rolling features (7-day moving averages)
        daily['MA7_Quantity'] = daily['Total_Quantity'].rolling(window=7, min_periods=1).mean()
        daily['MA7_Price'] = daily['Avg_Price'].rolling(window=7, min_periods=1).mean()
        daily['MA7_Profit'] = daily['Total_Profit'].rolling(window=7, min_periods=1).mean()
        
        # Add lag features (previous days)
        for lag in [1, 2, 3, 7]:
            daily[f'Lag{lag}_Quantity'] = daily['Total_Quantity'].shift(lag)
        
        # Fill NaN from lags with forward fill
        daily = daily.ffill().fillna(0)
        
        print(f"\nDaily aggregates created:")
        print(f"  Total days: {len(daily)}")
        print(f"  Features: {len(daily.columns)}")
        
        return daily
    
    def create_sequences(self, daily_data, lookback=7, forecast_horizon=7):
        """Create sequences for training: use last 7 days to predict next 7 days"""
        print("\n" + "="*70)
        print(f"CREATING SEQUENCES (Lookback={lookback}, Forecast={forecast_horizon})")
        print("="*70)
        
        feature_cols = [
            'Total_Quantity', 'Avg_Quantity', 'Std_Quantity', 'Num_Transactions',
            'Avg_Price', 'Total_Profit', 'Avg_Stock',
            'DayOfWeek', 'Month', 'Quarter', 'DayOfMonth', 'WeekOfYear',
            'MA7_Quantity', 'MA7_Price', 'MA7_Profit',
            'Lag1_Quantity', 'Lag2_Quantity', 'Lag3_Quantity', 'Lag7_Quantity'
        ]
        
        self.feature_names = feature_cols
        
        X_sequences = []
        y_sequences = []
        dates = []
        
        # Create sequences
        for i in range(len(daily_data) - lookback - forecast_horizon + 1):
            # Input: last 7 days
            X_window = daily_data.iloc[i:i+lookback][feature_cols].values
            
            # Flatten the window (7 days * features)
            X_flat = X_window.flatten()
            
            # Output: next 7 days total quantity
            y_window = daily_data.iloc[i+lookback:i+lookback+forecast_horizon]['Total_Quantity'].values
            
            X_sequences.append(X_flat)
            y_sequences.append(y_window)
            dates.append(daily_data.iloc[i+lookback]['Date'])
        
        X = np.array(X_sequences)
        y = np.array(y_sequences)
        
        print(f"\nSequences created:")
        print(f"  X shape: {X.shape} (samples, features)")
        print(f"  y shape: {y.shape} (samples, forecast_days)")
        print(f"  Total sequences: {len(X)}")
        
        return X, y, dates
    
    def train_model(self, X_train, y_train, X_test, y_test):
        """Train time series forecasting model"""
        print("\n" + "="*70)
        print("TRAINING TIME SERIES MODELS")
        print("="*70)
        
        # We'll predict each day separately using MultiOutput approach
        from sklearn.multioutput import MultiOutputRegressor
        
        models = {
            'Random Forest': MultiOutputRegressor(
                RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42)
            ),
            'Gradient Boosting': MultiOutputRegressor(
                GradientBoostingRegressor(n_estimators=100, max_depth=5, random_state=42)
            ),
            'XGBoost': MultiOutputRegressor(
                XGBRegressor(n_estimators=100, max_depth=5, random_state=42)
            )
        }
        
        results = {}
        
        for name, model in models.items():
            print(f"\nTraining {name}...")
            
            # Train
            model.fit(X_train, y_train)
            
            # Predict
            y_pred_train = model.predict(X_train)
            y_pred_test = model.predict(X_test)
            
            # Metrics (average across all forecast days)
            train_r2 = r2_score(y_train, y_pred_train)
            test_r2 = r2_score(y_test, y_pred_test)
            test_rmse = np.sqrt(mean_squared_error(y_test, y_pred_test))
            test_mae = mean_absolute_error(y_test, y_pred_test)
            
            results[name] = {
                'model': model,
                'train_r2': train_r2,
                'test_r2': test_r2,
                'rmse': test_rmse,
                'mae': test_mae
            }
            
            print(f"  Train R²: {train_r2:.4f}")
            print(f"  Test R²: {test_r2:.4f}")
            print(f"  RMSE: {test_rmse:.2f} units")
            print(f"  MAE: {test_mae:.2f} units")
        
        # Select best model
        best_name = max(results, key=lambda x: results[x]['test_r2'])
        best_model = results[best_name]['model']
        
        print(f"\n{'='*70}")
        print(f"✓ BEST MODEL: {best_name}")
        print(f"{'='*70}")
        print(f"  Test R²: {results[best_name]['test_r2']:.4f}")
        print(f"  Test MAE: {results[best_name]['mae']:.2f} units")
        
        return best_model, results[best_name]
    
    def train_pipeline(self, filepath='FootWare_Wholesale_Sales_Dataset.csv'):
        """Complete training pipeline"""
        print("\n" + "="*70)
        print("TIME SERIES DEMAND FORECASTING - TRAINING PIPELINE")
        print("="*70)
        
        # Load data
        df = self.load_data(filepath)
        
        # Create daily aggregates
        daily = self.create_daily_aggregates(df)
        
        # Create sequences
        X, y, dates = self.create_sequences(daily, lookback=7, forecast_horizon=7)
        
        # Scale features
        print("\nScaling features...")
        X_scaled = self.scaler_X.fit_transform(X)
        y_scaled = self.scaler_y.fit_transform(y)
        
        # Split data (80/20)
        split_idx = int(len(X_scaled) * 0.8)
        X_train = X_scaled[:split_idx]
        X_test = X_scaled[split_idx:]
        y_train = y_scaled[:split_idx]
        y_test = y_scaled[split_idx:]
        
        print(f"\nTrain/Test Split:")
        print(f"  Train: {len(X_train)} sequences")
        print(f"  Test: {len(X_test)} sequences")
        
        # Train model
        self.model, metrics = self.train_model(X_train, y_train, X_test, y_test)
        
        # Save model and scalers
        print("\n" + "="*70)
        print("SAVING MODEL")
        print("="*70)
        
        joblib.dump(self.model, 'ml_models/demand_timeseries_model.joblib')
        joblib.dump(self.scaler_X, 'ml_models/demand_timeseries_scaler_X.joblib')
        joblib.dump(self.scaler_y, 'ml_models/demand_timeseries_scaler_y.joblib')
        
        # Save metadata
        metadata = {
            'metrics': {k: v for k, v in metrics.items() if k != 'model'},
            'feature_names': self.feature_names,
            'lookback': 7,
            'forecast_horizon': 7,
            'training_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'data_range': {
                'start': df['Date'].min().strftime('%Y-%m-%d'),
                'end': df['Date'].max().strftime('%Y-%m-%d')
            }
        }
        
        with open('ml_models/demand_timeseries_metadata.json', 'w') as f:
            json.dump(metadata, f, indent=2)
        
        print("\n✓ Model saved:")
        print("  • ml_models/demand_timeseries_model.joblib")
        print("  • ml_models/demand_timeseries_scaler_X.joblib")
        print("  • ml_models/demand_timeseries_scaler_y.joblib")
        print("  • ml_models/demand_timeseries_metadata.json")
        
        # Get last 7 days from 2024 for future predictions
        last_7_days_2024 = daily.tail(7)
        last_7_days_2024.to_csv('ml_models/last_7_days_2024.csv', index=False)
        print("  • ml_models/last_7_days_2024.csv (for 2026 predictions)")
        
        print("\n" + "="*70)
        print("TRAINING COMPLETE!")
        print("="*70)
        
        return metrics


if __name__ == "__main__":
    forecaster = TimeSeriesDemandForecaster()
    metrics = forecaster.train_pipeline()
