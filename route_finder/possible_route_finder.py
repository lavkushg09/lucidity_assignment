from typing import Dict, Tuple
from .base_route_finder import RouteFinderInterface
from itertools import permutations
from distance_calculator.base_dis_cal_interface import BaseDisCalculatorInterface

class RouterFinder(RouteFinderInterface):
    def find_efficient_route(self, current_location:str, locations_meta:Dict[str, Tuple[float, float]], waiting_time_meta:Dict[str, Tuple[float, float]], dist_calc:BaseDisCalculatorInterface, speed:float=20):
        """Find the most efficient route to visit all locations and return to the starting point.

        Args:
            current_location (str): where the journey starts.
            locations_meta (Dict[str, Tuple[float, float]]): location metadata with latitude and longitude.
            waiting_time_meta (Dict[str, Tuple[float, float]]): waiting time metadata in hours.
            dist_calc (BaseDisCalculatorInterface): distance calculation class.
            speed (float, optional): speed given for the vehicle. Defaults to 20.

        Raises:
            ValueError: At least two locations are required to find a route.
            ValueError: Current location not found in locations metadata.

        Returns:
            tuple: best route (list of location keys), total expected time taken (float), total distance traveled (float).
        """
        
        if len(locations_meta) < 2:
            raise ValueError(
                "At least two locations are required to find a route.")
        if current_location not in locations_meta:
            raise ValueError("Current location not found in locations metadata.")
        
        locations_stop = [loc for loc in locations_meta if loc != current_location]
        best_route = None
        best_time = float('inf')
        distance_total_travel = 0

        for perm in permutations(locations_stop):
            current_lotion = locations_meta[current_location]
            current_time = 0
            picked_route = set()
            distance = 0
            
            for stop in perm:
                next_lotion = locations_meta[stop]
                distance = dist_calc.calculate_distance(current_lotion, next_lotion)
                edge_time = distance / speed
                current_time += edge_time            
                if stop in waiting_time_meta and current_time < waiting_time_meta[stop]:
                    current_time = waiting_time_meta[stop]
                distance += distance
                current_lotion = next_lotion
                picked_route.add(stop)
            
            if current_time < best_time:
                best_time = current_time
                best_route = perm
                distance_total_travel = distance

        return best_route, best_time, distance_total_travel