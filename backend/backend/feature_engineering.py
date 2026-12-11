
import pandas as pd
import numpy as np
import os

# Load original datasets
donations = pd.read_csv("data/donations.csv")
ngos = pd.read_csv("data/ngos.csv")




# Standardize food names
donations["food_type_clean"] = (
    donations["food_type"].str.strip().str.lower()
)

# Categorize expiry urgency
donations["expiry_priority"] = np.select(
    [
        donations["expiry_hours"] <= 2,
        donations["expiry_hours"] <= 5
    ],
    [
        "High",
        "Medium"
    ],
    default="Low"
)

# Categorize donation quantity
donations["quantity_category"] = pd.cut(
    donations["quantity"],
    bins=[-np.inf, 30, 70, np.inf],
    labels=["Small", "Medium", "Large"]
)




# Standardize required food names
ngos["food_type_clean"] = (
    ngos["food_type_needed"].str.strip().str.lower()
)

# Convert urgency into numerical scores
urgency_mapping = {
    "High": 1,
    "Medium": 2,
    "Low": 3
}

ngos["urgency_score"] = (
    ngos["urgency"].str.strip().str.title().map(urgency_mapping)
)

# Categorize NGO demand
ngos["demand_category"] = pd.cut(
    ngos["quantity_needed"],
    bins=[-np.inf, 30, 70, np.inf],
    labels=["Low Demand", "Medium Demand", "High Demand"]
)




print("\nDonation Features:")
print(donations.head())

print("\nNGO Features:")
print(ngos.head())


# Save engineered datasets
os.makedirs("data/processed", exist_ok=True)

donations.to_csv(
    "data/processed/donations_features.csv",
    index=False
)

ngos.to_csv(
    "data/processed/ngos_features.csv",
    index=False
)

print("\nFeature engineering completed!")


# -----------------------------
# FINAL DATA VALIDATION
# -----------------------------

print("\n===== FINAL VALIDATION =====")

print("\nDonation dataset:")
print("Shape:", donations.shape)
print("Missing values:")
print(donations.isnull().sum())

print("\nNGO dataset:")
print("Shape:", ngos.shape)
print("Missing values:")
print(ngos.isnull().sum())

print("\nDonation data types:")
print(donations.dtypes)

print("\nNGO data types:")
print(ngos.dtypes)

print("\nProcessed datasets saved successfully!")
