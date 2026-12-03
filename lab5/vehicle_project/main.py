from models.vehicle import Vehicle
from models.car import Car

try:
    lada = Vehicle("Lada", "Vesta", 2023)
except TypeError as error:
    print("Ошибка:", error)

car = Car("Toyota", "Camry", 2024, 4)
print(car.move())