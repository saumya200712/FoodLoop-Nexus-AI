
import pandas as pd

# Load datasets
donations = pd.read_csv("data/donations.csv")
ngos = pd.read_csv("data/ngos.csv")

# Define NGO urgency priority
priority = {
    "High": 1,
    "Medium": 2,
    "Low": 3
}

# Sort donations by earliest expiry
donations = donations.sort_values(
    by="expiry_hours"
).copy()

# Sort NGOs by urgency
ngos["priority"] = ngos["urgency"].map(priority)
ngos = ngos.sort_values(
    by="priority"
).copy()

# Track remaining quantities
donations["remaining"] = donations["quantity"]
ngos["remaining"] = ngos["quantity_needed"]

allocations = []

# Match donations with NGO requirements
for donation_index, donation in donations.iterrows():

    for ngo_index, ngo in ngos.iterrows():

        # Check food type and location
        if (
            donations.loc[donation_index, "remaining"] > 0
            and ngos.loc[ngo_index, "remaining"] > 0
            and donation["food_type"] == ngo["food_type_needed"]
            and donation["location"] == ngo["location"]
        ):

            available = donations.loc[
                donation_index, "remaining"
            ]

            required = ngos.loc[
                ngo_index, "remaining"
            ]

            # Allocate the smaller quantity
            allocated = min(available, required)

            allocations.append({
                "donation_id": donation["donation_id"],
                "donor": donation["donor_name"],
                "ngo": ngo["ngo_name"],
                "food_type": donation["food_type"],
                "quantity_allocated": allocated,
                "urgency": ngo["urgency"]
            })

            # Update remaining quantities
            donations.loc[
                donation_index, "remaining"
            ] -= allocated

            ngos.loc[
                ngo_index, "remaining"
            ] -= allocated


# Display allocation results
print("\n========== FOOD ALLOCATIONS ==========")

if allocations:
    result = pd.DataFrame(allocations)
    print(result.to_string(index=False))
else:
    print("No matching donations found.")

# Display unallocated food
print("\n========== REMAINING FOOD ==========")
print(
    donations[
        ["donation_id", "food_type", "remaining"]
    ].to_string(index=False)
)

# Display unmet NGO requirements
print("\n========== UNMET NGO REQUIREMENTS ==========")
print(
    ngos[
        ["ngo_name", "food_type_needed", "remaining"]
    ].to_string(index=False)
)
