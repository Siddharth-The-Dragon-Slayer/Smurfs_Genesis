"""
Diagnostic script to understand why models are not fitting well
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from data_preprocessing import FootwearDataPreprocessor

# Load and preprocess data
preprocessor = FootwearDataPreprocessor()
df = preprocessor.load_data('FootWare_Wholesale_Sales_Dataset.csv')

print("="*70)
print("DATA ANALYSIS - Understanding Model Performance Issues")
print("="*70)

# 1. Target Variable Analysis
print("\n1. TARGET VARIABLE: Quantity Sold")
print("-"*70)
print(f"Mean: {df['Quantity Sold'].mean():.2f}")
print(f"Median: {df['Quantity Sold'].median():.2f}")
print(f"Std Dev: {df['Quantity Sold'].std():.2f}")
print(f"Min: {df['Quantity Sold'].min():.2f}")
print(f"Max: {df['Quantity Sold'].max():.2f}")
print(f"\nVariance: {df['Quantity Sold'].var():.2f}")
print(f"Coefficient of Variation: {(df['Quantity Sold'].std() / df['Quantity Sold'].mean()):.2f}")

print("\nDistribution:")
print(df['Quantity Sold'].describe())

# 2. Check for patterns
print("\n2. CHECKING FOR PATTERNS")
print("-"*70)

# By Product
print("\nQuantity Sold by Product:")
product_stats = df.groupby('Product')['Quantity Sold'].agg(['mean', 'std', 'count'])
print(product_stats)

# By Brand
print("\nQuantity Sold by Brand:")
brand_stats = df.groupby('Brand')['Quantity Sold'].agg(['mean', 'std', 'count'])
print(brand_stats)

# By Location
print("\nQuantity Sold by Location:")
location_stats = df.groupby('Dealer Location')['Quantity Sold'].agg(['mean', 'std', 'count'])
print(location_stats)

# 3. Correlation Analysis
print("\n3. CORRELATION ANALYSIS")
print("-"*70)

# Encode categorical variables
df_encoded = preprocessor.encode_categorical_features(df, fit=True)
df_encoded = preprocessor.create_features(df_encoded)

# Select numeric columns
numeric_cols = ['Quantity Sold', 'Unit Price (₹)', 'Margin', 'Tax_Rate', 
                'Stock Availability', 'Size', 'Year', 'Month', 'Day', 
                'Product_Encoded', 'Brand_Encoded', 'Dealer Location_Encoded']

correlation_with_target = df_encoded[numeric_cols].corr()['Quantity Sold'].sort_values(ascending=False)
print("\nCorrelation with Quantity Sold:")
print(correlation_with_target)

# 4. Check for randomness
print("\n4. RANDOMNESS CHECK")
print("-"*70)

# Check if quantity sold is truly random or has patterns
from scipy import stats

# Test if quantity follows a specific distribution
print("\nTesting if Quantity Sold follows normal distribution:")
statistic, p_value = stats.normaltest(df['Quantity Sold'])
print(f"P-value: {p_value:.6f}")
if p_value < 0.05:
    print("❌ NOT normally distributed (p < 0.05)")
else:
    print("✓ Appears normally distributed")

# 5. Feature Importance Check
print("\n5. POTENTIAL ISSUES")
print("-"*70)

# Check variance in target
target_variance = df['Quantity Sold'].var()
if target_variance < 100:
    print(f"⚠️  LOW VARIANCE in target variable: {target_variance:.2f}")
    print("   This makes prediction difficult!")

# Check if target is mostly constant
unique_values = df['Quantity Sold'].nunique()
print(f"\nUnique values in Quantity Sold: {unique_values}")
print(f"Total records: {len(df)}")
print(f"Uniqueness ratio: {unique_values/len(df):.2%}")

# Check most common values
print("\nMost common Quantity Sold values:")
print(df['Quantity Sold'].value_counts().head(10))

# 6. Data Quality Issues
print("\n6. DATA QUALITY CHECK")
print("-"*70)

# Check for missing values
print("\nMissing values:")
print(df.isnull().sum()[df.isnull().sum() > 0])

# Check for duplicates
duplicates = df.duplicated().sum()
print(f"\nDuplicate rows: {duplicates}")

# 7. Baseline Prediction
print("\n7. BASELINE COMPARISON")
print("-"*70)

# What if we just predict the mean?
mean_quantity = df['Quantity Sold'].mean()
baseline_predictions = np.full(len(df), mean_quantity)
baseline_mse = np.mean((df['Quantity Sold'] - baseline_predictions) ** 2)
baseline_mae = np.mean(np.abs(df['Quantity Sold'] - baseline_predictions))

print(f"If we always predict the mean ({mean_quantity:.2f}):")
print(f"  MSE: {baseline_mse:.2f}")
print(f"  MAE: {baseline_mae:.2f}")
print(f"  RMSE: {np.sqrt(baseline_mse):.2f}")

# Calculate R² for baseline (should be 0)
ss_total = np.sum((df['Quantity Sold'] - mean_quantity) ** 2)
ss_residual = np.sum((df['Quantity Sold'] - baseline_predictions) ** 2)
baseline_r2 = 1 - (ss_residual / ss_total)
print(f"  R²: {baseline_r2:.4f}")

print("\n" + "="*70)
print("DIAGNOSIS SUMMARY")
print("="*70)

# Provide diagnosis
issues = []

if target_variance < 100:
    issues.append("LOW VARIANCE: Target variable has low variance, making it hard to predict")

if correlation_with_target.abs().max() < 0.3:
    issues.append("WEAK CORRELATIONS: No strong correlations between features and target")

if unique_values / len(df) < 0.5:
    issues.append("LIMITED UNIQUE VALUES: Target has limited unique values")

if len(issues) > 0:
    print("\n⚠️  IDENTIFIED ISSUES:")
    for i, issue in enumerate(issues, 1):
        print(f"{i}. {issue}")
else:
    print("\n✓ No obvious data quality issues found")

print("\n" + "="*70)
print("RECOMMENDATIONS")
print("="*70)

print("\n1. The negative R² scores indicate the model performs WORSE than just")
print("   predicting the mean value.")
print("\n2. Possible reasons:")
print("   • Quantity Sold might be truly random (not predictable from features)")
print("   • Features don't have strong relationship with target")
print("   • Data might need different features or transformations")
print("\n3. Next steps:")
print("   • Check if business logic suggests quantity should be predictable")
print("   • Consider adding more relevant features (seasonality, promotions, etc.)")
print("   • Try feature engineering (interactions, polynomials)")
print("   • Check if there's data leakage or incorrect preprocessing")

print("\n")
