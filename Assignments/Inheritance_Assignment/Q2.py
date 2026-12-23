# 2. Vehicle System

# Create parent class Vehicle.

# Child classes:

# Car
# Bike
# Bus

# Add methods:

# start()
# stop()

from abc import ABC , abstractmethod

class vehicle:
    @abstractmethod
    def start(self):
        pass
    @abstractmethod
    def stop(self):
        pass

class Car(vehicle):
    def start(self):
        print("Car Started .....")
    def stop(self):
        print("Car Stop ....")

class Bike(vehicle):
    def start(self):
            print("Bike Started .....")
    def stop(self):
            print("Bike Stop ....")

class Bus(vehicle):
    def start(self):
             print("Bus Started .....")
    def stop(self):
             print("Bus Stop ....")

car = Car()
car.start()
car.stop()
print("-"*50)
bike = Bike()
bike.start()
bike.stop()
print("-"*50)
bus = Bus()
bus.start()
bus.stop()
