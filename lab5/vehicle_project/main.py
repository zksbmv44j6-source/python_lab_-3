from garage import Garage
from models.car import Car
from models.truck import Truck
from models.motorcycle import Motorcycle


def main():
    garage = Garage()

    garage.add_vehicle(Car("Toyota", "Camry", 2024, 4))
    garage.add_vehicle(Truck("КАМАЗ", "54901", 2023, 20))
    garage.add_vehicle(Motorcycle("Урал", "Турист", 2022, True))

    garage.vehicles[0].accelerate(40)

    garage.show_all()

    for vehicle in garage.vehicles:
        print(vehicle.move())


if __name__ == "__main__":
    main()