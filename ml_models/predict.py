"""
Prediction Module for Footwear Sales Models
"""
import pandas as pd
import numpy as np
import joblib
import json
from datetime import datetime
from data_preprocessing import FootwearDataPreprocessor


class FootwearSalesPredictor:
    """Make predictions using trained models"""
    
    def __init__(self, model_dir='ml_models'):
        self.model_dir = model_dir
        self.preprocessor = FootwearDataPreprocessor()
        
        # Load models
        self.demand_model = joblib.load(f'{model_dir}/demand_model.joblib')
        self.profit_model = joblib.load(f'{model_dir}/profit_model.joblib')
        self.scaler_demand = joblib.load(f'{model_dir}/scaler_demand.joblib')
        self.scaler_profit = joblib.load(f'{model_dir}/scaler_profit.joblib')
        
        # Load encoders
        self.preprocessor.load_encoders(f'{model_dir}/encoders.json')
        self.preprocessor.scaler_demand = self.scaler_demand
        self.preprocessor.scaler_profit = self.scaler_profit
        
        # Load feature columns
        with open(f'{model_dir}/feature_columns.json', 'r') as f:
            feature_cols = json.load(f)
            self.feature_columns_demand = feature_cols['demand']
            self.feature_columns_profit = feature_cols['profit']
        
        self.preprocessor.feature_columns_demand = self.feature_columns_demand
        self.preprocessor.feature_columns_profit = self.feature_columns_profit
        
        # Load metrics
        with open(f'{model_dir}/demand_metrics.json', 'r') as f:
            self.demand_metrics = json.load(f)
        
        with open(f'{model_dir}/profit_metrics.json', 'r') as f:
            self.profit_metrics = json.load(f)
    
    def prepare_input(self, input_data, for_profit=False):
        """Prepare input data for prediction"""
        # Convert to DataFrame if dict
        if isinstance(input_data, dict):
            df = pd.DataFrame([input_data])
        else:
            df = input_data.copy()
        
        # Parse date if provided
        if 'Date' in df.columns:
            df['Date'] = pd.to_datetime(df['Date'], format='%Y-%m-%d', errors='coerce')
            if df['Date'].isna().any():
                df['Date'] = pd.to_datetime(df['Date'], format='%d-%m-%Y', errors='coerce')
            df['Year'] = df['Date'].dt.year
            df['Month'] = df['Date'].dt.month
            df['Day'] = df['Date'].dt.day
            df['DayOfWeek'] = df['Date'].dt.dayofweek
            df['Quarter'] = df['Date'].dt.quarter
        else:
            # Use current date
            now = datetime.now()
            df['Year'] = now.year
            df['Month'] = now.month
            df['Day'] = now.day
            df['DayOfWeek'] = now.weekday()
            df['Quarter'] = (now.month - 1) // 3 + 1
        
        # Clean percentage columns
        if 'Margin (%)' in df.columns:
            df['Margin'] = df['Margin (%)'].astype(str).str.rstrip('%').astype(float)
        
        if 'Tax (GST % )' in df.columns:
            df['Tax_Rate'] = df['Tax (GST % )'].astype(str).str.rstrip('%').astype(float)
        
        # Encode categorical features
        df = self.preprocessor.encode_categorical_features(df, fit=False)
        
        # Create engineered features
        df = self.preprocessor.create_features(df)
        
        # Select features based on model type
        if for_profit:
            feature_cols = self.feature_columns_profit
            scaler = self.scaler_profit
        else:
            feature_cols = self.feature_columns_demand
            scaler = self.scaler_demand
        
        # Filter only existing columns
        available_cols = [col for col in feature_cols if col in df.columns]
        missing_cols = [col for col in feature_cols if col not in df.columns]
        
        if missing_cols:
            # Add missing columns with default values
            for col in missing_cols:
                df[col] = 0
        
        # Select and order features
        X = df[feature_cols].copy()
        
        # Convert categorical to numeric
        for col in X.columns:
            if X[col].dtype.name == 'category':
                X[col] = X[col].astype(float)
        
        X = X.fillna(X.median())
        
        # Scale features
        X_scaled = scaler.transform(X)
        X_scaled = pd.DataFrame(X_scaled, columns=feature_cols)
        
        return X_scaled
    
    def predict_demand(self, input_data):
        """Predict quantity sold (demand)"""
        X = self.prepare_input(input_data, for_profit=False)
        prediction = self.demand_model.predict(X)
        
        return {
            'predicted_quantity': float(prediction[0]),
            'model_r2_score': self.demand_metrics['test_r2'],
            'model_mae': self.demand_metrics['mae'],
            'note': 'Demand has weak predictability. Consider using mean ± std dev approach.'
        }
    
    def predict_profit(self, input_data):
        """Predict net profit"""
        X = self.prepare_input(input_data, for_profit=True)
        prediction = self.profit_model.predict(X)
        
        return {
            'predicted_profit': float(prediction[0]),
            'model_r2_score': self.profit_metrics['test_r2'],
            'model_mae': self.profit_metrics['mae'],
            'model_mape': self.profit_metrics.get('mape', 0)
        }
    
    def predict_all(self, input_data):
        """Make all predictions at once"""
        demand_result = self.predict_demand(input_data)
        profit_result = self.predict_profit(input_data)
        
        return {
            'demand_forecast': demand_result,
            'profit_forecast': profit_result
        }
    
    def batch_predict(self, input_file, output_file=None):
        """Make predictions for multiple records"""
        # Load data
        df = pd.read_csv(input_file)
        
        # Make predictions
        demand_predictions = []
        profit_predictions = []
        
        for idx, row in df.iterrows():
            try:
                demand_pred = self.predict_demand(row.to_dict())
                profit_pred = self.predict_profit(row.to_dict())
                
                demand_predictions.append(demand_pred['predicted_quantity'])
                profit_predictions.append(profit_pred['predicted_profit'])
            except Exception as e:
                print(f"Error predicting row {idx}: {e}")
                demand_predictions.append(None)
                profit_predictions.append(None)
        
        # Add predictions to dataframe
        df['Predicted_Quantity'] = demand_predictions
        df['Predicted_Profit'] = profit_predictions
        
        # Save if output file specified
        if output_file:
            df.to_csv(output_file, index=False)
            print(f"Predictions saved to {output_file}")
        
        return df


# Example usage
if __name__ == "__main__":
    predictor = FootwearSalesPredictor()
    
    # Example prediction
    sample_input = {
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
    
    print("\n" + "="*60)
    print("SAMPLE PREDICTION")
    print("="*60)
    print("\nInput:")
    for key, value in sample_input.items():
        print(f"  {key}: {value}")
    
    results = predictor.predict_all(sample_input)
    
    print("\n" + "-"*60)
    print("PREDICTIONS:")
    print("-"*60)
    print(f"\nDemand Forecast:")
    print(f"  Predicted Quantity: {results['demand_forecast']['predicted_quantity']:.2f} units")
    print(f"  Model R² Score: {results['demand_forecast']['model_r2_score']:.4f}")
    
    print(f"\nProfit Forecast:")
    print(f"  Predicted Profit: ₹{results['profit_forecast']['predicted_profit']:.2f}")
    print(f"  Model R² Score: {results['profit_forecast']['model_r2_score']:.4f}")
