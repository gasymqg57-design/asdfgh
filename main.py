class PetrolEngine:
    def _init_(self, fuel=50):
        self.fuel = fuel

    def drive_petrol(self):
        self.fuel -= 10
        print("Едем на бензине. Топливо:", self.fuel)


class ElectricMotor:
    def _init_(self, battery=100):
        self.battery = battery

    def drive_electric(self):
        self.battery -= 20
        print("Едем на электротяге. Батарея:", self.battery)


class HybridCar(PetrolEngine, ElectricMotor):
    def _init_(self, brand, fuel=50, battery=100):
        super()._init_(fuel)
        ElectricMotor._init_(self, battery)
        self.brand = brand

    def trip(self):
        print(f"Поездка на {self.brand}:")
        self.drive_electric()
        self.drive_petrol()


car = HybridCar("Toyota")
car.trip()
