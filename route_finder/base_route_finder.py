from abc import ABC, abstractmethod
from typing import Dict, Tuple
from distance_calculator.base_dis_cal_interface import BaseDisCalculatorInterface

class RouteFinderInterface(ABC):
    @abstractmethod
    def find_efficient_route(self, current_location:str, locations_meta:Dict[str, Tuple[float, float]], waiting_time_meta:Dict[str, Tuple[float, float]], dist_calc:BaseDisCalculatorInterface, speed:float=20):
        """
        Find the most efficient route starting from the current location.

        Args:
            current_location_key (str): The key of the current location.
            speed (float): The speed of travel in kilometers per hour.

        Returns:
            tuple: A tuple containing the best route (list of location keys) and the total expected time taken (float).
        """
        raise NotImplementedError("This method should be overridden by subclasses.")