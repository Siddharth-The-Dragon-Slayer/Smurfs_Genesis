"""
Visualization script for model performance and predictions
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from data_preprocessing import FootwearDataPreprocessor
import joblib
import json

sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (12, 8)


def plot_model_performance():
    """Visualize model performance metrics"""
    # Load metrics
    with open('ml_models/demand_metrics.json', 'r') as f:
        demand_metrics = json.load(f)
    
    with open('ml_models/profit_metrics.json', 'r') as f:
        profit_metrics = json.load(f)
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Demand model metrics
    metrics_d = ['train_r2', 'test_r2']
    values_d = [demand_metrics['train_r2'], demand_metrics['test_r2']]
    
    axes[0].bar(metrics_d, values_d, color=['#3498db', '#2ecc71'])
    axes[0].set_title('Demand Forecasting Model Performance', fontsize=14, fontweight='bold')
    axes[0].set_ylabel('R² Score', fontsize=12)
    axes[0].set_ylim([0, 1])
    axes[0].axhline(y=0.8, color='r', linestyle='--', alpha=0.5, label='Good threshold')
    axes[0].legend()
    
    for i, v in enumerate(values_d):
        axes[0].text(i, v + 0.02, f'{v:.4f}', ha='center', fontweight='bold')
    
    # Profit model metrics
    metrics_p = ['train_r2', 'test_r2']
    values_p = [profit_metrics['train_r2'], profit_metrics['test_r2']]
    
    axes[1].bar(metrics_p, values_p, color=['#e74c3c', '#f39c12'])
    axes[1].set_title('Profit Prediction Model Performance', fontsize=14, fontweight='bold')
    axes[1].set_ylabel('R² Score', fontsize=12)
    axes[1].set_ylim([0, 1])
    axes[1].axhline(y=0.8, color='r', linestyle='--', alpha=0.5, label='Good threshold')
    axes[1].legend()
    
    for i, v in enumerate(values_p):
        axes[1].text(i, v + 0.02, f'{v:.4f}', ha='center', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('ml_models/model_performance.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: ml_models/model_performance.png")
    plt.close()


def plot_feature_importance():
    """Plot feature importance for Random Forest models"""
    # Load models
    demand_model = joblib.load('ml_models/demand_model.joblib')
    profit_model = joblib.load('ml_models/profit_model.joblib')
    
    # Load feature names
    with open('ml_models/feature_columns.json', 'r') as f:
        feature_names = json.load(f)
    
    # Check if models have feature_importances_
    if hasattr(demand_model, 'feature_importances_'):
        fig, axes = plt.subplots(2, 1, figsize=(12, 10))
        
        # Demand model feature importance
        importance_d = demand_model.feature_importances_
        indices_d = np.argsort(importance_d)[::-1][:15]  # Top 15 features
        
        axes[0].barh(range(len(indices_d)), importance_d[indices_d], color='#3498db')
        axes[0].set_yticks(range(len(indices_d)))
        axes[0].set_yticklabels([feature_names[i] for i in indices_d])
        axes[0].set_xlabel('Importance Score', fontsize=12)
        axes[0].set_title('Top 15 Features - Demand Forecasting Model', fontsize=14, fontweight='bold')
        axes[0].invert_yaxis()
        
        # Profit model feature importance
        if hasattr(profit_model, 'feature_importances_'):
            importance_p = profit_model.feature_importances_
            indices_p = np.argsort(importance_p)[::-1][:15]
            
            axes[1].barh(range(len(indices_p)), importance_p[indices_p], color='#e74c3c')
            axes[1].set_yticks(range(len(indices_p)))
            axes[1].set_yticklabels([feature_names[i] for i in indices_p])
            axes[1].set_xlabel('Importance Score', fontsize=12)
            axes[1].set_title('Top 15 Features - Profit Prediction Model', fontsize=14, fontweight='bold')
            axes[1].invert_yaxis()
        
        plt.tight_layout()
        plt.savefig('ml_models/feature_importance.png', dpi=300, bbox_inches='tight')
        print("✓ Saved: ml_models/feature_importance.png")
        plt.close()
    else:
        print("⚠ Feature importance not available for this model type")


def plot_predictions_vs_actual():
    """Plot predicted vs actual values on test set"""
    # Load data
    preprocessor = FootwearDataPreprocessor()
    df = preprocessor.load_data('FootWare_Wholesale_Sales_Dataset.csv')
    df = preprocessor.encode_categorical_features(df, fit=True)
    df = preprocessor.create_features(df)
    
    # Load models
    demand_model = joblib.load('ml_models/demand_model.joblib')
    profit_model = joblib.load('ml_models/profit_model.joblib')
    
    # Prepare features
    X_demand, y_demand = preprocessor.prepare_features_for_model(df, 'Quantity Sold', fit=True)
    X_profit, y_profit = preprocessor.prepare_features_for_model(df, 'Net Profit (₹)', fit=False)
    
    # Make predictions
    y_pred_demand = demand_model.predict(X_demand)
    y_pred_profit = profit_model.predict(X_profit)
    
    # Sample for visualization (use 500 random points)
    sample_size = min(500, len(y_demand))
    sample_indices = np.random.choice(len(y_demand), sample_size, replace=False)
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    # Demand predictions
    axes[0].scatter(y_demand.iloc[sample_indices], y_pred_demand[sample_indices], 
                   alpha=0.5, color='#3498db', s=30)
    axes[0].plot([y_demand.min(), y_demand.max()], 
                [y_demand.min(), y_demand.max()], 
                'r--', lw=2, label='Perfect Prediction')
    axes[0].set_xlabel('Actual Quantity Sold', fontsize=12)
    axes[0].set_ylabel('Predicted Quantity Sold', fontsize=12)
    axes[0].set_title('Demand Forecasting: Predicted vs Actual', fontsize=14, fontweight='bold')
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)
    
    # Profit predictions
    axes[1].scatter(y_profit.iloc[sample_indices], y_pred_profit[sample_indices], 
                   alpha=0.5, color='#e74c3c', s=30)
    axes[1].plot([y_profit.min(), y_profit.max()], 
                [y_profit.min(), y_profit.max()], 
                'r--', lw=2, label='Perfect Prediction')
    axes[1].set_xlabel('Actual Net Profit (₹)', fontsize=12)
    axes[1].set_ylabel('Predicted Net Profit (₹)', fontsize=12)
    axes[1].set_title('Profit Prediction: Predicted vs Actual', fontsize=14, fontweight='bold')
    axes[1].legend()
    axes[1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('ml_models/predictions_vs_actual.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: ml_models/predictions_vs_actual.png")
    plt.close()


def plot_error_distribution():
    """Plot distribution of prediction errors"""
    # Load data
    preprocessor = FootwearDataPreprocessor()
    df = preprocessor.load_data('FootWare_Wholesale_Sales_Dataset.csv')
    df = preprocessor.encode_categorical_features(df, fit=True)
    df = preprocessor.create_features(df)
    
    # Load models
    demand_model = joblib.load('ml_models/demand_model.joblib')
    profit_model = joblib.load('ml_models/profit_model.joblib')
    
    # Prepare features
    X_demand, y_demand = preprocessor.prepare_features_for_model(df, 'Quantity Sold', fit=True)
    X_profit, y_profit = preprocessor.prepare_features_for_model(df, 'Net Profit (₹)', fit=False)
    
    # Calculate errors
    y_pred_demand = demand_model.predict(X_demand)
    y_pred_profit = profit_model.predict(X_profit)
    
    errors_demand = y_demand - y_pred_demand
    errors_profit = y_profit - y_pred_profit
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Demand errors
    axes[0].hist(errors_demand, bins=50, color='#3498db', alpha=0.7, edgecolor='black')
    axes[0].axvline(x=0, color='r', linestyle='--', lw=2, label='Zero Error')
    axes[0].set_xlabel('Prediction Error (Actual - Predicted)', fontsize=12)
    axes[0].set_ylabel('Frequency', fontsize=12)
    axes[0].set_title('Demand Forecasting Error Distribution', fontsize=14, fontweight='bold')
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)
    
    # Profit errors
    axes[1].hist(errors_profit, bins=50, color='#e74c3c', alpha=0.7, edgecolor='black')
    axes[1].axvline(x=0, color='r', linestyle='--', lw=2, label='Zero Error')
    axes[1].set_xlabel('Prediction Error (Actual - Predicted) ₹', fontsize=12)
    axes[1].set_ylabel('Frequency', fontsize=12)
    axes[1].set_title('Profit Prediction Error Distribution', fontsize=14, fontweight='bold')
    axes[1].legend()
    axes[1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('ml_models/error_distribution.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: ml_models/error_distribution.png")
    plt.close()


if __name__ == "__main__":
    print("\n" + "="*60)
    print("GENERATING VISUALIZATIONS")
    print("="*60 + "\n")
    
    try:
        print("1. Model Performance Comparison...")
        plot_model_performance()
        
        print("\n2. Feature Importance Analysis...")
        plot_feature_importance()
        
        print("\n3. Predictions vs Actual Values...")
        plot_predictions_vs_actual()
        
        print("\n4. Error Distribution Analysis...")
        plot_error_distribution()
        
        print("\n" + "="*60)
        print("ALL VISUALIZATIONS GENERATED!")
        print("="*60)
        print("\nGenerated files:")
        print("  • ml_models/model_performance.png")
        print("  • ml_models/feature_importance.png")
        print("  • ml_models/predictions_vs_actual.png")
        print("  • ml_models/error_distribution.png")
        print("\n")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
