
import pandas as pd

# Load datasets
donations = pd.read_csv("data/donations.csv")
ngos = pd.read_csv("data/ngos.csv")


# Function to inspect a dataset
def inspect_data(data, name):

    print(f"\n========== {name} ==========")

    print("\nFirst 5 rows:")
    print(data.head())

    print("\nDataset Shape:")
    print(data.shape)

    print("\nDataset Information:")
    data.info()

    print("\nStatistical Summary:")
    print(data.describe())

    print("\nMissing Values:")
    print(data.isnull().sum())


# Inspect both datasets
inspect_data(donations, "DONATIONS DATA")
inspect_data(ngos, "NGO DATA")


# Check data quality

print("\n===== DATA QUALITY CHECKS =====")

print("\nDuplicate donation records:")
print(donations.duplicated().sum())

print("\nDuplicate NGO records:")
print(ngos.duplicated().sum())

print("\nInvalid donation quantities:")
print((donations["quantity"] <= 0).sum())

print("\nInvalid NGO quantities:")
print((ngos["quantity_needed"] <= 0).sum())

print("\nInvalid expiry values:")
print((donations["expiry_hours"] <= 0).sum())

