
import requests
import time

GEOCODING_URL = "https://nominatim.openstreetmap.org/search"
ROUTE_URL = "https://router.project-osrm.org/route/v1/driving/"

HEADERS = {
    "User-Agent": "WAYFINDER-HCI-Project/1.0 (std_21517@mykasbit.edu.pk)"
}


def search_location(place_name):

    search_queries = [
        place_name,
        place_name + ", Karachi, Pakistan"
    ]

    for query in search_queries:

        try:
            params = {
                "q": query,
                "format": "jsonv2",
                "limit": 3,
                "countrycodes": "pk",
                "accept-language": "en"
            }

            response = requests.get(
                GEOCODING_URL,
                params=params,
                headers=HEADERS,
                timeout=20
            )

            print("Search:", query)
            print("HTTP Status:", response.status_code)

            response.raise_for_status()

            results = response.json()

            if results:
                location = results[0]

                print("Location Found:", location["display_name"])

                return {
                    "name": location["display_name"],
                    "latitude": float(location["lat"]),
                    "longitude": float(location["lon"])
                }

            print("No results found.")

            time.sleep(1)

        except requests.RequestException as error:
            print("Geocoding Error:", error)
            return None

        except (ValueError, KeyError, IndexError) as error:
            print("Location Data Error:", error)
            return None

    return None


def calculate_route(start, destination):

    try:
        print("\nSearching starting location...")

        start_location = search_location(start)

        if not start_location:
            print("Starting location not found.")
            return None

        time.sleep(1)

        print("\nSearching destination...")

        end_location = search_location(destination)

        if not end_location:
            print("Destination not found.")
            return None

        start_lat = start_location["latitude"]
        start_lon = start_location["longitude"]

        end_lat = end_location["latitude"]
        end_lon = end_location["longitude"]

        coordinates = (
            f"{start_lon},{start_lat};"
            f"{end_lon},{end_lat}"
        )

        url = ROUTE_URL + coordinates

        params = {
            "overview": "full",
            "geometries": "geojson",
            "steps": "true"
        }

        print("\nCalculating route...")

        response = requests.get(
            url,
            params=params,
            timeout=30
        )

        print("OSRM Status:", response.status_code)

        response.raise_for_status()

        data = response.json()

        if data["code"] != "Ok" or not data["routes"]:
            print("OSRM Route Error:", data.get("code"))
            return None

        route = data["routes"][0]

        distance = route["distance"] / 1000
        duration = route["duration"] / 60

        route_coordinates = [
            [point[1], point[0]]
            for point in route["geometry"]["coordinates"]
        ]

        return {
            "start": start_location,
            "destination": end_location,
            "distance": round(distance, 2),
            "duration": round(duration, 1),
            "coordinates": route_coordinates
        }

    except requests.RequestException as error:
        print("Route Connection Error:", error)
        return None

    except (ValueError, KeyError, IndexError, TypeError) as error:
        print("Route Data Error:", error)
        return None


if __name__ == "__main__":

    result = calculate_route(
        "DHA, Karachi, Pakistan",
        "Gulzar-e-Hijri, Scheme 33, Karachi, Pakistan"
    )

    if result:
        print("\nROUTE FOUND!")
        print("Starting Location:", result["start"]["name"])
        print("Destination:", result["destination"]["name"])
        print("Distance:", result["distance"], "KM")
        print("Estimated Time:", result["duration"], "Minutes")

    else:
        print("\nRoute not found. Check the errors above.")
