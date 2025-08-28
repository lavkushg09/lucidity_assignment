from .base_dis_cal_interface import BaseDisCalculatorInterface
from math import radians, sin, cos, sqrt, atan2

class HaverSineDistanceCalculator(BaseDisCalculatorInterface):
    """
    A class to calculate the Haversine distance between two points on the Earth
    specified in decimal degrees of latitude and longitude.
    """

    def __init__(self):
        # Radius of the Earth in kilometers
        self.R = 6371.0

    def calculate_distance(self, point1, point2):
        """
        Calculate the Haversine distance between two points on the Earth.

        Parameters:
        point1 tuple(float): Latitude and longitude of the first point in decimal degrees.
        point2 tuple(float): Latitude and longitude of the first point in decimal degrees.
        Returns:
        float: Distance between the two points in kilometers.
        """

        lat1, lon1 = point1
        lat2, lon2 = point2
        lat1_rad = radians(lat1)
        lon1_rad = radians(lon1)
        lat2_rad = radians(lat2)
        lon2_rad = radians(lon2)

        # Haversine formula
        dlat = lat2_rad - lat1_rad
        dlon = lon2_rad - lon1_rad

        a = sin(dlat / 2)**2 + cos(lat1_rad) * cos(lat2_rad) * sin(dlon / 2)**2
        c = 2 * atan2(sqrt(a), sqrt(1 - a))

        distance = self.R * c
        return distance
