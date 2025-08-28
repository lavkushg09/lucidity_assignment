from abc import ABC, abstractmethod


class BaseDisCalculatorInterface(ABC):
    @abstractmethod
    def calculate_distance(self, point1, point2):
        """
        Calculate the distance between two points.

        Args:
            point1 (tuple): A tuple representing the coordinates of the first point (x1, y1).
            point2 (tuple): A tuple representing the coordinates of the second point (x2, y2).

        Returns:
            float: The distance between the two points.
        """
        raise NotImplementedError("This method should be overridden by subclasses.")
    
