from garage import Garage
from models.car import Car
from models.truck import Truck
from models.motorcycle import Motorcycle
from models.bus import Bus


def main():
    garage = Garage()

    garage.add_vehicle(Car("Toyota", "Camry", 2024, 4))
    garage.add_vehicle(Truck("КАМАЗ", "54901", 2023, 20))
    garage.add_vehicle(Motorcycle("Урал", "Турист", 2022, True))

    bus = Bus("ПАЗ", "3205", 2020, 40, 12)
    bus.accelerate(30)
    garage.add_vehicle(bus)

    print("Все транспортные средства в гараже:")
    garage.show_all()

    print()
    print("Общий цикл:")
    for vehicle in garage.vehicles:
        print(vehicle.move())
        print(f"  {vehicle.get_info()}")

    print()
    found = garage.find_by_brand("ПАЗ")
    print("Найдено ПАЗ:", len(found))


if __name__ == "__main__":
    main()