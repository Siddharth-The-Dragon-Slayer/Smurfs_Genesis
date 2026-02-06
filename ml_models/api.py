"""
Flask API for Footwear Sales Predictions
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
from predict import FootwearSalesPredictor
from predict_timeseries import TimeSeriesDemandPredictor
import traceback

app = Flask(__name__)
CORS(app)

# Initialize predictors
try:
    predictor = FootwearSalesPredictor()
    print("✓ Profit/Demand models loaded successfully")
except Exception as e:
    print(f"Error loading profit/demand models: {e}")
    predictor = None

try:
    ts_predictor = TimeSeriesDemandPredictor()
    print("✓ Time series model loaded successfully")
except Exception as e:
    print(f"Error loading time series model: {e}")
    ts_predictor = None


@app.route('/', methods=['GET'])
def home():
    """Home endpoint with API information"""
    return jsonify({
        'message': 'Footwear Sales Prediction API',
        'version': '1.0',
        'status': 'running',
        'endpoints': {
            'health': 'GET /health',
            'model_info': 'GET /model/info',
            'predict_demand': 'POST /predict/demand',
            'predict_profit': 'POST /predict/profit',
            'predict_all': 'POST /predict/all'
        },
        'documentation': 'See PROJECT_STARTED.md for details'
    })


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'models_loaded': {
            'profit_demand': predictor is not None,
            'time_series': ts_predictor is not None
        }
    })


@app.route('/predict/demand', methods=['POST'])
def predict_demand():
    """Predict quantity sold (demand)"""
    try:
        if not predictor:
            return jsonify({'error': 'Models not loaded'}), 500
        
        data = request.json
        result = predictor.predict_demand(data)
        
        return jsonify({
            'success': True,
            'prediction': result
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'traceback': traceback.format_exc()
        }), 400


@app.route('/predict/profit', methods=['POST'])
def predict_profit():
    """Predict net profit"""
    try:
        if not predictor:
            return jsonify({'error': 'Models not loaded'}), 500
        
        data = request.json
        result = predictor.predict_profit(data)
        
        return jsonify({
            'success': True,
            'prediction': result
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'traceback': traceback.format_exc()
        }), 400


@app.route('/predict/all', methods=['POST'])
def predict_all():
    """Predict both demand and profit"""
    try:
        if not predictor:
            return jsonify({'error': 'Models not loaded'}), 500
        
        data = request.json
        result = predictor.predict_all(data)
        
        return jsonify({
            'success': True,
            'predictions': result
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'traceback': traceback.format_exc()
        }), 400


@app.route('/forecast/next7days', methods=['GET', 'POST'])
def forecast_next_7_days():
    """Forecast next 7 days demand using time series model"""
    try:
        if not ts_predictor:
            return jsonify({'error': 'Time series model not loaded'}), 500
        
        # Get start date from query params or request body
        if request.method == 'POST' and request.json:
            start_date = request.json.get('start_date', '2026-02-07')
        else:
            start_date = request.args.get('start_date', '2026-02-07')
        
        # Get forecast
        result = ts_predictor.get_forecast_dict(start_date)
        
        return jsonify({
            'success': True,
            'forecast': result
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'traceback': traceback.format_exc()
        }), 400


@app.route('/analysis/price-trends', methods=['GET'])
def price_trends_analysis():
    """Get price trends analysis with AI-powered profit recommendations"""
    try:
        import pandas as pd
        import numpy as np
        
        # Load historical data
        df = pd.read_csv('FootWare_Wholesale_Sales_Dataset.csv')
        df.columns = df.columns.str.strip()
        df['Date'] = pd.to_datetime(df['Date'], format='%d-%m-%Y')
        df = df.sort_values('Date')
        
        # Calculate profit margin
        df['Profit_Margin'] = (df['Net Profit (₹)'] / (df['Unit Price (₹)'] * df['Quantity Sold'])) * 100
        
        # Aggregate by date
        daily_prices = df.groupby('Date').agg({
            'Unit Price (₹)': ['mean', 'min', 'max'],
            'Quantity Sold': 'sum',
            'Net Profit (₹)': 'sum',
            'Profit_Margin': 'mean'
        }).reset_index()
        
        daily_prices.columns = ['Date', 'Avg_Price', 'Min_Price', 'Max_Price', 'Total_Quantity', 'Total_Profit', 'Avg_Margin']
        
        # Get last 30 days for trend
        last_30_days = daily_prices.tail(30)
        
        # Calculate trends
        price_trend = []
        for _, row in last_30_days.iterrows():
            price_trend.append({
                'date': row['Date'].strftime('%Y-%m-%d'),
                'avg_price': float(row['Avg_Price']),
                'min_price': float(row['Min_Price']),
                'max_price': float(row['Max_Price']),
                'quantity': int(row['Total_Quantity']),
                'profit': float(row['Total_Profit'])
            })
        
        # Calculate summary statistics
        summary = {
            'current_avg_price': float(last_30_days['Avg_Price'].iloc[-1]),
            'price_change_30d': float(last_30_days['Avg_Price'].iloc[-1] - last_30_days['Avg_Price'].iloc[0]),
            'price_change_pct': float(((last_30_days['Avg_Price'].iloc[-1] - last_30_days['Avg_Price'].iloc[0]) / last_30_days['Avg_Price'].iloc[0]) * 100),
            'avg_price_30d': float(last_30_days['Avg_Price'].mean()),
            'min_price_30d': float(last_30_days['Min_Price'].min()),
            'max_price_30d': float(last_30_days['Max_Price'].max()),
            'total_quantity_30d': int(last_30_days['Total_Quantity'].sum()),
            'total_profit_30d': float(last_30_days['Total_Profit'].sum()),
            'avg_profit_margin': float(last_30_days['Avg_Margin'].mean())
        }
        
        # Price by product category with profit analysis
        product_analysis_df = df.groupby('Product').agg({
            'Unit Price (₹)': 'mean',
            'Quantity Sold': 'sum',
            'Net Profit (₹)': 'sum',
            'Profit_Margin': 'mean'
        }).reset_index()
        
        product_analysis_df['Revenue'] = product_analysis_df['Unit Price (₹)'] * product_analysis_df['Quantity Sold']
        product_analysis_df = product_analysis_df.sort_values('Net Profit (₹)', ascending=False)
        
        product_analysis = []
        for _, row in product_analysis_df.iterrows():
            product_analysis.append({
                'product': row['Product'],
                'avg_price': float(row['Unit Price (₹)']),
                'total_sold': int(row['Quantity Sold']),
                'total_profit': float(row['Net Profit (₹)']),
                'profit_margin': float(row['Profit_Margin']),
                'revenue': float(row['Revenue'])
            })
        
        # AI-POWERED RECOMMENDATIONS
        recommendations = []
        
        # 1. Price-Quantity Correlation Analysis
        price_qty_corr = last_30_days[['Avg_Price', 'Total_Quantity']].corr().iloc[0, 1]
        
        if price_qty_corr < -0.3:
            recommendations.append({
                'type': 'warning',
                'title': 'Price Sensitivity Detected',
                'message': f'Higher prices are reducing sales volume (correlation: {price_qty_corr:.2f}). Consider strategic discounts or bundle offers.',
                'impact': 'high',
                'action': 'Review pricing strategy'
            })
        elif price_qty_corr > 0.3:
            recommendations.append({
                'type': 'success',
                'title': 'Premium Pricing Opportunity',
                'message': f'Customers are buying more at higher prices (correlation: {price_qty_corr:.2f}). You can increase prices by 5-10%.',
                'impact': 'high',
                'action': 'Increase prices gradually'
            })
        
        # 2. Profit Margin Analysis
        if summary['avg_profit_margin'] < 20:
            recommendations.append({
                'type': 'warning',
                'title': 'Low Profit Margin',
                'message': f'Average margin is {summary["avg_profit_margin"]:.1f}%. Aim for 25-30% by reducing costs or increasing prices.',
                'impact': 'high',
                'action': 'Optimize costs or increase prices'
            })
        elif summary['avg_profit_margin'] > 35:
            recommendations.append({
                'type': 'success',
                'title': 'Excellent Profit Margin',
                'message': f'Your {summary["avg_profit_margin"]:.1f}% margin is strong. Maintain quality and consider premium positioning.',
                'impact': 'medium',
                'action': 'Maintain current strategy'
            })
        
        # 3. Best Performing Products
        top_3_products = product_analysis[:3]
        if len(top_3_products) > 0:
            top_product = top_3_products[0]
            recommendations.append({
                'type': 'info',
                'title': 'Focus on Top Performers',
                'message': f'"{top_product["product"]}" generates ₹{top_product["total_profit"]:,.0f} profit. Stock more of your top 3 products.',
                'impact': 'high',
                'action': f'Increase inventory of top products'
            })
        
        # 4. Low Performing Products
        bottom_products = [p for p in product_analysis if p['profit_margin'] < 15]
        if len(bottom_products) > 0:
            recommendations.append({
                'type': 'warning',
                'title': 'Low Margin Products Detected',
                'message': f'{len(bottom_products)} product(s) have margins below 15%. Consider discontinuing or repricing.',
                'impact': 'medium',
                'action': 'Review low-margin products'
            })
        
        # 5. Price Trend Analysis
        if summary['price_change_pct'] < -5:
            recommendations.append({
                'type': 'warning',
                'title': 'Declining Prices',
                'message': f'Prices dropped {abs(summary["price_change_pct"]):.1f}% in 30 days. This may hurt profitability.',
                'impact': 'high',
                'action': 'Stabilize pricing or add value'
            })
        elif summary['price_change_pct'] > 10:
            recommendations.append({
                'type': 'info',
                'title': 'Price Increase Detected',
                'message': f'Prices rose {summary["price_change_pct"]:.1f}%. Monitor if sales volume is affected.',
                'impact': 'medium',
                'action': 'Monitor sales volume closely'
            })
        
        # 6. Volume-Based Recommendation
        avg_daily_quantity = summary['total_quantity_30d'] / 30
        if avg_daily_quantity < 50:
            recommendations.append({
                'type': 'info',
                'title': 'Low Sales Volume',
                'message': f'Selling only {avg_daily_quantity:.0f} units/day. Consider promotions or marketing campaigns.',
                'impact': 'high',
                'action': 'Boost marketing efforts'
            })
        
        # 7. Optimal Price Point Analysis
        high_profit_days = last_30_days.nlargest(5, 'Total_Profit')
        optimal_price = high_profit_days['Avg_Price'].mean()
        current_price = summary['current_avg_price']
        
        if abs(optimal_price - current_price) > 50:
            if optimal_price > current_price:
                recommendations.append({
                    'type': 'success',
                    'title': 'Price Optimization Opportunity',
                    'message': f'Your most profitable days had avg price of ₹{optimal_price:.0f}. Current: ₹{current_price:.0f}. Consider increasing.',
                    'impact': 'high',
                    'action': f'Test pricing around ₹{optimal_price:.0f}'
                })
            else:
                recommendations.append({
                    'type': 'info',
                    'title': 'Price Adjustment Insight',
                    'message': f'Lower prices (₹{optimal_price:.0f}) generated more profit. Current: ₹{current_price:.0f}. Volume may compensate.',
                    'impact': 'medium',
                    'action': f'Test pricing around ₹{optimal_price:.0f}'
                })
        
        # Sort recommendations by impact
        impact_order = {'high': 0, 'medium': 1, 'low': 2}
        recommendations.sort(key=lambda x: impact_order[x['impact']])
        
        return jsonify({
            'success': True,
            'analysis': {
                'price_trend': price_trend,
                'summary': summary,
                'by_product': product_analysis,
                'recommendations': recommendations,
                'data_range': {
                    'start': df['Date'].min().strftime('%Y-%m-%d'),
                    'end': df['Date'].max().strftime('%Y-%m-%d')
                }
            }
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'traceback': traceback.format_exc()
        }), 400


@app.route('/model/info', methods=['GET'])
def model_info():
    """Get model information and metrics"""
    try:
        if not predictor:
            return jsonify({'error': 'Models not loaded'}), 500
        
        return jsonify({
            'success': True,
            'demand_model': {
                'metrics': predictor.demand_metrics,
                'features': predictor.feature_columns_demand,
                'note': 'Demand prediction has limited accuracy due to data characteristics'
            },
            'profit_model': {
                'metrics': predictor.profit_metrics,
                'features': predictor.feature_columns_profit,
                'note': 'Profit prediction is highly accurate (99.96% R²)'
            }
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'traceback': traceback.format_exc()
        }), 500


if __name__ == '__main__':
    print("\n" + "="*60)
    print("FOOTWEAR SALES PREDICTION API")
    print("="*60)
    print("\nEndpoints:")
    print("  GET  /health                - Health check")
    print("  GET  /model/info            - Model information")
    print("  POST /predict/demand        - Predict quantity sold")
    print("  POST /predict/profit        - Predict net profit")
    print("  POST /predict/all           - Predict both")
    print("  GET  /forecast/next7days    - Forecast next 7 days (Time Series)")
    print("  GET  /analysis/price-trends - Price trends analysis")
    print("\nStarting server on http://localhost:5000")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
