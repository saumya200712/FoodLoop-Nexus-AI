
import pandas as pd

# Load food donation records
donations = pd.read_csv("data/donations.csv")

# Load NGO requirement records
ngos = pd.read_csv("data/ngos.csv")

print("\n===== FOOD DONATIONS =====")
print(donations.to_string(index=False))

print("\n===== NGO REQUIREMENTS =====")
print(ngos.to_string(index=False))

print("\n===== DATA SUMMARY =====")
print("Total donations:", len(donations))
print("Total NGOs:", len(ngos))
print("Total food available:", donations["quantity"].sum())
print("Total food required:", ngos["quantity_needed"].sum())
