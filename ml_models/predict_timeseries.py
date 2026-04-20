"""
Time Series Demand Prediction
Predicts next 7 days based on last 7 days of 2024
"""
import pandas as pd
import numpy as np
import joblib
import json
from datetime import datetime, timedelta


class TimeSeriesDemandPredictor:
    """Predict next 7 days demand using last 7 days from 2024"""
    
    def __init__(self, model_dir='ml_models'):
        self.model_dir = model_dir
        
        # Load model and scalers
        self.model = joblib.load(f'{model_dir}/demand_timeseries_model.joblib')
        self.scaler_X = joblib.load(f'{model_dir}/demand_timeseries_scaler_X.joblib')
        self.scaler_y = joblib.load(f'{model_dir}/demand_timeseries_scaler_y.joblib')
        
        # Load metadata
        with open(f'{model_dir}/demand_timeseries_metadata.json', 'r') as f:
            self.metadata = json.load(f)
        
        # Load last 7 days from 2024
        self.last_7_days_2024 = pd.read_csv(f'{model_dir}/last_7_days_2024.csv')
        self.last_7_days_2024['Date'] = pd.to_datetime(self.last_7_days_2024['Date'])
        
        print("✓ Time Series Model Loaded")
        print(f"  Model R²: {self.metadata['metrics']['test_r2']:.4f}")
        print(f"  Model MAE: {self.metadata['metrics']['mae']:.2f} units")
        print(f"  Last 7 days from 2024: {self.last_7_days_2024['Date'].min()} to {self.last_7_days_2024['Date'].max()}")
    
    def prepare_input_from_last_7_days(self):
        """Prepare input features from last 7 days of 2024"""
        feature_cols = self.metadata['feature_names']
        
        # Extract features from last 7 days
        X_window = self.last_7_days_2024[feature_cols].values
        
        # Flatten (7 days * features)
        X_flat = X_window.flatten().reshape(1, -1)
        
        return X_flat
    
    def predict_next_7_days(self, start_date='2026-02-07'):
        """Predict next 7 days starting from given date"""
        print("\n" + "="*70)
        print("PREDICTING NEXT 7 DAYS DEMAND")
        print("="*70)
        
        # Prepare input
        X = self.prepare_input_from_last_7_days()
        
        # Scale input
        X_scaled = self.scaler_X.transform(X)
        
        # Predict
        y_scaled = self.model.predict(X_scaled)
        
        # Inverse transform to get actual values
        y_pred = self.scaler_y.inverse_transform(y_scaled)[0]
        
        # Create forecast dataframe
        start = pd.to_datetime(start_date)
        forecast_dates = [start + timedelta(days=i) for i in range(7)]
        
        forecast_df = pd.DataFrame({
            'Date': forecast_dates,
            'Predicted_Quantity': y_pred,
            'Day_Name': [d.strftime('%A') for d in forecast_dates]
        })
        
        # Add confidence intervals (simple approach using MAE)
        mae = self.metadata['metrics']['mae']
        forecast_df['Lower_Bound'] = forecast_df['Predicted_Quantity'] - (2 * mae)
        forecast_df['Upper_Bound'] = forecast_df['Predicted_Quantity'] + (2 * mae)
        
        # Ensure non-negative
        forecast_df['Lower_Bound'] = forecast_df['Lower_Bound'].clip(lower=0)
        
        print(f"\nForecast for {start_date} to {forecast_dates[-1].strftime('%Y-%m-%d')}:")
        print("-" * 70)
        print(forecast_df.to_string(index=False))
        
        print(f"\n📊 Summary Statistics:")
        print(f"  Average Daily Demand: {y_pred.mean():.2f} units")
        print(f"  Total 7-Day Demand: {y_pred.sum():.2f} units")
        print(f"  Min Daily Demand: {y_pred.min():.2f} units")
        print(f"  Max Daily Demand: {y_pred.max():.2f} units")
        print(f"  Model Accuracy (R²): {self.metadata['metrics']['test_r2']:.4f}")
        print(f"  Average Error (MAE): ±{mae:.2f} units")
        
        return forecast_df
    
    def predict_specific_week(self, week_start_date):
        """Predict for a specific week"""
        return self.predict_next_7_days(week_start_date)
    
    def get_forecast_dict(self, start_date='2026-02-07'):
        """Get forecast as dictionary for API"""
        forecast_df = self.predict_next_7_days(start_date)
        
        return {
            'forecast_start_date': start_date,
            'forecast_end_date': forecast_df['Date'].iloc[-1].strftime('%Y-%m-%d'),
            'predictions': [
                {
                    'date': row['Date'].strftime('%Y-%m-%d'),
                    'day_name': row['Day_Name'],
                    'predicted_quantity': float(row['Predicted_Quantity']),
                    'lower_bound': float(row['Lower_Bound']),
                    'upper_bound': float(row['Upper_Bound'])
                }
                for _, row in forecast_df.iterrows()
            ],
            'summary': {
                'total_7day_demand': float(forecast_df['Predicted_Quantity'].sum()),
                'average_daily_demand': float(forecast_df['Predicted_Quantity'].mean()),
                'min_daily_demand': float(forecast_df['Predicted_Quantity'].min()),
                'max_daily_demand': float(forecast_df['Predicted_Quantity'].max())
            },
            'model_info': {
                'r2_score': self.metadata['metrics']['test_r2'],
                'mae': self.metadata['metrics']['mae'],
                'rmse': self.metadata['metrics']['rmse']
            },
            'based_on': {
                'last_7_days_start': self.last_7_days_2024['Date'].min().strftime('%Y-%m-%d'),
                'last_7_days_end': self.last_7_days_2024['Date'].max().strftime('%Y-%m-%d'),
                'note': 'Predictions based on last 7 days of 2024 data'
            }
        }


if __name__ == "__main__":
    # Example usage
    predictor = TimeSeriesDemandPredictor()
    
    # Predict next 7 days starting from Feb 7, 2026
    forecast = predictor.predict_next_7_days('2026-02-07')
    
    print("\n" + "="*70)
    print("FORECAST SAVED")
    print("="*70)
    forecast.to_csv('ml_models/demand_forecast_2026.csv', index=False)
    print("✓ Saved to: ml_models/demand_forecast_2026.csv")
