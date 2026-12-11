
import pandas as pd
import matplotlib.pyplot as plt

# Load datasets
donations = pd.read_csv("data/donations.csv")
ngos = pd.read_csv("data/ngos.csv")


# GRAPH 1: Food donation distribution

food_counts = donations["food_type"].value_counts()

food_counts.plot(kind="bar")

plt.title("Food Donation Distribution")
plt.xlabel("Food Type")
plt.ylabel("Number of Donations")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# GRAPH 2: NGO urgency distribution

urgency_counts = ngos["urgency"].value_counts()

urgency_counts.plot(kind="pie", autopct="%1.1f%%")

plt.title("NGO Urgency Distribution")
plt.ylabel("")
plt.show()


# GRAPH 3: Donation quantity distribution

plt.hist(donations["quantity"], bins=5)

plt.title("Donation Quantity Distribution")
plt.xlabel("Quantity")
plt.ylabel("Frequency")
plt.show()
