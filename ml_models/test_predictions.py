"""
Test script to validate predictions
"""
from predict import FootwearSalesPredictor
import pandas as pd


def test_single_prediction():
    """Test single prediction"""
    print("\n" + "="*70)
    print("TEST 1: SINGLE PREDICTION")
    print("="*70)
    
    predictor = FootwearSalesPredictor()
    
    test_cases = [
        {
            'name': 'Nike Sneakers - High Stock',
            'data': {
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
        },
        {
            'name': 'Bata Sandals - Low Stock',
            'data': {
                'Date': '2024-03-15',
                'Product': 'Sandals',
                'Brand': 'Bata',
                'Size': 8,
                'Unit Price (₹)': 3500,
                'Margin (%)': '30%',
                'Tax (GST % )': '12%',
                'Dealer': 'Dealer_3',
                'Stock Availability': 50,
                'Dealer Location': 'Mumbai'
            }
        },
        {
            'name': 'Adidas Boots - Premium',
            'data': {
                'Date': '2024-03-15',
                'Product': 'Boots',
                'Brand': 'Adidas',
                'Size': 9,
                'Unit Price (₹)': 8000,
                'Margin (%)': '20%',
                'Tax (GST % )': '12%',
                'Dealer': 'Dealer_6',
                'Stock Availability': 80,
                'Dealer Location': 'Pune'
            }
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\nTest Case {i}: {test_case['name']}")
        print("-" * 70)
        
        results = predictor.predict_all(test_case['data'])
        
        print(f"Input:")
        print(f"  Product: {test_case['data']['Product']}")
        print(f"  Brand: {test_case['data']['Brand']}")
        print(f"  Price: ₹{test_case['data']['Unit Price (₹)']}")
        print(f"  Stock: {test_case['data']['Stock Availability']} units")
        print(f"  Location: {test_case['data']['Dealer Location']}")
        
        print(f"\nPredictions:")
        print(f"  Expected Demand: {results['demand_forecast']['predicted_quantity']:.2f} units")
        print(f"  Expected Profit: ₹{results['profit_forecast']['predicted_profit']:.2f}")
        print(f"  Demand Model Accuracy (R²): {results['demand_forecast']['model_r2_score']:.4f}")
        print(f"  Profit Model Accuracy (R²): {results['profit_forecast']['model_r2_score']:.4f}")


def test_batch_prediction():
    """Test batch prediction on sample data"""
    print("\n" + "="*70)
    print("TEST 2: BATCH PREDICTION")
    print("="*70)
    
    predictor = FootwearSalesPredictor()
    
    # Create sample batch data
    batch_data = pd.DataFrame([
        {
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
        },
        {
            'Date': '2024-03-15',
            'Product': 'Flats',
            'Brand': 'Paragon',
            'Size': 7,
            'Unit Price (₹)': 2000,
            'Margin (%)': '40%',
            'Tax (GST % )': '12%',
            'Dealer': 'Dealer_2',
            'Stock Availability': 200,
            'Dealer Location': 'Delhi'
        },
        {
            'Date': '2024-03-15',
            'Product': 'Boots',
            'Brand': 'Puma',
            'Size': 9,
            'Unit Price (₹)': 7000,
            'Margin (%)': '20%',
            'Tax (GST % )': '12%',
            'Dealer': 'Dealer_5',
            'Stock Availability': 100,
            'Dealer Location': 'Bangalore'
        }
    ])
    
    # Save to temp file
    batch_data.to_csv('ml_models/test_batch_input.csv', index=False)
    
    # Make predictions
    results = predictor.batch_predict(
        'ml_models/test_batch_input.csv',
        'ml_models/test_batch_output.csv'
    )
    
    print(f"\nProcessed {len(results)} records")
    print("\nSample Results:")
    print(results[['Product', 'Brand', 'Unit Price (₹)', 
                   'Predicted_Quantity', 'Predicted_Profit']].to_string(index=False))
    
    print(f"\n✓ Full results saved to: ml_models/test_batch_output.csv")


def test_model_metrics():
    """Display model performance metrics"""
    print("\n" + "="*70)
    print("TEST 3: MODEL PERFORMANCE METRICS")
    print("="*70)
    
    predictor = FootwearSalesPredictor()
    
    print("\nDemand Forecasting Model:")
    print("-" * 70)
    for key, value in predictor.demand_metrics.items():
        print(f"  {key}: {value:.4f}")
    
    print("\nProfit Prediction Model:")
    print("-" * 70)
    for key, value in predictor.profit_metrics.items():
        print(f"  {key}: {value:.4f}")
    
    print("\nFeatures Used:")
    print("-" * 70)
    for i, feature in enumerate(predictor.feature_columns, 1):
        print(f"  {i}. {feature}")


if __name__ == "__main__":
    print("\n" + "="*70)
    print("FOOTWEAR SALES ML MODEL - TEST SUITE")
    print("="*70)
    
    try:
        test_single_prediction()
        test_batch_prediction()
        test_model_metrics()
        
        print("\n" + "="*70)
        print("ALL TESTS COMPLETED SUCCESSFULLY!")
        print("="*70 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error during testing: {e}")
        import traceback
        traceback.print_exc()
