
import pandas as pd

# Load datasets
donations = pd.read_csv("data/donations.csv")
ngos = pd.read_csv("data/ngos.csv")

print("\n===== DONATION CITIES =====")
print(donations["location"].unique())

print("\n===== NGO CITIES =====")
print(ngos["location"].unique())

print("\n===== DONATION COLUMNS =====")
print(donations.columns.tolist())

print("\n===== NGO COLUMNS =====")
print(ngos.columns.tolist())
