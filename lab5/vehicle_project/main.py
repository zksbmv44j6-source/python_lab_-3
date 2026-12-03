from models.car import Car
from models.truck import Truck
from models.motorcycle import Motorcycle

vehicles = [
    Car("Toyota", "Camry", 2024, 4),
    Truck("КАМАЗ", "54901", 2023, 20),
    Motorcycle("Урал", "Турист", 2022, True),
]

for vehicle in vehicles:
    print(vehicle.move())
    print(f"  {vehicle.get_info()}")