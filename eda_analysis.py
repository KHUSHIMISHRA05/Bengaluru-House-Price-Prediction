
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Project dataset path
DATA_PATH = os.path.join("model", "Bengaluru_House_Data.csv")

# Output folder for graphs
OUTPUT_FOLDER = "eda_outputs"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_PATH)

print("\n========== DATASET OVERVIEW ==========")

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nStatistical Summary:")
print(df.describe(include="all"))

# Set visual style
sns.set_theme(style="whitegrid")

# 1. Missing Values Visualization
plt.figure(figsize=(10, 5))
missing = df.isnull().sum()
missing = missing[missing > 0].sort_values(ascending=False)

if not missing.empty:
    sns.barplot(x=missing.index, y=missing.values)
    plt.title("Missing Values by Column")
    plt.xticks(rotation=45)
    plt.ylabel("Number of Missing Values")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_FOLDER, "missing_values.png"))
    plt.show()
else:
    print("\nNo missing values found.")

# 2. Area Type Distribution
if "area_type" in df.columns:
    plt.figure(figsize=(9, 5))
    sns.countplot(data=df, x="area_type")
    plt.title("Distribution of Area Types")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_FOLDER, "area_type_distribution.png"))
    plt.show()

# 3. Property Price Distribution
if "price" in df.columns:
    plt.figure(figsize=(9, 5))
    sns.histplot(df["price"].dropna(), bins=40, kde=True)
    plt.title("Distribution of House Prices")
    plt.xlabel("Price (Lakhs)")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_FOLDER, "price_distribution.png"))
    plt.show()

# 4. BHK Distribution
if "size" in df.columns:
    plt.figure(figsize=(9, 5))
    sns.countplot(
        data=df,
        x="size",
        order=df["size"].dropna().value_counts().index[:10]
    )
    plt.title("Distribution of BHK Properties")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_FOLDER, "bhk_distribution.png"))
    plt.show()

# 5. Price vs BHK
if "size" in df.columns and "price" in df.columns:
    bhk_data = df[["size", "price"]].copy()
    bhk_data["BHK"] = pd.to_numeric(
        bhk_data["size"].astype(str).str.extract(r"(\d+)")[0],
        errors="coerce"
    )
    bhk_data = bhk_data.dropna()

    plt.figure(figsize=(9, 5))
    sns.boxplot(data=bhk_data, x="BHK", y="price")
    plt.title("House Price vs BHK")
    plt.xlabel("Number of BHK")
    plt.ylabel("Price (Lakhs)")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_FOLDER, "price_vs_bhk.png"))
    plt.show()

print("\n========== EDA COMPLETED ==========")
print(f"Graphs saved inside: {OUTPUT_FOLDER}")
