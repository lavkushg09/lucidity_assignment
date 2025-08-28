from typing import Dict, Tuple
from distance_calculator.base_dis_cal_interface import BaseDisCalculatorInterface
from route_finder.base_route_finder import RouteFinderInterface


class TravelItinerary:

    def __init__(self, dist_cal: BaseDisCalculatorInterface, route_finder: RouteFinderInterface, locations_meta: Dict[str, Tuple[float, float]], waiting_time_meta: Dict[str, float]):
        self.dist_cal = dist_cal
        self.route_finder = route_finder
        self.locations_meta = locations_meta
        self.waiting_time_meta = waiting_time_meta

    def plan_trip(self, start_location_key: str, speed: int = 20):
        """
        Find the most efficient route to visit all locations and return to the starting point.
        Args:
            locations (list): list of tuples containing latitude and longitude of each location in decimal degrees.
            speed (int, optional): speed of travel in kilometers per hour. Defaults to 20.

        Returns:
            tuple: total distance of the route in kilometers and total time taken in hours.
        """
        if start_location_key not in self.locations_meta:
            raise ValueError(
                "Starting location not found in locations metadata.")

        return self.route_finder.find_efficient_route(start_location_key, self.locations_meta, self.waiting_time_meta, self.dist_cal, speed)
