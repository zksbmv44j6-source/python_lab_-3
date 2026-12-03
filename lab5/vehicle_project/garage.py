class Garage:
    def __init__(self):
        self.vehicles = []

    def add_vehicle(self, vehicle):
        self.vehicles.append(vehicle)

    def remove_vehicle(self, vehicle):
        if vehicle in self.vehicles:
            self.vehicles.remove(vehicle)
        else:
            print("Такого транспорта в гараже нет")

    def show_all(self):
        if not self.vehicles:
            print("Гараж пуст")
            return
        for vehicle in self.vehicles:
            print(vehicle)

    def find_by_brand(self, brand):
        found = []
        for vehicle in self.vehicles:
            if vehicle.brand == brand:
                found.append(vehicle)
        return found