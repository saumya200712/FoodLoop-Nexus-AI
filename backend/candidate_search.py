
import pandas as pd

from geo_utils import calculate_city_distance


# Load datasets
donations = pd.read_csv("data/donations.csv")
ngos = pd.read_csv("data/ngos.csv")


# Step 1: Normalize food names
donations["food_clean"] = (
    donations["food_type"].str.strip().str.lower()
)

ngos["food_clean"] = (
    ngos["food_type_needed"].str.strip().str.lower()
)


# Step 2: Build NGO index
def build_ngo_index(ngos):

    ngo_index = {}

    for _, ngo in ngos.iterrows():

        food = ngo["food_clean"]

        if food not in ngo_index:
            ngo_index[food] = []

        ngo_index[food].append(ngo.to_dict())

    return ngo_index


# Step 3: Find compatible NGO candidates
def get_candidates(
    donation,
    ngo_index,
    max_distance_km=50
):

    food = donation["food_clean"]

    # Retrieve only NGOs requiring this food
    possible_ngos = ngo_index.get(food, [])

    candidates = []

    for ngo in possible_ngos:

        # Ignore NGOs with no remaining demand
        if ngo["quantity_needed"] <= 0:
            continue

        try:
            distance = calculate_city_distance(
                donation["location"],
                ngo["location"]
            )
        except ValueError:
            continue

        # Apply geographical distance filter
        if distance <= max_distance_km:

            candidate = ngo.copy()

            candidate["distance_km"] = round(
                distance, 2
            )

            candidates.append(candidate)

    return candidates


def calculate_match_score(
    donation,
    ngo,
    max_distance_km=50
):

    # 1. NGO urgency score
    urgency_scores = {
        "high": 1.0,
        "medium": 0.7,
        "low": 0.4
    }

    urgency = urgency_scores.get(
        str(ngo["urgency"]).strip().lower(),
        0
    )

    # 2. Proximity score
    proximity = max(
        0,
        1 - ngo["distance_km"] / max_distance_km
    )

    # 3. Quantity compatibility
    quantity_score = min(
        donation["quantity"],
        ngo["quantity_needed"]
    ) / max(ngo["quantity_needed"], 1)

    # Weighted score
    final_score = (
        0.50 * urgency
        + 0.30 * proximity
        + 0.20 * quantity_score
    )

    return round(final_score * 100, 2)


# Step 4: Build index
ngo_index = build_ngo_index(ngos)


# Step 5: Test candidate searching
print("\n===== CANDIDATE SEARCH RESULTS =====")


    if candidates:

        for ngo in candidates:

            score = calculate_match_score(
                donation,
                ngo
            )

            print(
                ngo["ngo_name"],
                "| Distance:", ngo["distance_km"],
                "km | Score:", score
            )

        candidates.sort(
            key=lambda ngo: calculate_match_score(
                donation, ngo
            ),
            reverse=True
        )

        print("Best NGO:", candidates[0]["ngo_name"])

    else:
        print("No compatible NGOs found.")

