"""
Data Preprocessing Module for Footwear Sales ML Models
"""
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler
from datetime import datetime
import json


class FootwearDataPreprocessor:
    """Handles all data preprocessing for footwear sales dataset"""
    
    def __init__(self):
        self.label_encoders = {}
        self.scaler_demand = StandardScaler()
        self.scaler_profit = StandardScaler()
        self.feature_columns_demand = []
        self.feature_columns_profit = []
        
    def load_data(self, filepath):
        """Load and perform initial data cleaning"""
        df = pd.read_csv(filepath)
        
        # Clean column names
        df.columns = df.columns.str.strip()
        
        # Parse date
        df['Date'] = pd.to_datetime(df['Date'], format='%d-%m-%Y')
        
        # Extract date features
        df['Year'] = df['Date'].dt.year
        df['Month'] = df['Date'].dt.month
        df['Day'] = df['Date'].dt.day
        df['DayOfWeek'] = df['Date'].dt.dayofweek
        df['Quarter'] = df['Date'].dt.quarter
        
        # Clean percentage columns
        if 'Margin (%)' in df.columns:
            df['Margin'] = df['Margin (%)'].str.rstrip('%').astype(float)
        
        if 'Tax (GST % )' in df.columns:
            df['Tax_Rate'] = df['Tax (GST % )'].str.rstrip('%').astype(float)
        
        # Clean numeric columns
        numeric_cols = ['Unit Price (₹)', 'Profit (₹)', 'Net Profit (₹)', 
                       'Total Revenue (₹)', 'Tax Amount (₹)', 'Net Tax (₹)',
                       'Quantity Sold', 'Stock Availability', 'Size']
        
        for col in numeric_cols:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce')
        
        # Handle missing values
        df = df.fillna(df.median(numeric_only=True))
        
        return df
    
    def encode_categorical_features(self, df, fit=True):
        """Encode categorical variables"""
        categorical_cols = ['Product', 'Brand', 'Dealer', 'Dealer Location']
        
        df_encoded = df.copy()
        
        for col in categorical_cols:
            if col in df.columns:
                if fit:
                    self.label_encoders[col] = LabelEncoder()
                    df_encoded[f'{col}_Encoded'] = self.label_encoders[col].fit_transform(df[col].astype(str))
                else:
                    df_encoded[f'{col}_Encoded'] = self.label_encoders[col].transform(df[col].astype(str))
        
        return df_encoded
    
    def create_features(self, df):
        """Create additional engineered features"""
        df_features = df.copy()
        
        # Price-based features
        if 'Unit Price (₹)' in df.columns and 'Quantity Sold' in df.columns:
            df_features['Revenue_Per_Unit'] = df['Unit Price (₹)']
            df_features['Total_Transaction_Value'] = df['Unit Price (₹)'] * df['Quantity Sold']
            
            # Price categories
            df_features['Price_Category'] = pd.cut(df['Unit Price (₹)'], 
                                                    bins=[0, 2000, 5000, 8000, 15000],
                                                    labels=[0, 1, 2, 3]).astype(float)
        
        # Profit margin features - convert to numeric first
        if 'Margin' in df.columns:
            margin_bins = [0, 15, 25, 35, 100]
            margin_labels = [0, 1, 2, 3]
            df_features['Margin_Category'] = pd.cut(df['Margin'], 
                                                     bins=margin_bins,
                                                     labels=margin_labels).astype(float)
        
        # Stock features
        if 'Stock Availability' in df.columns:
            stock_bins = [0, 50, 100, 150, 1000]
            stock_labels = [0, 1, 2, 3]
            df_features['Stock_Level'] = pd.cut(df['Stock Availability'],
                                                bins=stock_bins,
                                                labels=stock_labels).astype(float)
        
        # Size popularity (common sizes get higher score)
        if 'Size' in df.columns and 'Quantity Sold' in df.columns:
            size_popularity = df.groupby('Size')['Quantity Sold'].mean()
            df_features['Size_Popularity'] = df['Size'].map(size_popularity)
        
        # Interaction features for profit prediction
        if 'Unit Price (₹)' in df.columns and 'Margin' in df.columns:
            df_features['Price_Margin_Interaction'] = df['Unit Price (₹)'] * df['Margin']
        
        if 'Quantity Sold' in df.columns and 'Unit Price (₹)' in df.columns:
            df_features['Quantity_Price_Interaction'] = df['Quantity Sold'] * df['Unit Price (₹)']
        
        return df_features
    
    def prepare_features_for_model(self, df, target_col, fit=True):
        """Prepare final feature set for modeling"""
        # Define feature columns based on target
        if target_col == 'Quantity Sold':
            # For demand prediction - use basic features only
            feature_cols = [
                'Year', 'Month', 'Day', 'DayOfWeek', 'Quarter',
                'Product_Encoded', 'Brand_Encoded', 'Dealer_Encoded', 
                'Dealer Location_Encoded', 'Size', 'Margin', 'Tax_Rate',
                'Stock Availability', 'Unit Price (₹)'
            ]
            scaler = self.scaler_demand
        else:
            # For profit prediction - use all features including interactions
            feature_cols = [
                'Year', 'Month', 'Day', 'DayOfWeek', 'Quarter',
                'Product_Encoded', 'Brand_Encoded', 'Dealer_Encoded', 
                'Dealer Location_Encoded', 'Size', 'Margin', 'Tax_Rate',
                'Stock Availability', 'Unit Price (₹)', 'Quantity Sold'
            ]
            
            # Add interaction features for profit
            if 'Price_Margin_Interaction' in df.columns:
                feature_cols.append('Price_Margin_Interaction')
            if 'Quantity_Price_Interaction' in df.columns:
                feature_cols.append('Quantity_Price_Interaction')
            if 'Price_Category' in df.columns:
                feature_cols.append('Price_Category')
            
            scaler = self.scaler_profit
        
        # Add engineered features if they exist
        if 'Size_Popularity' in df.columns:
            feature_cols.append('Size_Popularity')
        if 'Margin_Category' in df.columns:
            feature_cols.append('Margin_Category')
        if 'Stock_Level' in df.columns:
            feature_cols.append('Stock_Level')
        
        # Filter only existing columns
        feature_cols = [col for col in feature_cols if col in df.columns]
        
        X = df[feature_cols].copy()
        y = df[target_col].copy() if target_col in df.columns else None
        
        # Convert categorical columns to numeric
        for col in X.columns:
            if X[col].dtype.name == 'category':
                X[col] = X[col].astype(float)
        
        # Handle any remaining NaN values - only for numeric columns
        numeric_cols = X.select_dtypes(include=[np.number]).columns
        X[numeric_cols] = X[numeric_cols].fillna(X[numeric_cols].median())
        
        # Scale features
        if fit:
            X_scaled = scaler.fit_transform(X)
            if target_col == 'Quantity Sold':
                self.feature_columns_demand = feature_cols
            else:
                self.feature_columns_profit = feature_cols
        else:
            X_scaled = scaler.transform(X)
        
        X_scaled = pd.DataFrame(X_scaled, columns=feature_cols, index=X.index)
        
        return X_scaled, y
    
    def save_encoders(self, filepath='ml_models/encoders.json'):
        """Save label encoders for later use"""
        encoders_dict = {}
        for name, encoder in self.label_encoders.items():
            encoders_dict[name] = {
                'classes': encoder.classes_.tolist()
            }
        
        with open(filepath, 'w') as f:
            json.dump(encoders_dict, f, indent=2)
    
    def load_encoders(self, filepath='ml_models/encoders.json'):
        """Load saved label encoders"""
        with open(filepath, 'r') as f:
            encoders_dict = json.load(f)
        
        for name, encoder_data in encoders_dict.items():
            encoder = LabelEncoder()
            encoder.classes_ = np.array(encoder_data['classes'])
            self.label_encoders[name] = encoder
