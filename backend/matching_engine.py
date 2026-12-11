import pandas as pd
from pathlib import Path
from geo_utils import calculate_city_distance

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR.parent / "data"

donations = pd.read_csv(DATA_DIR / "donations.csv")
ngos = pd.read_csv(DATA_DIR / "ngos.csv")

# =====================================
# CONFIGURATION
# =====================================

MAX_DISTANCE_KM = 50

URGENCY_SCORES = {
    "high": 1.0,
    "medium": 0.7,
    "low": 0.4
}


# =====================================
# LOAD DATA
# =====================================

donations = pd.read_csv("data/donations.csv")
ngos = pd.read_csv("data/ngos.csv")


# =====================================
# DATA NORMALIZATION
# =====================================

donations["food_clean"] = (
    donations["food_type"].str.strip().str.lower()
)

ngos["food_clean"] = (
    ngos["food_type_needed"].str.strip().str.lower()
)

# Convert datasets into Python dictionaries
donation_records = donations.to_dict("records")
ngo_records = ngos.to_dict("records")


# =====================================
# BUILD NGO INDEX
# =====================================

ngo_index = {}

for ngo in ngo_records:

    food = ngo["food_clean"]

    ngo["remaining"] = ngo["quantity_needed"]

    if food not in ngo_index:
        ngo_index[food] = []

    ngo_index[food].append(ngo)


# =====================================
# DISTANCE CACHE
# =====================================

distance_cache = {}


def get_distance(city1, city2):

    key = (str(city1).strip().lower(),
           str(city2).strip().lower())

    if key not in distance_cache:

        distance_cache[key] = calculate_city_distance(
            city1, city2
        )

    return distance_cache[key]


# =====================================
# MATCHING SCORE
# =====================================

def calculate_match_score(
    donation,
    ngo,
    distance
):

    # NGO urgency
    urgency = URGENCY_SCORES.get(
        str(ngo["urgency"]).strip().lower(),
        0
    )

    # Geographical proximity
    proximity = max(
        0,
        1 - distance / MAX_DISTANCE_KM
    )

    # Quantity compatibility
    quantity_score = min(
        donation["remaining"],
        ngo["remaining"]
    ) / max(ngo["remaining"], 1)

    # Weighted score
    score = (
        0.50 * urgency
        + 0.30 * proximity
        + 0.20 * quantity_score
    )

    return round(score * 100, 2)


# =====================================
# GREEDY MATCHING AND ALLOCATION
# =====================================

allocations = []

# Earliest expiry first
donation_records.sort(
    key=lambda x: x["expiry_hours"]
)

for donation in donation_records:

    # Ignore invalid donations
    if donation["quantity"] <= 0:
        continue

    if donation["expiry_hours"] <= 0:
        continue

    donation["remaining"] = donation["quantity"]

    # Find NGOs requiring this food
    candidates = ngo_index.get(
        donation["food_clean"], []
    )

    ranked_candidates = []

    for ngo in candidates:

        if ngo["remaining"] <= 0:
            continue

        try:
            distance = get_distance(
                donation["location"],
                ngo["location"]
            )
        except ValueError:
            continue

        if distance > MAX_DISTANCE_KM:
            continue

        score = calculate_match_score(
            donation, ngo, distance
        )

        ranked_candidates.append(
            (score, distance, ngo)
        )

    # Highest score first
    ranked_candidates.sort(
        key=lambda x: (
            x[0],
            -x[1]
        ),
        reverse=True
    )

    # Allocate food to ranked NGOs
    for score, distance, ngo in ranked_candidates:

        if donation["remaining"] <= 0:
            break

        if ngo["remaining"] <= 0:
            continue

        allocated = min(
            donation["remaining"],
            ngo["remaining"]
        )

        allocations.append({

            "donation_id": donation["donation_id"],
            "donor": donation["donor_name"],
            "ngo": ngo["ngo_name"],
            "food_type": donation["food_type"],
            "quantity_allocated": allocated,
            "distance_km": round(distance, 2),
            "match_score": score,
            "urgency": ngo["urgency"],

            "reason": (
                f"Food matched; "
                f"{ngo['urgency']} urgency; "
                f"{round(distance, 2)} km away"
            )
        })

        # Update remaining quantities
        donation["remaining"] -= allocated
        ngo["remaining"] -= allocated


# =====================================
# DISPLAY ALLOCATIONS
# =====================================

print("\n========== FOOD ALLOCATIONS ==========")

if allocations:

    result = pd.DataFrame(allocations)

    print(result.to_string(index=False))

else:

    print("No matching donations found.")


# =====================================
# REMAINING FOOD
# =====================================

print("\n========== REMAINING FOOD ==========")

remaining_food = [
    {
        "donation_id": d["donation_id"],
        "food_type": d["food_type"],
        "remaining": d.get("remaining", d["quantity"])
    }
    for d in donation_records
]

print(pd.DataFrame(remaining_food).to_string(index=False))


# =====================================
# UNMET NGO REQUIREMENTS
# =====================================

print("\n========== UNMET NGO REQUIREMENTS ==========")

unmet = [
    {
        "ngo_name": n["ngo_name"],
        "food_type": n["food_type_needed"],
        "remaining": n["remaining"]
    }
    for n in ngo_records
]

print(pd.DataFrame(unmet).to_string(index=False))


# =====================================
# VALIDATION CHECKS
# =====================================

print("\n========== VALIDATION ==========")

# No negative allocation
assert all(
    a["quantity_allocated"] > 0
    for a in allocations
)

# Donation quantities never exceeded
for donation in donation_records:

    allocated = sum(
        a["quantity_allocated"]
        for a in allocations
        if a["donation_id"] == donation["donation_id"]
    )

    assert allocated <= donation["quantity"]

# NGO requirements never exceeded
for ngo in ngo_records:

    allocated = sum(
        a["quantity_allocated"]
        for a in allocations
        if a["ngo"] == ngo["ngo_name"]
    )

    assert allocated <= ngo["quantity_needed"]

print("All allocation checks passed!")

# =====================================
# FINAL SUMMARY
# =====================================

print("\n========== MATCHING SUMMARY ==========")

print("Total allocations:", len(allocations))

print(
    "Total food allocated:",
    sum(a["quantity_allocated"] for a in allocations)
)

print("Matching engine execution completed!")
