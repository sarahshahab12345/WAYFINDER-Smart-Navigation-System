import requests

OVERPASS_URL = "https://overpass-api.de/api/interpreter"

# Nearby place categories
CATEGORIES = {
    "Hospitals": ["hospital"],
    "Restaurants": ["restaurant", "fast_food"],
    "Petrol Pumps": ["fuel"],
    "ATMs": ["atm"],
    "Pharmacies": ["pharmacy"]
}


def find_nearby_places(latitude, longitude, category, radius=3000):

    if category not in CATEGORIES:
        return []

    values = CATEGORIES[category]

    queries = []

    for value in values:
        queries.append(
            f'node["amenity"="{value}"]'
            f'(around:{radius},{latitude},{longitude});'
        )

        queries.append(
            f'way["amenity"="{value}"]'
            f'(around:{radius},{latitude},{longitude});'
        )

        queries.append(
            f'relation["amenity"="{value}"]'
            f'(around:{radius},{latitude},{longitude});'
        )

    query = f"""
    [out:json][timeout:25];
    (
        {"".join(queries)}
    );
    out center tags;
    """

    try:
        response = requests.post(
            OVERPASS_URL,
            data={"data": query},
            headers={"User-Agent": "WayfinderHCIProject/1.0"},
            timeout=35
        )

        response.raise_for_status()
        data = response.json()

        places = []

        for element in data.get("elements", []):

            tags = element.get("tags", {})

            # Get coordinates for nodes, ways and relations
            if "lat" in element and "lon" in element:
                lat = element["lat"]
                lon = element["lon"]

            elif "center" in element:
                lat = element["center"]["lat"]
                lon = element["center"]["lon"]

            else:
                continue

            places.append({
                "name": tags.get("name", "Unnamed Place"),
                "latitude": lat,
                "longitude": lon,
                "address": tags.get("addr:full", "Address not available"),
                "category": category
            })

        return places

    except requests.RequestException as error:
        print("Nearby places error:", error)
        return None

    except ValueError:
        print("Invalid response received from OpenStreetMap.")
        return None