class Vehicle():
    def __init__(self, brand, model):  # <-- __init__ had 3 underscores, should be 2
        self.brand = brand
        self.model = model

    def show_info(self):
        print(self.brand, self.model)

class Car(Vehicle):
    def __init__(self, brand, model, doors):  # <-- need brand and model too
        super().__init__(brand, model)         # <-- call parent constructor
        self.doors = doors

    def car_info(self):
        print(self.brand, self.model, self.doors)

class Bike(Vehicle):
    def __init__(self, brand, model, type):    # <-- need brand and model too
        super().__init__(brand, model)         # <-- call parent constructor
        self.type = type

    def bike_info(self):
        print(self.brand, self.model, self.type)

v1 = Car("BMW", "8 Series", 4)  # <-- corrected parameters
v2 = Bike("LEADER", "BEAST29T", "HARDTAIL MOUNTAIN BIKE")  # <-- fixed string quotes

v1.car_info()
v2.bike_info()
