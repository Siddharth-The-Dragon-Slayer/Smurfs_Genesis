"""
Command-line interface for Footwear Sales ML Models
"""
import sys
from predict import FootwearSalesPredictor


def print_banner():
    """Print welcome banner"""
    print("\n" + "="*70)
    print("🤖 FOOTWEAR SALES PREDICTION CLI")
    print("="*70 + "\n")


def get_input(prompt, default=None):
    """Get user input with optional default"""
    if default:
        user_input = input(f"{prompt} [{default}]: ").strip()
        return user_input if user_input else default
    return input(f"{prompt}: ").strip()


def interactive_prediction():
    """Interactive prediction mode"""
    print_banner()
    print("Enter product details for prediction:\n")
    
    # Collect input
    data = {}
    
    print("📅 Date Information (optional, press Enter to use today)")
    data['Date'] = get_input("Date (DD-MM-YYYY)", "")
    
    print("\n📦 Product Information")
    data['Product'] = get_input("Product (Sneakers/Boots/Sandals/Flats)", "Sneakers")
    data['Brand'] = get_input("Brand (Nike/Adidas/Puma/Bata/etc)", "Nike")
    data['Size'] = int(get_input("Size", "10"))
    
    print("\n💰 Pricing Information")
    data['Unit Price (₹)'] = float(get_input("Unit Price (₹)", "6000"))
    data['Margin (%)'] = get_input("Margin (%)", "15%")
    data['Tax (GST % )'] = get_input("Tax (GST %)", "12%")
    
    print("\n📍 Business Information")
    data['Dealer'] = get_input("Dealer (Dealer_1/Dealer_2/etc)", "Dealer_1")
    data['Stock Availability'] = int(get_input("Stock Availability", "150"))
    data['Dealer Location'] = get_input("Location (Delhi/Mumbai/Pune/etc)", "Delhi")
    
    # Make prediction
    print("\n" + "-"*70)
    print("🔮 Making Prediction...")
    print("-"*70)
    
    try:
        predictor = FootwearSalesPredictor()
        result = predictor.predict_all(data)
        
        print("\n✅ PREDICTION RESULTS")
        print("="*70)
        
        print("\n📊 Demand Forecast:")
        print(f"  Expected Sales: {result['demand_forecast']['predicted_quantity']:.2f} units")
        print(f"  Model Accuracy (R²): {result['demand_forecast']['model_r2_score']:.4f}")
        print(f"  Average Error (MAE): ±{result['demand_forecast']['model_mae']:.2f} units")
        
        print("\n💵 Profit Forecast:")
        print(f"  Expected Profit: ₹{result['profit_forecast']['predicted_profit']:.2f}")
        print(f"  Model Accuracy (R²): {result['profit_forecast']['model_r2_score']:.4f}")
        print(f"  Average Error (MAE): ±₹{result['profit_forecast']['model_mae']:.2f}")
        
        print("\n📈 Business Insights:")
        profit_per_unit = result['profit_forecast']['predicted_profit'] / result['demand_forecast']['predicted_quantity']
        print(f"  Profit per Unit: ₹{profit_per_unit:.2f}")
        
        stock_utilization = (result['demand_forecast']['predicted_quantity'] / data['Stock Availability']) * 100
        print(f"  Stock Utilization: {stock_utilization:.1f}%")
        
        if stock_utilization > 80:
            print("  ⚠️  Warning: High demand relative to stock!")
        elif stock_utilization < 30:
            print("  ℹ️  Info: Consider reducing stock levels")
        else:
            print("  ✅ Stock levels appear optimal")
        
        print("\n" + "="*70 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nPlease ensure:")
        print("  1. Models are trained (run: python train_models.py)")
        print("  2. Input values match training data categories")
        print("  3. All required fields are provided\n")


def quick_prediction():
    """Quick prediction with default values"""
    print_banner()
    print("Quick Prediction with Sample Data\n")
    
    sample_data = {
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
    
    print("Sample Input:")
    for key, value in sample_data.items():
        print(f"  {key}: {value}")
    
    print("\n" + "-"*70)
    print("Making Prediction...")
    print("-"*70)
    
    try:
        predictor = FootwearSalesPredictor()
        result = predictor.predict_all(sample_data)
        
        print("\n✅ RESULTS")
        print("="*70)
        print(f"\nExpected Sales: {result['demand_forecast']['predicted_quantity']:.2f} units")
        print(f"Expected Profit: ₹{result['profit_forecast']['predicted_profit']:.2f}")
        print("\n" + "="*70 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error: {e}\n")


def compare_scenarios():
    """Compare multiple scenarios"""
    print_banner()
    print("Scenario Comparison Tool\n")
    
    base_data = {
        'Product': 'Sneakers',
        'Brand': 'Nike',
        'Size': 10,
        'Margin (%)': '15%',
        'Tax (GST % )': '12%',
        'Dealer': 'Dealer_1',
        'Stock Availability': 150,
        'Dealer Location': 'Delhi'
    }
    
    scenarios = [
        {'name': 'Low Price', 'Unit Price (₹)': 4500},
        {'name': 'Medium Price', 'Unit Price (₹)': 6000},
        {'name': 'High Price', 'Unit Price (₹)': 7500}
    ]
    
    print("Comparing pricing strategies:\n")
    
    try:
        predictor = FootwearSalesPredictor()
        
        print(f"{'Scenario':<15} {'Price':>10} {'Demand':>10} {'Profit':>15} {'Profit/Unit':>12}")
        print("-"*70)
        
        for scenario in scenarios:
            data = base_data.copy()
            data.update(scenario)
            
            result = predictor.predict_all(data)
            demand = result['demand_forecast']['predicted_quantity']
            profit = result['profit_forecast']['predicted_profit']
            profit_per_unit = profit / demand if demand > 0 else 0
            
            print(f"{scenario['name']:<15} ₹{scenario['Unit Price (₹)']:>8.0f} {demand:>9.1f} ₹{profit:>13.2f} ₹{profit_per_unit:>10.2f}")
        
        print("\n" + "="*70 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error: {e}\n")


def show_menu():
    """Show main menu"""
    print_banner()
    print("Select an option:\n")
    print("  1. Interactive Prediction (enter your data)")
    print("  2. Quick Prediction (use sample data)")
    print("  3. Compare Scenarios (pricing comparison)")
    print("  4. Exit")
    print()


def main():
    """Main CLI function"""
    if len(sys.argv) > 1:
        mode = sys.argv[1].lower()
        
        if mode == 'quick':
            quick_prediction()
        elif mode == 'compare':
            compare_scenarios()
        elif mode == 'interactive':
            interactive_prediction()
        else:
            print(f"Unknown mode: {mode}")
            print("\nUsage:")
            print("  python cli.py              - Show menu")
            print("  python cli.py interactive  - Interactive mode")
            print("  python cli.py quick        - Quick prediction")
            print("  python cli.py compare      - Compare scenarios")
    else:
        while True:
            show_menu()
            choice = input("Enter choice (1-4): ").strip()
            
            if choice == '1':
                interactive_prediction()
                input("\nPress Enter to continue...")
            elif choice == '2':
                quick_prediction()
                input("\nPress Enter to continue...")
            elif choice == '3':
                compare_scenarios()
                input("\nPress Enter to continue...")
            elif choice == '4':
                print("\n👋 Goodbye!\n")
                break
            else:
                print("\n❌ Invalid choice. Please enter 1-4.\n")
                input("Press Enter to continue...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")
        sys.exit(1)
