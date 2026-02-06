"""
Training Script for Footwear Sales Prediction Models
"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
from xgboost import XGBRegressor
import joblib
import json
from data_preprocessing import FootwearDataPreprocessor
import warnings
warnings.filterwarnings('ignore')


class FootwearSalesModels:
    """Train and evaluate ML models for footwear sales predictions"""
    
    def __init__(self):
        self.preprocessor = FootwearDataPreprocessor()
        self.models = {}
        self.best_models = {}
        self.metrics = {}
    
    def train_demand_model(self, X_train, X_test, y_train, y_test):
        """Train model to predict Quantity Sold (Demand Forecasting)"""
        print("\n" + "="*60)
        print("TRAINING DEMAND FORECASTING MODEL")
        print("="*60)
        print("NOTE: Demand has weak correlations with features (see diagnosis)")
        print("="*60)
        
        models = {
            'Random Forest': RandomForestRegressor(
                n_estimators=50, 
                max_depth=10, 
                min_samples_split=10,
                random_state=42
            ),
            'Gradient Boosting': GradientBoostingRegressor(
                n_estimators=50, 
                max_depth=3, 
                learning_rate=0.1,
                random_state=42
            ),
            'XGBoost': XGBRegressor(
                n_estimators=50, 
                max_depth=3, 
                learning_rate=0.1,
                random_state=42
            ),
            'Ridge Regression': Ridge(alpha=1.0, random_state=42),
            'Mean Baseline': None  # Just predict mean
        }
        
        results = {}
        mean_baseline = y_train.mean()
        
        for name, model in models.items():
            print(f"\nTraining {name}...")
            
            if name == 'Mean Baseline':
                # Baseline: just predict the mean
                y_pred_train = np.full(len(y_train), mean_baseline)
                y_pred_test = np.full(len(y_test), mean_baseline)
            else:
                # Train model
                model.fit(X_train, y_train)
                y_pred_train = model.predict(X_train)
                y_pred_test = model.predict(X_test)
            
            # Metrics
            train_r2 = r2_score(y_train, y_pred_train)
            test_r2 = r2_score(y_test, y_pred_test)
            test_rmse = np.sqrt(mean_squared_error(y_test, y_pred_test))
            test_mae = mean_absolute_error(y_test, y_pred_test)
            
            results[name] = {
                'model': model if name != 'Mean Baseline' else 'baseline',
                'train_r2': train_r2,
                'test_r2': test_r2,
                'rmse': test_rmse,
                'mae': test_mae
            }
            
            print(f"  Train R²: {train_r2:.4f}")
            print(f"  Test R²: {test_r2:.4f}")
            print(f"  RMSE: {test_rmse:.4f} units")
            print(f"  MAE: {test_mae:.4f} units")
        
        # Select best model based on test R2
        best_model_name = max(results, key=lambda x: results[x]['test_r2'])
        best_model = results[best_model_name]['model']
        
        print(f"\n{'='*60}")
        print(f"✓ BEST MODEL: {best_model_name}")
        print(f"{'='*60}")
        print(f"  Test R² Score: {results[best_model_name]['test_r2']:.4f}")
        print(f"  Test MAE: {results[best_model_name]['mae']:.4f} units")
        
        if results[best_model_name]['test_r2'] < 0.1:
            print(f"\n⚠️  WARNING: Low R² score indicates weak predictability")
            print(f"   Recommendation: Use statistical approach (mean ± std dev)")
            print(f"   Mean demand: {mean_baseline:.1f} units")
            print(f"   Std dev: {y_train.std():.1f} units")
        
        # If baseline is best, use Ridge as fallback
        if best_model_name == 'Mean Baseline':
            print(f"\n   Using Ridge Regression as model (baseline is best)")
            best_model = results['Ridge Regression']['model']
            return best_model, results['Ridge Regression']
        
        return best_model, results[best_model_name]
    
    def train_profit_model(self, X_train, X_test, y_train, y_test):
        """Train model to predict Net Profit - OPTIMIZED"""
        print("\n" + "="*60)
        print("TRAINING PROFIT PREDICTION MODEL (OPTIMIZED)")
        print("="*60)
        
        models = {
            'Random Forest': RandomForestRegressor(
                n_estimators=200, 
                max_depth=20, 
                min_samples_split=5,
                min_samples_leaf=2,
                random_state=42,
                n_jobs=-1
            ),
            'Gradient Boosting': GradientBoostingRegressor(
                n_estimators=200, 
                max_depth=7, 
                learning_rate=0.05,
                subsample=0.8,
                random_state=42
            ),
            'XGBoost': XGBRegressor(
                n_estimators=200, 
                max_depth=7, 
                learning_rate=0.05,
                subsample=0.8,
                colsample_bytree=0.8,
                random_state=42
            ),
            'Ridge Regression': Ridge(alpha=10.0, random_state=42)
        }
        
        results = {}
        
        for name, model in models.items():
            print(f"\nTraining {name}...")
            
            # Train model
            model.fit(X_train, y_train)
            
            # Predictions
            y_pred_train = model.predict(X_train)
            y_pred_test = model.predict(X_test)
            
            # Metrics
            train_r2 = r2_score(y_train, y_pred_train)
            test_r2 = r2_score(y_test, y_pred_test)
            test_rmse = np.sqrt(mean_squared_error(y_test, y_pred_test))
            test_mae = mean_absolute_error(y_test, y_pred_test)
            
            # Calculate MAPE (Mean Absolute Percentage Error)
            mape = np.mean(np.abs((y_test - y_pred_test) / y_test)) * 100
            
            results[name] = {
                'model': model,
                'train_r2': train_r2,
                'test_r2': test_r2,
                'rmse': test_rmse,
                'mae': test_mae,
                'mape': mape
            }
            
            print(f"  Train R²: {train_r2:.4f}")
            print(f"  Test R²: {test_r2:.4f}")
            print(f"  RMSE: ₹{test_rmse:.2f}")
            print(f"  MAE: ₹{test_mae:.2f}")
            print(f"  MAPE: {mape:.2f}%")
        
        # Select best model
        best_model_name = max(results, key=lambda x: results[x]['test_r2'])
        best_model = results[best_model_name]['model']
        
        print(f"\n{'='*60}")
        print(f"✓ BEST MODEL: {best_model_name}")
        print(f"{'='*60}")
        print(f"  Test R² Score: {results[best_model_name]['test_r2']:.4f}")
        print(f"  Test MAE: ₹{results[best_model_name]['mae']:.2f}")
        print(f"  Test MAPE: {results[best_model_name]['mape']:.2f}%")
        print(f"  Interpretation: Model explains {results[best_model_name]['test_r2']*100:.1f}% of profit variance")
        
        return best_model, results[best_model_name]
    
    def train_all_models(self, data_path='FootWare_Wholesale_Sales_Dataset.csv'):
        """Complete training pipeline"""
        print("\n" + "="*60)
        print("FOOTWEAR SALES ML PIPELINE")
        print("="*60)
        
        # Load and preprocess data
        print("\n1. Loading and preprocessing data...")
        df = self.preprocessor.load_data(data_path)
        print(f"   Loaded {len(df)} records")
        
        df = self.preprocessor.encode_categorical_features(df, fit=True)
        df = self.preprocessor.create_features(df)
        
        # Save encoders
        self.preprocessor.save_encoders()
        print("   ✓ Encoders saved")
        
        # Train Demand Model
        print("\n2. Training Demand Forecasting Model...")
        X_demand, y_demand = self.preprocessor.prepare_features_for_model(
            df, 'Quantity Sold', fit=True
        )
        
        X_train_d, X_test_d, y_train_d, y_test_d = train_test_split(
            X_demand, y_demand, test_size=0.2, random_state=42
        )
        
        demand_model, demand_metrics = self.train_demand_model(
            X_train_d, X_test_d, y_train_d, y_test_d
        )
        
        # Save demand model
        joblib.dump(demand_model, 'ml_models/demand_model.joblib')
        with open('ml_models/demand_metrics.json', 'w') as f:
            json.dump({k: v for k, v in demand_metrics.items() if k != 'model'}, f, indent=2)
        print("   ✓ Demand model saved")
        
        # Train Profit Model
        print("\n3. Training Profit Prediction Model...")
        X_profit, y_profit = self.preprocessor.prepare_features_for_model(
            df, 'Net Profit (₹)', fit=True  # Changed to True
        )
        
        X_train_p, X_test_p, y_train_p, y_test_p = train_test_split(
            X_profit, y_profit, test_size=0.2, random_state=42
        )
        
        profit_model, profit_metrics = self.train_profit_model(
            X_train_p, X_test_p, y_train_p, y_test_p
        )
        
        # Save profit model
        joblib.dump(profit_model, 'ml_models/profit_model.joblib')
        with open('ml_models/profit_metrics.json', 'w') as f:
            json.dump({k: v for k, v in profit_metrics.items() if k != 'model'}, f, indent=2)
        print("   ✓ Profit model saved")
        
        # Save scaler
        joblib.dump(self.preprocessor.scaler_demand, 'ml_models/scaler_demand.joblib')
        joblib.dump(self.preprocessor.scaler_profit, 'ml_models/scaler_profit.joblib')
        
        # Save feature columns
        with open('ml_models/feature_columns.json', 'w') as f:
            json.dump({
                'demand': self.preprocessor.feature_columns_demand,
                'profit': self.preprocessor.feature_columns_profit
            }, f, indent=2)
        
        print("\n" + "="*60)
        print("TRAINING COMPLETE!")
        print("="*60)
        print("\nSaved Models:")
        print("  • ml_models/demand_model.joblib")
        print("  • ml_models/profit_model.joblib")
        print("  • ml_models/scaler_demand.joblib")
        print("  • ml_models/scaler_profit.joblib")
        print("  • ml_models/encoders.json")
        print("  • ml_models/feature_columns.json")
        
        return {
            'demand_model': demand_model,
            'profit_model': profit_model,
            'demand_metrics': demand_metrics,
            'profit_metrics': profit_metrics
        }


if __name__ == "__main__":
    trainer = FootwearSalesModels()
    results = trainer.train_all_models()
