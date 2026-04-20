# 🔄 ML Workflow Diagram

## Complete Pipeline Overview

```
┌─────────────────────────────────────────────────────────────────────┐
│                     FOOTWEAR SALES ML PIPELINE                      │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│ PHASE 1: DATA PREPARATION                                          │
└─────────────────────────────────────────────────────────────────────┘

    FootWare_Wholesale_Sales_Dataset.csv (3,055 records)
                        │
                        ▼
    ┌───────────────────────────────────────┐
    │   Load & Clean Data                   │
    │   • Parse dates                       │
    │   • Clean percentages                 │
    │   • Handle missing values             │
    └───────────────────────────────────────┘
                        │
                        ▼
    ┌───────────────────────────────────────┐
    │   Feature Engineering                 │
    │   • Extract: Year, Month, Quarter     │
    │   • Encode: Brand, Product, Location  │
    │   • Create: Size Popularity           │
    │   • Create: Margin Categories         │
    └───────────────────────────────────────┘
                        │
                        ▼
    ┌───────────────────────────────────────┐
    │   Feature Scaling                     │
    │   • StandardScaler normalization      │
    │   • Save scaler for predictions       │
    └───────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│ PHASE 2: MODEL TRAINING                                            │
└─────────────────────────────────────────────────────────────────────┘

    ┌───────────────────────────────────────┐
    │   Split Data (80/20)                  │
    │   • Training Set: 2,444 records       │
    │   • Test Set: 611 records             │
    └───────────────────────────────────────┘
                        │
            ┌───────────┴───────────┐
            ▼                       ▼
    ┌──────────────┐        ┌──────────────┐
    │ DEMAND MODEL │        │ PROFIT MODEL │
    └──────────────┘        └──────────────┘
            │                       │
            ▼                       ▼
    Train 3 Algorithms      Train 3 Algorithms
    ├─ Random Forest        ├─ Random Forest
    ├─ Gradient Boost       ├─ Gradient Boost
    └─ Ridge Regression     └─ Ridge Regression
            │                       │
            ▼                       ▼
    Evaluate & Compare      Evaluate & Compare
    • R² Score              • R² Score
    • RMSE                  • RMSE
    • MAE                   • MAE
            │                       │
            ▼                       ▼
    Select Best Model       Select Best Model
    (Highest R² Score)      (Highest R² Score)
            │                       │
            └───────────┬───────────┘
                        ▼
    ┌───────────────────────────────────────┐
    │   Save Models & Artifacts             │
    │   • demand_model.joblib               │
    │   • profit_model.joblib               │
    │   • scaler.joblib                     │
    │   • encoders.json                     │
    │   • feature_columns.json              │
    │   • metrics.json                      │
    └───────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│ PHASE 3: PREDICTION                                                │
└─────────────────────────────────────────────────────────────────────┘

    New Input Data
    {
      Product: "Sneakers",
      Brand: "Nike",
      Size: 10,
      Price: 6000,
      ...
    }
            │
            ▼
    ┌───────────────────────────────────────┐
    │   Load Saved Models                   │
    │   • demand_model.joblib               │
    │   • profit_model.joblib               │
    │   • scaler.joblib                     │
    │   • encoders.json                     │
    └───────────────────────────────────────┘
            │
            ▼
    ┌───────────────────────────────────────┐
    │   Preprocess Input                    │
    │   • Extract date features             │
    │   • Encode categories                 │
    │   • Create engineered features        │
    │   • Scale features                    │
    └───────────────────────────────────────┘
            │
            ▼
    ┌───────────────────────────────────────┐
    │   Make Predictions                    │
    │   • Demand Model → Quantity           │
    │   • Profit Model → Net Profit         │
    └───────────────────────────────────────┘
            │
            ▼
    Prediction Results
    {
      demand: 28 units,
      profit: ₹24,350.50,
      confidence: 87%
    }

┌─────────────────────────────────────────────────────────────────────┐
│ DEPLOYMENT OPTIONS                                                  │
└─────────────────────────────────────────────────────────────────────┘

    ┌──────────────┐    ┌──────────────┐    ┌──────────────┐
    │ Python API   │    │ REST API     │    │ Batch Process│
    │              │    │              │    │              │
    │ Direct       │    │ Flask Server │    │ CSV Input/   │
    │ Integration  │    │ Port 5000    │    │ Output       │
    └──────────────┘    └──────────────┘    └──────────────┘
```

---

## Feature Flow

