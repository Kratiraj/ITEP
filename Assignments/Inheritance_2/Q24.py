# 24. Ride Sharing App Surge Pricing
# Problem Statement

# Surge pricing differs.

# Create:

# abstract class RidePricing

# Child:

# NormalTime
# PeakTime
# RainTime

from abc import ABC, abstractmethod

class RidePricing(ABC):

    def __init__(self, distance, base_fare):
        self.__distance = distance
        self.__base_fare = base_fare

    def get_distance(self):
        return self.__distance

    def get_base_fare(self):
        return self.__base_fare

    @abstractmethod
    def calculate_fare(self):
        pass

    def display_details(self):
        print("Distance:", self.__distance, "KM")
        print("Base Fare:", self.__base_fare)


class NormalTime(RidePricing):

    def calculate_fare(self):
        print("\nNormal Time Pricing...")

        fare = self.get_distance() * self.get_base_fare()
        print("Total Ride Fare:", fare)


class PeakTime(RidePricing):

    def calculate_fare(self):
        print("\nPeak Time Pricing...")

        fare = self.get_distance() * self.get_base_fare() * 1.5
        print("Surge Multiplier: 1.5x")
        print("Total Ride Fare:", fare)


class RainTime(RidePricing):

    def calculate_fare(self):
        print("\nRain Time Pricing...")

        fare = self.get_distance() * self.get_base_fare() * 2
        print("Surge Multiplier: 2x")
        print("Total Ride Fare:", fare)


n = NormalTime(10, 15)
p = PeakTime(10, 15)
r = RainTime(10, 15)

n.display_details()
n.calculate_fare()

p.display_details()
p.calculate_fare()

r.display_details()
r.calculate_fare()

