from distance_calculator.haversine_distance_calculator import HaverSineDistanceCalculator
from route_finder.possible_route_finder import RouterFinder

from travel_itinerary.travel_itinerary import TravelItinerary


def main():
    # Sample data for testing
    locations_meta = {
        "Aman": (12.9352, 77.6245),
        "R1": (12.9360, 77.6100),
        "R2": (12.9400, 77.6200),
        "C1": (12.9450, 77.6150),
        "C2": (12.9500, 77.6250)
    }

    waiting_time_meta = {"R1": 0.25, "R2": 0.3}

    dist_calculator = HaverSineDistanceCalculator()
    route_finder = RouterFinder()

    itinerary = TravelItinerary(
        dist_calculator, route_finder, locations_meta, waiting_time_meta)
    
    current_location = "Aman"
    speed = 20  # in kilometers per hour

    try:
        route, expected_time_taken, total_distance = itinerary.plan_trip(current_location, speed)
        print(f"Total Distance: {total_distance} km")
        print(f"Route: {' -> '.join(route)}")
        print(f"Total Time: {expected_time_taken} hours")
    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
