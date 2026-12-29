
import pandas as pd
import numpy as np
import os
import re

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error


# ==========================================
# 1. LOAD DATASET
# ==========================================

DATA_PATH = os.path.join("model", "Bengaluru_House_Data.csv")

df = pd.read_csv(DATA_PATH)

print("\n========== DATASET LOADED ==========")
print("Original Dataset Shape:", df.shape)


# ==========================================
# 2. DATA CLEANING
# ==========================================

# Convert square feet ranges into average values
def convert_sqft(value):
    try:
        value = str(value).strip()

        if "-" in value:
            numbers = value.split("-")
            return (float(numbers[0]) + float(numbers[1])) / 2

        return float(value)

    except (ValueError, TypeError):
        return np.nan


df["total_sqft"] = df["total_sqft"].apply(convert_sqft)

# Extract number of bedrooms (BHK)
df["bhk"] = pd.to_numeric(
    df["size"].astype(str).str.extract(r"(\d+)")[0],
    errors="coerce"
)

# Convert bathrooms into numeric values
df["bath"] = pd.to_numeric(df["bath"], errors="coerce")

# Clean location names
df["location"] = df["location"].astype(str).str.strip()

# Remove rows with missing important information
df = df.dropna(
    subset=["location", "total_sqft", "bhk", "price"]
)

# Remove invalid values
df = df[
    (df["total_sqft"] > 0) &
    (df["bhk"] > 0) &
    (df["price"] > 0)
]

# Fill missing bathroom values with median
df["bath"] = df["bath"].fillna(df["bath"].median())

# Select model features and target
X = df[["location", "total_sqft", "bhk", "bath"]]
y = df["price"]

print("\nCleaned Dataset Shape:", df.shape)


# ==========================================
# 3. TRAIN-TEST SPLIT
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

print("\nTraining Records:", len(X_train))
print("Testing Records:", len(X_test))


# ==========================================
# 4. PREPROCESSING
# ==========================================

numeric_features = ["total_sqft", "bhk", "bath"]
categorical_features = ["location"]

numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median"))
])

categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("onehot", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer(transformers=[
    ("num", numeric_transformer, numeric_features),
    ("cat", categorical_transformer, categorical_features)
])


# ==========================================
# 5. DEFINE MODELS
# ==========================================

models = {
    "Linear Regression": LinearRegression(),

    "Decision Tree": DecisionTreeRegressor(
        random_state=42,
        max_depth=20,
        min_samples_leaf=2
    ),

    "Random Forest": RandomForestRegressor(
        n_estimators=150,
        random_state=42,
        n_jobs=-1,
        min_samples_leaf=2
    )
}


# ==========================================
# 6. TRAIN AND EVALUATE MODELS
# ==========================================

results = []

for model_name, model in models.items():

    print(f"\nTraining {model_name}...")

    pipeline = Pipeline(steps=[
        ("preprocessor", preprocessor),
        ("model", model)
    ])

    pipeline.fit(X_train, y_train)

    predictions = pipeline.predict(X_test)

    r2 = r2_score(y_test, predictions)
    mae = mean_absolute_error(y_test, predictions)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))

    results.append({
        "Model": model_name,
        "R2 Score (%)": round(r2 * 100, 2),
        "MAE (Lakhs)": round(mae, 2),
        "RMSE (Lakhs)": round(rmse, 2)
    })

    print("R2 Score:", round(r2 * 100, 2), "%")
    print("MAE:", round(mae, 2), "Lakhs")
    print("RMSE:", round(rmse, 2), "Lakhs")


# ==========================================
# 7. COMPARE MODELS
# ==========================================

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="R2 Score (%)",
    ascending=False
)

print("\n========== MODEL COMPARISON RESULTS ==========")
print(results_df.to_string(index=False))


# ==========================================
# 8. SAVE RESULTS
# ==========================================

OUTPUT_FOLDER = "model_outputs"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

results_df.to_csv(
    os.path.join(OUTPUT_FOLDER, "model_comparison_results.csv"),
    index=False
)

print("\nResults saved successfully!")
print("Output folder:", OUTPUT_FOLDER)

print("\n========== MODEL COMPARISON COMPLETED ==========")
