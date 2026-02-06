"""
Setup verification script
Checks if all dependencies and files are ready
"""
import sys
import os

def check_dependencies():
    """Check if all required packages are installed"""
    print("\n" + "="*60)
    print("CHECKING DEPENDENCIES")
    print("="*60)
    
    required_packages = [
        'pandas',
        'numpy',
        'sklearn',
        'joblib',
        'matplotlib',
        'seaborn',
        'flask',
        'flask_cors'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✓ {package:20s} - Installed")
        except ImportError:
            print(f"✗ {package:20s} - Missing")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠ Missing packages: {', '.join(missing_packages)}")
        print("\nInstall with: pip install -r requirements.txt")
        return False
    else:
        print("\n✓ All dependencies installed!")
        return True


def check_dataset():
    """Check if dataset exists"""
    print("\n" + "="*60)
    print("CHECKING DATASET")
    print("="*60)
    
    dataset_path = '../FootWare_Wholesale_Sales_Dataset.csv'
    
    if os.path.exists(dataset_path):
        import pandas as pd
        df = pd.read_csv(dataset_path)
        print(f"✓ Dataset found: {dataset_path}")
        print(f"  Records: {len(df)}")
        print(f"  Columns: {len(df.columns)}")
        return True
    else:
        print(f"✗ Dataset not found: {dataset_path}")
        print("\nPlease ensure FootWare_Wholesale_Sales_Dataset.csv is in the root directory")
        return False


def check_models():
    """Check if models are trained"""
    print("\n" + "="*60)
    print("CHECKING TRAINED MODELS")
    print("="*60)
    
    model_files = [
        'demand_model.joblib',
        'profit_model.joblib',
        'scaler.joblib',
        'encoders.json',
        'feature_columns.json',
        'demand_metrics.json',
        'profit_metrics.json'
    ]
    
    all_exist = True
    
    for model_file in model_files:
        if os.path.exists(model_file):
            print(f"✓ {model_file:30s} - Found")
        else:
            print(f"✗ {model_file:30s} - Not found")
            all_exist = False
    
    if not all_exist:
        print("\n⚠ Models not trained yet")
        print("\nTrain models with: python train_models.py")
        return False
    else:
        print("\n✓ All models trained!")
        return True


def check_python_version():
    """Check Python version"""
    print("\n" + "="*60)
    print("CHECKING PYTHON VERSION")
    print("="*60)
    
    version = sys.version_info
    print(f"Python Version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major >= 3 and version.minor >= 8:
        print("✓ Python version is compatible")
        return True
    else:
        print("✗ Python 3.8+ required")
        return False


def run_quick_test():
    """Run a quick functionality test"""
    print("\n" + "="*60)
    print("RUNNING QUICK TEST")
    print("="*60)
    
    try:
        from predict import FootwearSalesPredictor
        
        predictor = FootwearSalesPredictor()
        
        test_data = {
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
        
        result = predictor.predict_all(test_data)
        
        print("✓ Prediction successful!")
        print(f"\n  Sample Prediction:")
        print(f"    Demand: {result['demand_forecast']['predicted_quantity']:.2f} units")
        print(f"    Profit: ₹{result['profit_forecast']['predicted_profit']:.2f}")
        
        return True
        
    except Exception as e:
        print(f"✗ Test failed: {e}")
        return False


def main():
    """Main setup check"""
    print("\n" + "="*60)
    print("ML MODELS SETUP VERIFICATION")
    print("="*60)
    
    checks = []
    
    # Run all checks
    checks.append(("Python Version", check_python_version()))
    checks.append(("Dependencies", check_dependencies()))
    checks.append(("Dataset", check_dataset()))
    checks.append(("Trained Models", check_models()))
    
    # If models exist, run quick test
    if checks[-1][1]:
        checks.append(("Functionality Test", run_quick_test()))
    
    # Summary
    print("\n" + "="*60)
    print("SETUP SUMMARY")
    print("="*60)
    
    for check_name, result in checks:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{check_name:20s}: {status}")
    
    all_passed = all(result for _, result in checks)
    
    print("\n" + "="*60)
    
    if all_passed:
        print("✓ ALL CHECKS PASSED!")
        print("="*60)
        print("\nYou're ready to use the ML models!")
        print("\nNext steps:")
        print("  1. python predict.py          - Make predictions")
        print("  2. python test_predictions.py - Run test suite")
        print("  3. python visualize_results.py - Generate charts")
        print("  4. python api.py              - Start API server")
    else:
        print("⚠ SOME CHECKS FAILED")
        print("="*60)
        print("\nPlease fix the issues above before proceeding.")
        
        if not checks[1][1]:  # Dependencies
            print("\n→ Install dependencies: pip install -r requirements.txt")
        
        if not checks[3][1]:  # Models
            print("\n→ Train models: python train_models.py")
    
    print("\n")
    
    return all_passed


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
