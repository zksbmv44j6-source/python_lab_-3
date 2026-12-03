from garage import Garage
from models.car import Car
from models.truck import Truck
from models.motorcycle import Motorcycle

garage = Garage()

car1 = Car("Toyota", "Camry", 2024, 4)
car2 = Car("Toyota", "RAV4", 2022, 5)
truck = Truck("КАМАЗ", "54901", 2023, 20)
moto = Motorcycle("Урал", "Турист", 2022, True)

garage.add_vehicle(car1)
garage.add_vehicle(car2)
garage.add_vehicle(truck)
garage.add_vehicle(moto)

car1.accelerate(40)

print("Все транспортные средства в гараже:")
garage.show_all()

found = garage.find_by_brand("Toyota")
print("Найдено Toyota:", len(found))
for vehicle in found:
    print(vehicle)

print(garage.find_by_brand("BMW"))

garage.remove_vehicle(truck)
print("После удаления грузовика:")
garage.show_all()

garage.remove_vehicle(truck)