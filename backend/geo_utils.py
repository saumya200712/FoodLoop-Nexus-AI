
import math

# Approximate city-centre coordinates
CITY_COORDINATES = {
    "allahabad": (25.4358, 81.8463),
    "prayagraj": (25.4358, 81.8463),
    "lucknow": (26.8467, 80.9462),
"delhi": (28.6139, 77.2090),
"kanpur": (26.4499, 80.3319)

}


def get_coordinates(city):

    city = city.strip().lower()

    if city not in CITY_COORDINATES:
        raise ValueError(f"City not supported: {city}")

    return CITY_COORDINATES[city]


def haversine_distance(lat1, lon1, lat2, lon2):

    # Convert degrees into radians
    lat1, lon1, lat2, lon2 = map(
        math.radians,
        [lat1, lon1, lat2, lon2]
    )

    # Calculate coordinate differences
    dlat = lat2 - lat1
    dlon = lon2 - lon1

    # Haversine formula
    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(dlon / 2) ** 2
    )

    # Earth's approximate radius in kilometres
    earth_radius = 6371

    distance = 2 * earth_radius * math.asin(
        math.sqrt(a)
    )

    return distance


def calculate_city_distance(city1, city2):

    lat1, lon1 = get_coordinates(city1)
    lat2, lon2 = get_coordinates(city2)

    return haversine_distance(
        lat1, lon1, lat2, lon2
    )


# Test the function
if __name__ == "__main__":

    distance = calculate_city_distance(
        "Allahabad",
        "Prayagraj"
    )

    print("Distance:", round(distance, 2), "km")
    print(
    "Allahabad to Lucknow:",
    round(
        calculate_city_distance(
            "Allahabad", "Lucknow"
        ), 2
    ),
    "km"
)
