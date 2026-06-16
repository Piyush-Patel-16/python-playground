class Engine:
    def __init__(self, horsepower):
        self._HP = horsepower

    def get_engine_info(self):
        return f"{self._HP} HP Engine"


class Vehicle:
    total_vehicle = 0
    engine_cls = Engine

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        self.engine = self.__class__.engine_cls(150)
        self._price = 0  # optional default
        Vehicle.total_vehicle += 1

    def get_details(self):
        return f"{self.brand}, {self.model}, {self.engine.get_engine_info()}"

    @staticmethod
    def get_vehicle_type():
        return "Generic Vehicle"

    @classmethod
    def get_total_vehicles(cls):
        return cls.total_vehicle

    @property
    def retail_price(self):
        return self._price

    @retail_price.setter
    def retail_price(self, price):
        if price < 0:
            raise ValueError("Price cannot be negative")
        self._price = price


class Car(Vehicle):
    def __init__(self, brand, model, seats):
        super().__init__(brand, model)
        self.seats = seats

    def get_details(self):
        base = super().get_details()
        return f"{base}, Seats: {self.seats}"
