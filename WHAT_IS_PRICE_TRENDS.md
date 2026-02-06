# 💰 What is "Price Trends (30 Days)"?

## Simple Explanation

The **Price Trends** feature shows you how the **average selling price** of your footwear products has changed over the last 30 days.

## What Does the Chart Show?

### The Line Chart
- **Y-Axis (Vertical)**: Average Unit Price in Rupees (₹)
- **X-Axis (Horizontal)**: Last 30 days (dates)
- **Line**: Shows the daily average price

**Example**: If the line goes from ₹1,200 to ₹1,300, it means your average selling price increased by ₹100 over that period.

## What Are the 4 Cards?

### 1. Current Avg Price
**What it is**: The average price per unit on the most recent day  
**Example**: ₹1,250.50  
**Meaning**: On the latest day, each footwear unit sold for an average of ₹1,250.50

### 2. 30-Day Price Change
**What it is**: How much the price changed from 30 days ago to today  
**Example**: +4.2% (green) or -2.5% (red)  
**Meaning**: 
- **+4.2%** = Prices went UP by 4.2% (good for revenue)
- **-2.5%** = Prices went DOWN by 2.5% (might indicate discounts or competition)

### 3. Total Quantity (30d)
**What it is**: Total number of footwear units sold in 30 days  
**Example**: 4,500 units  
**Meaning**: You sold 4,500 pairs of footwear in the last 30 days

### 4. Total Profit (30d)
**What it is**: Total net profit earned in 30 days  
**Example**: ₹1,350,000  
**Meaning**: You made ₹13.5 lakh profit in the last 30 days

## Why Is This Useful?

### 1. **Pricing Strategy**
- See if your prices are going up or down
- Understand if discounts are affecting your average price
- Compare different time periods

### 2. **Business Performance**
- Track if higher prices = lower sales (or vice versa)
- Identify best pricing periods
- Monitor profit trends

### 3. **Market Insights**
- Understand seasonal price changes
- See which products command higher prices
- Identify pricing opportunities

## Example Scenario

**Situation**: You check the Price Trends and see:
- Current Avg Price: ₹1,300
- 30-Day Change: +8% (green)
- Total Quantity: 3,000 units
- Total Profit: ₹900,000

**What this tells you**:
1. Your prices increased by 8% over the month
2. Despite higher prices, you still sold 3,000 units
3. Higher prices led to ₹900,000 profit
4. **Insight**: Customers are willing to pay more, so your pricing strategy is working!

## What This is NOT

❌ **NOT a Profit Trend**: The chart shows PRICE, not profit  
❌ **NOT a Demand Forecast**: This is historical data, not predictions  
❌ **NOT Individual Product Prices**: This is the AVERAGE across all products  

## Data Source

- **Source**: Historical sales data from `FootWare_Wholesale_Sales_Dataset.csv`
- **Time Period**: Last 30 days of recorded sales
- **Calculation**: Daily average of all unit prices sold that day

## Technical Details

**How Average Price is Calculated**:
```
Daily Avg Price = Sum of (Unit Price × Quantity) / Total Quantity

Example:
Day 1: Sold 10 units at ₹1,000 and 5 units at ₹1,500
Daily Avg = (10×1000 + 5×1500) / 15 = ₹1,167
```

## Quick Reference

| Term | Meaning |
|------|---------|
| **Unit Price** | Price per single footwear item |
| **Average Price** | Mean price across all sales that day |
| **Price Trend** | How prices change over time |
| **30-Day Window** | Last 30 days of historical data |
| **Min/Max Price** | Lowest and highest prices on a given day |

---

**Bottom Line**: This feature helps you understand your pricing patterns and make better pricing decisions based on historical data.