```
┌─────────────────────────────────────────────────────────────────────┐
│ INPUT FEATURES → PROCESSING → MODEL FEATURES                       │
└─────────────────────────────────────────────────────────────────────┘

Date (01-01-2023)
    └─→ Year (2023)
    └─→ Month (1)
    └─→ Day (1)
    └─→ DayOfWeek (6)
    └─→ Quarter (1)

Product (Sneakers)
    └─→ Product_Encoded (3)

Brand (Nike)
    └─→ Brand_Encoded (2)

Size (10)
    └─→ Size (10)
    └─→ Size_Popularity (calculated)

Unit Price (₹6000)
    └─→ Unit Price (6000)

Margin (15%)
    └─→ Margin (15)
    └─→ Margin_Category (1)

Stock Availability (150)
    └─→ Stock Availability (150)
    └─→ Stock_Level (2)

Dealer (Dealer_1)
    └─→ Dealer_Encoded (0)

Location (Delhi)
    └─→ Dealer Location_Encoded (1)

Tax (12%)
    └─→ Tax_Rate (12)

                    ↓
        [All features scaled 0-1]
                    ↓
            [Model Prediction]
```

---

## API Request Flow

```
┌─────────────────────────────────────────────────────────────────────┐
│ REST API REQUEST FLOW                                              │
└─────────────────────────────────────────────────────────────────────┘

Client Application
        │
        │ POST /predict/all
        │ {Product: "Sneakers", Brand: "Nike", ...}
        ▼
┌──────────────────┐
│  Flask Server    │
│  (Port 5000)     │
└──────────────────┘
        │
        │ Validate Request
        ▼
┌──────────────────┐
│  Predictor       │
│  Module          │
└──────────────────┘
        │
        ├─→ Preprocess Input
        │
        ├─→ Demand Model → Predict Quantity
        │
        └─→ Profit Model → Predict Profit
        │
        ▼
┌──────────────────┐
│  JSON Response   │
│  {               │
│    demand: 28,   │
│    profit: 24350 │
│  }               │
└──────────────────┘
        │
        ▼
Client Application
```

---

## Training vs Prediction

```
┌─────────────────────────────────────────────────────────────────────┐
│ TRAINING (One-time or Periodic)                                    │
└─────────────────────────────────────────────────────────────────────┘

    Full Dataset (3,055 records)
            │
            ▼
    Learn Patterns
    • Which brands sell more?
    • How does price affect demand?
    • Seasonal trends?
    • Location preferences?
            │
            ▼
    Save Learned Knowledge
    (Model Files)

┌─────────────────────────────────────────────────────────────────────┐
│ PREDICTION (Real-time)                                             │
└─────────────────────────────────────────────────────────────────────┘

    Single New Record
            │
            ▼
    Apply Learned Patterns
    • Similar products sold X units
    • This price point → Y demand
    • This location → Z profit
            │
            ▼
    Return Prediction
    (Instant)
```

---

## Model Selection Process

```
┌─────────────────────────────────────────────────────────────────────┐
│ ALGORITHM COMPARISON                                               │
└─────────────────────────────────────────────────────────────────────┘

Training Data
        │
        ├─→ Random Forest
        │       │
        │       └─→ R²: 0.8756
        │
        ├─→ Gradient Boosting
        │       │
        │       └─→ R²: 0.8923  ← BEST!
        │
        └─→ Ridge Regression
                │
                └─→ R²: 0.7845

Selected: Gradient Boosting (Highest R²)
```

---

## Error Handling Flow

```
┌─────────────────────────────────────────────────────────────────────┐
│ ROBUST ERROR HANDLING                                              │
└─────────────────────────────────────────────────────────────────────┘

Input Data
    │
    ├─→ Missing Values? → Fill with median
    │
    ├─→ Unknown Category? → Return error with suggestion
    │
    ├─→ Invalid Format? → Return validation error
    │
    ├─→ Out of Range? → Clip to valid range
    │
    └─→ Valid → Proceed to prediction
```

---

## Retraining Workflow

```
┌─────────────────────────────────────────────────────────────────────┐
│ CONTINUOUS IMPROVEMENT                                             │
└─────────────────────────────────────────────────────────────────────┘

    Initial Training
    (3,055 records)
            │
            ▼
    Deploy & Use
    (Collect new data)
            │
            ▼
    Add New Records
    (500+ new records)
            │
            ▼
    Retrain Models
    (python train_models.py)
            │
            ▼
    Improved Accuracy
    (Models learn new patterns)
            │
            └─→ Repeat Monthly
```

---

This workflow ensures accurate, reliable predictions for your footwear sales!
