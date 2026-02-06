# 💰 Price Trends Feature (30 Days) - WITH AI RECOMMENDATIONS

## Overview
The **Price Trends** feature analyzes your historical sales data and provides:
1. **Average Unit Price (₹)** trends over the last 30 days
2. **🤖 AI-Powered Profit Recommendations** to increase profitability
3. **📊 Product Performance Analysis** showing top and low performers

## Main Features

### 1. Price Trend Chart
**Y-Axis**: Average Unit Price in Rupees (₹)  
**X-Axis**: Last 30 days (date range)  

Shows how the average selling price per unit has changed day-by-day.

### 2. AI-Powered Recommendations 🤖
**NEW!** Intelligent analysis that provides actionable insights:

#### Recommendation Types:
- ✅ **Success** (Green): Opportunities to capitalize on
- ⚠️ **Warning** (Orange): Issues that need attention
- ℹ️ **Info** (Blue): General insights and suggestions

#### What the AI Analyzes:
1. **Price-Quantity Correlation**: Are customers price-sensitive?
2. **Profit Margins**: Are you making enough profit per sale?
3. **Product Performance**: Which products are most profitable?
4. **Price Trends**: Are prices going up or down?
5. **Optimal Pricing**: What price point generates most profit?
6. **Sales Volume**: Is volume too low?

#### Example Recommendations:
- "Premium Pricing Opportunity - Increase prices by 5-10%"
- "Low Profit Margin - Aim for 25-30% margins"
- "Focus on Top Performers - Stock more of profitable products"
- "Price Optimization - Test pricing around ₹1,350"

### 3. Product Performance Table 📊
Shows your **Top 5 Products** ranked by profit:
- Product name
- Average price
- Total units sold
- Total profit generated
- Profit margin % (color-coded)
  - 🟢 Green (≥25%): Excellent
  - 🟡 Yellow (15-24%): Acceptable
  - 🔴 Red (<15%): Needs attention

### 📈 Summary Cards Explained

1. **Current Avg Price**
   - The average unit price on the most recent day
   - Example: ₹1,250.50

2. **30-Day Price Change**
   - Percentage change from 30 days ago to today
   - Green (+) = prices increased | Red (-) = prices decreased
   - Example: +4.2%

3. **Total Quantity (30d)**
   - Total number of units sold in the last 30 days
   - Example: 4,500 units

4. **Total Profit (30d)**
   - Total net profit earned in the last 30 days
   - Example: ₹1,350,000

## How to Use

1. **Start the ML API server**:
   ```bash
   cd ml_models
   python api.py
   ```

2. **Navigate to Factory page** in your browser

3. **Click "💰 Price Trends (30 Days)"** button in the sidebar

4. **Review the Analysis**:
   - **Summary Cards**: Quick overview of key metrics
   - **AI Recommendations**: Read each recommendation card
   - **Product Performance**: See which products are most profitable
   - **Price Chart**: Visualize 30-day price trends

5. **Take Action**:
   - Prioritize HIGH IMPACT recommendations
   - Address warnings (⚠️) first
   - Implement suggested actions
   - Monitor results weekly

## Real-World Impact

### Example 1: Price Optimization
**Before**: Avg price ₹1,200, Profit ₹30,000/day  
**AI Recommendation**: "Test pricing around ₹1,350"  
**After**: Avg price ₹1,350, Profit ₹38,000/day  
**Result**: +26.7% profit increase! 💰

### Example 2: Focus on Winners
**Before**: Equal focus on all 10 products  
**AI Recommendation**: "Top 3 products generate 70% of profit"  
**After**: Increased top 3 inventory by 50%  
**Result**: +37.5% profit increase! 💰

### Example 3: Margin Improvement
**Before**: 18% profit margin  
**AI Recommendation**: "Aim for 25-30% margins"  
**After**: Increased prices by 8%  
**Result**: 25% margin, +36% profit increase! 💰

### 1. New API Endpoint
**Endpoint**: `GET http://localhost:5000/analysis/price-trends`

**Returns**:
- Daily price trends (last 30 days)
- Summary statistics (current price, price change %, min/max prices)
- Total quantity sold and profit
- Price breakdown by product

### 2. UI Integration
**Location**: `src/app/factory/page.tsx`

**Button Name**: "💰 Price Trends (30 Days)"

**Features**:
- New "💰 Price Trends (30 Days)" button in sidebar (orange/gold gradient)
- 4 summary cards showing:
  - **Current Average Price**: Latest day's avg unit price
  - **30-Day Price Change**: Percentage change with color indicator
  - **Total Quantity Sold**: Sum of all units sold in 30 days
  - **Total Profit**: Sum of all profit in 30 days
- Interactive **Average Unit Price (₹)** trend chart with tooltips showing:
  - Date
  - Average, Min, and Max prices for that day
  - Quantity sold that day
  - Profit earned that day

