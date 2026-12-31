import folium
import os
import webbrowser


def create_map(route, places=None):

    start_lat = route["start"]["latitude"]
    start_lon = route["start"]["longitude"]

    end_lat = route["destination"]["latitude"]
    end_lon = route["destination"]["longitude"]

    route_coordinates = route["coordinates"]

    center_lat = (start_lat + end_lat) / 2
    center_lon = (start_lon + end_lon) / 2

    map_object = folium.Map(
        location=[center_lat, center_lon],
        zoom_start=14,
        tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
        attr="Tiles © Esri",
        control_scale=True
    )

    # Starting location
    folium.Marker(
        location=[start_lat, start_lon],
        popup="Starting Location",
        tooltip="Start",
        icon=folium.Icon(color="green", icon="play")
    ).add_to(map_object)

    # Destination
    folium.Marker(
        location=[end_lat, end_lon],
        popup="Destination",
        tooltip="Destination",
        icon=folium.Icon(color="red", icon="flag")
    ).add_to(map_object)

    # Route line
    folium.PolyLine(
        locations=route_coordinates,
        color="#3478F6",
        weight=6,
        opacity=0.9,
        tooltip="Suggested Route"
    ).add_to(map_object)

    # Nearby places
    if places:
        for place in places:

            folium.Marker(
                location=[
                    place["latitude"],
                    place["longitude"]
                ],
                popup=(
                    f"<b>{place['name']}</b><br>"
                    f"{place.get('address', 'Address not available')}"
                ),
                tooltip=place["name"],
                icon=folium.Icon(
                    color="blue",
                    icon="info-sign"
                )
            ).add_to(map_object)

    # Fit map to route and nearby places
    all_coordinates = route_coordinates.copy()

    if places:
        for place in places:
            all_coordinates.append([
                place["latitude"],
                place["longitude"]
            ])

    map_object.fit_bounds(all_coordinates)

    # Save map
    folder = "maps"
    os.makedirs(folder, exist_ok=True)

    map_path = os.path.abspath(
        os.path.join(folder, "wayfinder_map.html")
    )

    map_object.save(map_path)

    webbrowser.open(
        "file:///" + map_path.replace("\\", "/")
    )

    return map_path