### 3. Visual Design
- Orange/gold gradient button (#f59e0b to #d97706)
- Positioned directly under ML Forecast button
- Consistent styling with existing ML features
- Color-coded price change (green for positive, red for negative)

## How to Use

1. **Start the ML API server**:
   ```bash
   cd ml_models
   python api.py
   ```

2. **Navigate to Factory page** in your browser

3. **Click "💰 Price Trends (30 Days)"** button in the sidebar

4. **View the analysis**:
   - **Chart**: Shows daily average unit price (₹) over 30 days
   - **Summary cards**: Show current price, price change %, total quantity, and total profit
   - **Hover over chart**: See detailed breakdown for each day

## Technical Details

### Data Source
- Uses `FootWare_Wholesale_Sales_Dataset.csv`
- Aggregates **daily average unit prices** (mean, min, max)
- Calculates **profit margins** per product
- Analyzes last 30 days of historical data
- Ranks products by profitability

### AI Analysis Algorithms

#### 1. Price-Quantity Correlation
```python
correlation = corr(price, quantity)
if correlation < -0.3: "Price Sensitive"
if correlation > 0.3:  "Premium Opportunity"
```

#### 2. Profit Margin Benchmarks
```python
if margin < 20%:  "Low Margin - Needs Improvement"
if margin < 15%:  "Critical - Review Product"
if margin > 35%:  "Excellent - Premium Product"
```

#### 3. Optimal Price Detection
```python
high_profit_days = top_5_days_by_profit
optimal_price = average(high_profit_days.price)
if current_price != optimal_price:
    suggest_price_adjustment()
```

#### 4. Product Performance Ranking
```python
products.sort_by('total_profit', descending=True)
top_performers = products[:3]
low_performers = products.filter(margin < 15%)
```

### API Response Structure
```json
{
  "success": true,
  "analysis": {
    "price_trend": [...],
    "summary": {
      "current_avg_price": 1250.50,
      "price_change_pct": 4.2,
      "avg_profit_margin": 22.5,
      "total_quantity_30d": 4500,
      "total_profit_30d": 1350000
    },
    "by_product": [
      {
        "product": "Running Shoes",
        "avg_price": 1350.00,
        "total_sold": 2000,
        "total_profit": 450000.00,
        "profit_margin": 28.5,
        "revenue": 2700000.00
      }
    ],
    "recommendations": [
      {
        "type": "success",
        "title": "Premium Pricing Opportunity",
        "message": "Customers are buying more at higher prices...",
        "impact": "high",
        "action": "Increase prices gradually"
      }
    ]
  }
}
```

### API Response Structure
```json
{
  "success": true,
  "analysis": {
    "price_trend": [
      {
        "date": "2024-12-01",
        "avg_price": 1250.50,
        "min_price": 1100.00,
        "max_price": 1400.00,
        "quantity": 150,
        "profit": 45000.00
      }
    ],
    "summary": {
      "current_avg_price": 1250.50,
      "price_change_30d": 50.25,
      "price_change_pct": 4.2,
      "avg_price_30d": 1225.00,
      "min_price_30d": 1050.00,
      "max_price_30d": 1450.00,
      "total_quantity_30d": 4500,
      "total_profit_30d": 1350000.00
    },
    "by_product": [
      {
        "product": "Running Shoes",
        "avg_price": 1300.00,
        "total_sold": 2000
      }
    ]
  }
}
```

## Files Modified

1. **ml_models/api.py**
   - Enhanced `/analysis/price-trends` endpoint
   - Added AI recommendation engine
   - Calculates profit margins and correlations
   - Ranks products by performance
   - Generates 7 types of recommendations

2. **src/app/factory/page.tsx**
   - Updated `PriceAnalysisData` interface with recommendations
   - Added recommendations display section
   - Added product performance table
   - Enhanced UI with color-coded insights

3. **src/app/factory/page.module.css**
   - Added `.recommendationsSection` styles
   - Added `.recommendationCard` with type variants
   - Added `.productPerformanceSection` styles
   - Added `.productTable` with margin badges

## Benefits

✅ **AI-Powered Insights**: Automated analysis of pricing and profitability  
✅ **Actionable Recommendations**: Specific actions to increase profit  
✅ **Data-Driven Decisions**: Based on real historical patterns  
✅ **Product Focus**: Know which products to prioritize  
✅ **Risk Detection**: Identify problems before they hurt business  
✅ **Profit Optimization**: Find optimal price points  
✅ **Visual Analytics**: Easy-to-understand charts and tables  
✅ **Impact Prioritization**: Focus on high-impact changes first

## Recommendation Types Generated

1. **Price Sensitivity Detection** - Warns if higher prices reduce sales
2. **Premium Pricing Opportunity** - Suggests price increases when customers aren't price-sensitive
3. **Low Profit Margin Warning** - Alerts when margins are below 20%
4. **Excellent Margin Recognition** - Confirms when margins are strong (>35%)
5. **Top Performer Focus** - Highlights most profitable products
6. **Low Performer Alert** - Identifies products with margins <15%
7. **Price Trend Analysis** - Monitors significant price changes
8. **Volume-Based Suggestions** - Recommends marketing when volume is low
9. **Optimal Price Point** - Suggests best price based on historical profit

## Key Metrics Tracked

| Metric | Purpose | Target |
|--------|---------|--------|
| **Profit Margin** | Profitability per sale | 25-30% |
| **Price-Qty Correlation** | Price sensitivity | Monitor trend |
| **Avg Daily Volume** | Sales velocity | >50 units/day |
| **Price Change %** | Pricing direction | Stable or up |
| **Top 3 Product Share** | Focus efficiency | >60% of profit |

## Best Practices

### 1. Weekly Review
- Check recommendations every week
- Track changes in metrics
- Adjust strategy based on new insights

### 2. Gradual Implementation
- Test price changes in 5-10% increments
- Monitor customer response
- Don't make drastic changes

### 3. Focus on High Impact
- Prioritize HIGH IMPACT recommendations
- Address warnings before opportunities
- Track results of each action

### 4. Product Strategy
- Stock more of top performers
- Review or discontinue low-margin products
- Adjust pricing by product performance

### 5. Data Quality
- Ensure accurate historical data
- Maintain at least 30 days of data
- Update CSV regularly for fresh insights

## Next Steps (Optional Enhancements)

- Add date range selector (7/30/90 days)
- Add product-specific price analysis
- Add price forecasting using ML
- Export price reports to CSV/PDF
- Add price alerts for significant changes
